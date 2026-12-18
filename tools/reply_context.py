"""Resolve reachable public reply and quote context outside the producer DB."""

import json
import os
import sqlite3
import time
from contextlib import closing
from datetime import date
from tempfile import NamedTemporaryFile

if __package__:
    from . import replay_timeline as timeline
    from .context_graph import DEFAULT_DEPTH, has_body, walk
else:
    import replay_timeline as timeline
    from context_graph import DEFAULT_DEPTH, has_body, walk

# Each lookup is indexed by the exact parent ID. No scan of unrelated
# observations and no read transaction held across blob I/O.
LOOKUP = """
 SELECT o.raw_digest,b.size,o.status
 FROM sources s
 CROSS JOIN observations o ON o.source_id=s.id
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


def needs_article(post):
    article = post.get("article", {})
    return (
        timeline.numeric_id(article.get("id"))
        and timeline.numeric_id(post["author"].get("id"))
        and bool(article.get("preview_text"))
        and not article.get("text")
    )


def matches_article(post, status):
    # public_status has already checked the status ID and public visibility.
    return status["author"]["id"] == post["author"]["id"] and (
        status.get("article") is None
        or timeline.obj(status.get("article")).get("id") == post["article"]["id"]
    )


def add_article_body(post, status):
    """Supplement only the article, preserving the timeline post and preview."""
    article = timeline.public_article(timeline.obj(status.get("article")))
    text = article.get("text")
    target = post["article"]
    if not text or text.strip() in (
        target["preview_text"].strip(),
        article.get("preview_text", "").strip(),
    ):
        return False
    target["text"] = text
    timeline.merge_attachments(target, article)
    return True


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
        linked.setdefault(key, []).append(row)
        if key in dated and key in posts and posts[key].get("article", {}).get("id"):
            if not matches_article(posts[key], row):
                raise ValueError("conflicting public article snapshot")
            continue
        if actor not in actors:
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


def evidence_fields(post):
    # Small scalar fields which can be superseded while merging. Attachments
    # and URLs are already retained as sets by the compact parser.
    fields = {
        k: post.get(k)
        for k in ("text", "posted_at", "reply_to", "quotes", "thread_root")
    }
    for group in ("author", "article", "link_card"):
        fields.update(
            (f"{group}.{k}", v)
            for k, v in post.get(group, {}).items()
            if isinstance(v, str)
        )
    return fields


def merge_public_post(previous, candidate):
    if previous is None or previous == candidate:
        return candidate
    article_id = previous.get("article", {}).get("id")
    if (
        article_id
        and "article" in candidate
        and candidate["article"].get("id") != article_id
    ):
        candidate = candidate.copy()
        del candidate["article"]
    before = evidence_fields(previous)
    merged = timeline.merge_post(previous, candidate)
    after = evidence_fields(merged)
    for field, value in before.items():
        if value and value not in (after.get(field) or ""):
            variants = merged.setdefault("observed_variants", {}).setdefault(field, [])
            if value not in variants:
                variants.append(value)
    return merged


def merge_context(posts, context, protected):
    """Merge supplemental public cross-page rows after saving the base checkpoint."""
    for key, candidate in context.items():
        if key in protected:
            continue
        actor = posts.get(key, {}).get("author", {}).get("id")
        other = candidate["author"].get("id")
        if actor and other and actor != other:
            continue
        posts[key] = merge_public_post(posts.get(key), candidate)


def merge_evidence(posts, protected, identity, rows, conflicts=None):
    for row in rows:
        # Check nested quote authors too. Some previews report the author of
        # the quoting post. Never combine two speakers into a single body.
        branch = {}
        timeline.collect_post(row, branch, protected)
        for key, candidate in branch.items():
            actor = posts.get(key, {}).get("author", {}).get("id")
            other = candidate["author"].get("id")
            if actor and other and actor != other:
                if conflicts is None:
                    raise ValueError("conflicting author for public status")
                conflicts[key] = [actor, other]
                if key == identity:
                    break
                continue
            posts[key] = merge_public_post(posts.get(key), candidate)


# Bound independent public lookups within the publisher's existing lease.
# The timeline producer is always the only writer of archive.sqlite.
INTERVAL = 4
REQUESTS = 6
WINDOW = 32
PENDING = """
 SELECT w.state FROM sources s
 CROSS JOIN daily_capture_work w ON w.source_id=s.id
 WHERE s.provider='x' AND s.external_id=?
"""


def producer_busy(db, key):
    """Never race the producer's capture queue or retry a blocked ID."""
    try:
        row = db.execute(PENDING, (key,)).fetchone()
        return bool(row and row[0] != "complete")
    except sqlite3.OperationalError:
        return True


def fetch_missing(db, directory, index, state, candidates, posts, protected):
    if __package__:
        from .context_fetch import fetch_status
    else:
        from context_fetch import fetch_status

    deadline = time.monotonic() + WINDOW
    remote = state.setdefault("remote", {})
    retry = state.setdefault("retry", {})
    ready = []
    for key, article in candidates.items():
        # Give new missing bodies priority. Reserve some service for previews
        # whose own parents might only be visible at the status endpoint.
        if (
            (key in remote and not article)
            or key in protected
            or retry.get(key, 0) > time.time()
        ):
            continue
        if article and not needs_article(posts[key]):
            continue
        ready.append(key)
    missing, previews = [], []
    for key in sorted(
        ready, key=lambda k: (not candidates[k], retry.get(k, 0), -int(k))
    ):
        (previews if has_body(posts.get(key)) else missing).append(key)
    ordered = (
        missing[: REQUESTS - 1] + previews[:1] + missing[REQUESTS - 1 :] + previews[1:]
    )
    sent = recovered = 0
    outcomes = {}
    for key in ordered:
        if sent >= REQUESTS or time.monotonic() >= deadline:
            break
        delay = state.get("next_request", 0) - time.time()
        if delay > INTERVAL or time.monotonic() + max(0, delay) + 1 > deadline:
            break
        if producer_busy(db, key):
            continue
        if delay > 0:
            time.sleep(delay)
        # Persist a lease before I/O. A terminated replay will not immediately
        # repeat a request whose result was never recorded.
        state["next_request"] = time.time() + INTERVAL
        retry[key] = int(time.time()) + 600
        save_index(index, state)
        sent += 1
        code, raw, after = fetch_status(
            key, timeout=max(1, min(12, deadline - time.monotonic()))
        )
        outcomes[code] = outcomes.get(code, 0) + 1
        now = time.time()
        state["next_request"] = now + max(INTERVAL, after)
        status = public_status(raw, key) if code == 200 and raw else None
        existing = posts.get(key, {}).get("author", {}).get("id")
        if status and candidates[key]:
            if not matches_article(posts[key], status):
                status = None
            elif not add_article_body(posts[key], status):
                retry[key] = int(now) + max(21600, after)
                save_index(index, state)
                continue
        if status and existing in (None, status["author"]["id"]):
            folder = directory / "ancestors"
            folder.mkdir(mode=0o700, exist_ok=True)
            sha = timeline.digest(raw)
            with NamedTemporaryFile(dir=folder, delete=False) as f:
                try:
                    f.write(raw)
                    f.flush()
                    os.fsync(f.fileno())
                    os.replace(f.name, folder / sha)
                finally:
                    if os.path.exists(f.name):
                        os.unlink(f.name)
            remote[key] = [sha, len(raw)]
            retry.pop(key, None)
            state["later"].pop(key, None)
            if not candidates[key]:
                merge_evidence(posts, protected, key, [status], state["conflicts"])
            recovered += 1
        elif code in (401, 403, 404, 410, 451, 200):
            # No alternative endpoints or repeated probing of private statuses.
            retry[key] = 2**63 - 1
        else:
            retry[key] = int(now) + max(3600, after)
        if code in (401, 403, 429, 0) or code >= 500:
            state["next_request"] = now + max(
                900 if code in (401, 403, 429) else 60, after
            )
        save_index(index, state)
    print(
        f"Public context requests {sent}, verified {recovered}, response codes {outcomes}"
    )
    return recovered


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
    max_lookups=4096,
    seconds=12,
    depth=DEFAULT_DEPTH,
    fetch=False,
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
    remote = state.setdefault("remote", {})
    denied = state.setdefault("denied", {})
    conflicts = state["conflicts"] = {}
    now = int(time.time())
    limit = time.monotonic() + seconds
    checked = 0
    processed = set()
    candidates = {}  # ID -> whether the request is for a root article only.
    roots = (dated.keys() | reposts.keys()) - protected

    def resolve(key, level):
        nonlocal checked, limit
        if key in processed:
            return
        processed.add(key)
        rows = list(linked.get(key, ()))
        if key in remote:
            raw = timeline.verified_page_bytes(directory / "ancestors", *remote[key])
            status = public_status(raw, key)
            if not status:
                raise ValueError("invalid retained public ancestor")
            rows.append(status)

        post = posts.get(key, {})
        if not level and post.get("article", {}).get("text"):
            # A later full timeline must not turn a saved article into a tweet edit.
            if key in hits:
                timeline.verified_page_bytes(archive.parent / "blobs", *hits[key])
            return
        article = not level and needs_article(post)
        if article:
            for row in rows:
                if not matches_article(post, row) or add_article_body(post, row):
                    return

        # Inline previews can omit edges. A root can independently lack its article.
        if key not in hits and (article or not rows and (level or not has_body(post))):
            if later.get(key, 0) <= now:
                if checked >= max_lookups or time.monotonic() >= limit:
                    return
                checked += 1
                ref = lookup(db, key)
                if ref is False:
                    limit = 0
                    return
                if ref and ref[2] in ("complete", "partial") and ref[0] and ref[1]:
                    hits[key] = ref[:2]
                    later.pop(key, None)
                    denied.pop(key, None)
                else:
                    later[key] = now + 21600
                    if ref:
                        denied[key] = True
            if key not in hits and key not in denied and level:
                candidates[key] = False
        # Re-read prior positive evidence even after budgets run out, including
        # when the author has since entered the watch list.
        if key in hits:
            raw = timeline.verified_page_bytes(archive.parent / "blobs", *hits[key])
            status = public_status(raw, key)
            if status and article and matches_article(post, status):
                if add_article_body(post, status):
                    return
                hits.pop(key)
                later[key] = now + 21600
            elif status and not article:
                rows.append(status)
            else:
                hits.pop(key)
                later[key] = now + 21600
                denied[key] = True
        if article:
            if key not in denied:
                candidates[key] = True
            return
        # A manually pinned conflict is an input error and must fail closed.
        # For discovered data quarantine the conflicting observation, not the
        # entire rolling archive. Its original digest is retained in the index.
        merge_evidence(
            posts, protected, key, rows, None if key in linked else conflicts
        )

    with closing(
        sqlite3.connect(archive.as_uri() + "?mode=ro", uri=True, timeout=0.25)
    ) as db:
        db.execute("PRAGMA query_only=ON")
        walk(posts, roots, depth, resolve=resolve, blocked=protected)
        if fetch and candidates and limit:
            recovered = fetch_missing(
                db, directory, index, state, candidates, posts, protected
            )
            if recovered:
                # Expand newly found edges against local evidence immediately.
                # Any subsequent public requests wait for the next publish.
                walk(posts, roots, depth, resolve=resolve, blocked=protected)
    save_index(index, state)
    if conflicts:
        print(f"Skipped inconsistent context authors for {len(conflicts)} IDs")
    return checked
