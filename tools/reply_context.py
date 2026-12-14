"""Offline reply enrichment. Only use linked, public Fx status responses."""

import json
import os
import sqlite3
import time
from contextlib import closing
from datetime import date
from heapq import heapify, heappop, heappush
from tempfile import NamedTemporaryFile

if __package__:
    from . import replay_timeline as timeline
else:
    import replay_timeline as timeline

# Each lookup is indexed by the exact parent ID. No scan of unrelated
# observations and no read transaction held across blob I/O.
LOOKUP = """
 SELECT o.raw_digest,b.size,o.status
 FROM sources s
 CROSS JOIN daily_capture_cache d ON d.source_id=s.id
 CROSS JOIN json_each(d.observation_ids) i
 CROSS JOIN observations o ON o.id=i.value AND o.source_id=s.id
 LEFT JOIN blobs b ON b.digest=o.raw_digest
 WHERE s.provider='x' AND s.external_id=? AND o.extractor='fxembed-api-v2'
 ORDER BY o.observed_at DESC,o.id DESC LIMIT 1
"""


def public_status(raw, expected=None):
    doc = json.loads(raw)
    row = timeline.obj(
        timeline.obj(doc).get("status") or timeline.obj(doc).get("tweet")
    )
    author = timeline.obj(row.get("author"))
    if (
        not row
        or doc.get("code") != 200
        or row.get("type") not in ("status", "tweet")
        or not timeline.numeric_id(row.get("id"))
        or expected is not None
        and row["id"] != expected
        or not timeline.numeric_id(author.get("id"))
        or author.get("protected") is not False
        or row.get("reposted_by") is not None
    ):
        return None
    return row


def pinned(directory, actors, days, posts, dated, protected):
    """Only an approved account can add a top-level post. Others require a live edge."""
    linked = {}
    for path in sorted((directory / "pins").glob("*.json")):
        if not timeline.ID.fullmatch(path.stem) or path.is_symlink():
            raise ValueError("invalid public status snapshot path")
        size = path.stat().st_size
        if not 0 < size <= timeline.MAX_PAGE_BYTES or not path.is_file():
            raise ValueError("invalid public status snapshot size")
        raw = path.read_bytes()
        if timeline.digest(raw) != path.stem:
            raise ValueError("public status snapshot checksum mismatch")
        row = public_status(raw)
        if row is None:
            raise ValueError("expected a public Fx status")
        key, actor = row["id"], row["author"]["id"]
        if key in protected:
            continue
        if actor not in actors:
            linked.setdefault(key, []).append(row)
            continue
        record = timeline.record(row, actor, path.stem, 0, actors[actor])
        if not record or record[0] not in days:
            continue
        day, item = record
        if key in posts and posts[key]["author"].get("id") not in (None, actor):
            raise ValueError("conflicting author for public status")
        timeline.collect_post(row, posts, protected)
        observation = day, item["posted_at"]
        dated[key] = min(dated.get(key, observation), observation)
    return linked


def save_index(path, data):
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as f:
        try:
            json.dump(data, f, separators=(",", ":"), sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
            os.replace(f.name, path)
        finally:
            if os.path.exists(f.name):
                os.unlink(f.name)


def lookup(db, identity):
    try:
        return db.execute(LOOKUP, (identity,)).fetchone()
    except sqlite3.OperationalError as exc:
        if getattr(exc, "sqlite_errorcode", None) not in (
            sqlite3.SQLITE_BUSY,
            sqlite3.SQLITE_LOCKED,
        ):
            raise
        return False  # Do not delay the writer or treat contention as a miss.


def merge_evidence(posts, protected, identity, rows):
    for row in rows:
        actor = posts.get(identity, {}).get("author", {}).get("id")
        if actor is not None and actor != row["author"]["id"]:
            raise ValueError("conflicting author for public status")
        timeline.collect_post(row, posts, protected)


def enrich(
    archive,
    directory,
    pages,
    days,
    posts,
    dated,
    reposts,
    protected,
    *,
    max_lookups=96,
    seconds=5,
):
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    actors = {}
    for actor, _, _, since in pages:
        start = date.fromisoformat(since)
        actors[actor] = min(start, actors.get(actor, start))
    linked = pinned(directory, actors, days, posts, dated, protected)
    index = directory / "references.json"
    state = (
        json.loads(index.read_bytes()) if index.exists() else {"hits": {}, "later": {}}
    )
    hits, later = state["hits"], state["later"]
    now = int(time.time())
    limit = time.monotonic() + seconds
    # Always follow prior successful lookups, including when today's I/O budget
    # is exhausted. Only new, unknown parent IDs consume the lookup budget.
    dirty = False
    seen = set()
    checked = 0

    def priority(identity):
        # Unseen parents precede expired negative entries, newest IDs first.
        return (later.get(identity, 0), -int(identity), identity)

    queue = [
        priority(identity) for identity in (dated.keys() | reposts.keys()) - protected
    ]
    heapify(queue)
    with closing(
        sqlite3.connect(archive.as_uri() + "?mode=ro", uri=True, timeout=0.25)
    ) as db:
        db.execute("PRAGMA query_only=ON")
        while queue:
            due, _, identity = heappop(queue)
            if identity in seen or identity in protected:
                continue
            seen.add(identity)
            previous = posts.get(identity, {})
            rows = list(linked.get(identity, ()))
            if (
                not rows
                and identity not in hits
                and due <= now
                and not any(previous.get(k) for k in ("text", "media", "article"))
                and checked < max_lookups
                and time.monotonic() < limit
            ):
                checked += 1
                ref = lookup(db, identity)
                if ref is False:
                    limit = 0
                elif ref and ref[2] in ("complete", "partial") and ref[0] and ref[1]:
                    hits[identity] = ref[:2]
                    later.pop(identity, None)
                else:
                    later[identity] = now + 21600
            # A short pin or a newly promoted timeline row must not erase a
            # formerly verified body or the edge to its own parent.
            if identity in hits:
                raw = timeline.verified_page_bytes(
                    archive.parent / "blobs", *hits[identity]
                )
                status = public_status(raw, identity)
                if status:
                    rows.append(status)
                else:
                    dirty = True
                    hits.pop(identity)
                    later[identity] = now + 21600
            merge_evidence(posts, protected, identity, rows)
            post = posts.get(identity, {})
            for field in ("reply_to", "quotes"):
                if field in post:
                    target = post[field].rsplit("/", 1)[-1]
                    if target not in seen:
                        heappush(queue, priority(target))
    if checked or dirty or not index.exists():
        save_index(index, state)
    return checked
