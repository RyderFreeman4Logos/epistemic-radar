"""Resolve reachable public reply and quote context outside the producer DB."""

import json
import os
import sqlite3
import time
from collections import deque
from contextlib import closing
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
    if (
        not row
        or doc.get("code") != 200
        or not timeline.public_author(row)
        or (expected is not None and row["id"] != expected)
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


def same_evidence(folder, ref, row):
    """Views, likes and other volatile fields do not justify another snapshot."""
    if not ref:
        return False
    prior = public_status(timeline.verified_page_bytes(folder, *ref), row["id"])
    if not prior:
        raise ValueError("invalid retained public ancestor")

    def compact(status):
        branch, protected = {}, set()
        timeline.collect_post(status, branch, protected)
        return branch, protected

    return compact(prior) == compact(row)


def remember(state, source, key, ref):
    # A body-only refresh can omit the parent or quote. Keep distinct prior
    # blob references, never a second copy of the status or a second root.
    previous = state[source].get(key)
    if previous and previous[0] != ref[0]:
        prior = state.setdefault("prior", {}).setdefault(key, {})
        prior[previous[0]] = [source, previous[1]]
        prior.pop(ref[0], None)
    state[source][key] = list(ref)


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


def merge_evidence(posts, protected, identity, rows, conflicts, *, pins=0):
    nested = set()
    for index, row in enumerate(rows):
        # Check nested quote authors too. Some previews report the author of
        # the quoting post. Never combine two speakers into a single body.
        branch = {}
        timeline.collect_post(row, branch, protected)
        for key, candidate in branch.items():
            actor = posts.get(key, {}).get("author", {}).get("id")
            other = candidate["author"].get("id")
            if actor and other and actor != other:
                if index < pins or (pins and key == identity):
                    raise ValueError("conflicting author for public status")
                conflicts[key] = [actor, other]
                if key == identity:
                    break
                continue
            posts[key] = merge_public_post(posts.get(key), candidate)
            if key != identity:
                nested.add(key)
    return nested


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


def fetch_missing(db, directory, index, state, candidates, posts, protected, *, expand=None):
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
            (key in remote and not article and has_body(posts.get(key)))
            or key in protected
            or retry.get(key, 0) > time.time()
        ):
            continue
        if article and not needs_article(posts[key]):
            continue
        ready.append(key)
    missing, previews = deque(), deque()
    for key in sorted(
        ready, key=lambda k: (not candidates[k], retry.get(k, 0), -int(k))
    ):
        (previews if has_body(posts.get(key)) else missing).append(key)
    scheduled = set(candidates)
    sent = recovered = 0
    outcomes = {}
    while (missing or previews) and sent < REQUESTS and time.monotonic() < deadline:
        preview = previews and (not missing or sent == REQUESTS - 1)
        key = previews.popleft() if preview else missing.popleft()
        if key in protected or key not in candidates or (not preview and has_body(posts.get(key))):
            continue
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
        verified = status and existing in (None, status["author"]["id"])
        if verified:
            folder = directory / "ancestors"
            folder.mkdir(mode=0o700, exist_ok=True)
            sha = timeline.digest(raw)
            if not same_evidence(folder, remote.get(key), status):
                with NamedTemporaryFile(dir=folder, delete=False) as f:
                    try:
                        f.write(raw)
                        f.flush()
                        os.fsync(f.fileno())
                        os.replace(f.name, folder / sha)
                    finally:
                        if os.path.exists(f.name):
                            os.unlink(f.name)
                remember(state, "remote", key, (sha, len(raw)))
            retry.pop(key, None)
            state["later"].pop(key, None)
            if not candidates[key]:
                merge_evidence(posts, protected, key, [status], state["conflicts"])
            empty_runs = state.setdefault("empty_runs", {})
            if has_body(posts.get(key)):
                recovered += 1
                empty_runs.pop(key, None)
            else:
                # Check local evidence every six hours even as remote attempts slow down.
                runs = min(6, empty_runs.get(key, 0) + 1)
                empty_runs[key] = runs
                retry[key] = int(now) + max(min(21600 * 2**(runs - 1), 7 * 86400), after)
                state["later"][key] = int(now) + 21600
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
        if verified and not candidates[key] and expand:
            # Newly exposed parents share the same deadline, quota and cooldown.
            if not expand():
                break
            for parent in sorted(candidates.keys() - scheduled, key=int):
                if (not has_body(posts.get(parent)) and parent not in protected
                        and retry.get(parent, 0) <= time.time()):
                    missing.appendleft(parent)
            scheduled.update(candidates)
    print(
        f"Public context requests {sent}, verified {recovered}, response codes {outcomes}"
    )
    return recovered


def enrich(
    archive,
    directory,
    actors,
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
    # HTTP waits and mandatory spacing have their own deadline.
    lookup_left = seconds
    busy = False
    checked = 0
    processed = set()
    candidates = {}  # ID -> whether the request is for a root article only.
    roots = (dated.keys() | reposts.keys()) - protected

    rescan = False

    def resolve(key, level, *, supplement=False):
        nonlocal checked, lookup_left, busy, rescan
        if key in processed and not supplement:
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
        local = article or key in linked or supplement or (not rows and (level or not has_body(post)))
        local_ref = hits.get(key)
        deferred = False
        refresh = key in later and not has_body(post)
        if (refresh or (key not in hits and local)) and later.get(key, 0) <= now:
            if checked >= max_lookups or lookup_left <= 0:
                deferred = True
            else:
                checked += 1
                started = time.monotonic()
                ref = lookup(db, key)
                lookup_left -= time.monotonic() - started
                if ref is False:
                    busy = deferred = True
                    lookup_left = 0
                elif ref and ref[2] in ("complete", "partial") and ref[0] and ref[1]:
                    local_ref = ref[:2]
                    later.pop(key, None)
                    denied.pop(key, None)
                else:
                    later[key] = now + 21600
                    if ref:
                        denied[key] = True
        # Re-read prior positive evidence even after budgets run out, including
        # when the author has since entered the watch list.
        if local_ref:
            raw = timeline.verified_page_bytes(archive.parent / "blobs", *local_ref)
            status = public_status(raw, key)
            if status and local_ref != hits.get(key):
                # New automatic observations cannot invalidate a verified pin.
                if key in linked and status["author"]["id"] != linked[key][0]["author"]["id"]:
                    conflicts[key] = [linked[key][0]["author"]["id"], status["author"]["id"]]
                    later[key] = now + 21600
                    local_ref = hits.get(key)
                    status = (public_status(timeline.verified_page_bytes(archive.parent / "blobs", *local_ref), key)
                              if local_ref else None)
                elif not same_evidence(archive.parent / "blobs", hits.get(key), status):
                    remember(state, "hits", key, local_ref)
            if status and article and matches_article(post, status):
                if add_article_body(post, status):
                    return
                hits.pop(key, None)
                later[key] = now + 21600
            elif status and not article:
                rows.append(status)
            elif local_ref:
                hits.pop(key, None)
                later[key] = now + 21600
                denied[key] = True
        if article:
            if not deferred and key not in denied and key not in conflicts:
                candidates[key] = True
            return
        prior_refs = state.get("prior", {}).get(key, {}) if key in remote or key in hits else {}
        for sha, (source, size) in prior_refs.items():
            folder = directory / "ancestors" if source == "remote" else archive.parent / "blobs"
            prior = public_status(timeline.verified_page_bytes(folder, sha, size), key)
            if prior:
                rows.append(prior)
        # A manually pinned conflict is an input error and must fail closed.
        # For discovered data quarantine the conflicting observation, not the
        # entire rolling archive. Its original digest is retained in the index.
        if rows:
            nested = merge_evidence(posts, protected, key, rows, conflicts, pins=len(linked.get(key, ())))
            # Another branch may just have supplied the body/edges of a visited ID.
            if supplement or nested & processed:
                rescan = True

        if deferred:
            return  # Reuse verified evidence, but never probe before a due local check.
        merged = posts.get(key, {})
        empty = not has_body(merged)
        if empty and rows:
            later.setdefault(key, now + 21600)
        if (level or (empty and key in dated and merged.get("reply_to"))) and (empty or not rows):
            if key not in denied and key not in conflicts and key not in protected:
                candidates[key] = False

    def expand():
        nonlocal rescan
        while True:
            rescan = False
            _, edges = walk(posts, roots, depth, resolve=resolve, blocked=protected)
            # A root can become an ancestor after resolving another branch.
            # Try local evidence for these IDs only after missing ancestors.
            if depth and not rescan:
                shared = {e["target"] for e in edges} & roots
                unverified = shared - hits.keys() - remote.keys() - linked.keys() - protected
                for key in sorted(unverified, key=int, reverse=True):
                    if checked >= max_lookups or lookup_left <= 0:
                        break
                    if later.get(key, 0) <= now and has_body(posts.get(key)) and not needs_article(posts[key]):
                        resolve(key, 0, supplement=True)
            if not rescan:
                return not busy

    with closing(
        sqlite3.connect(archive.as_uri() + "?mode=ro", uri=True, timeout=0.25)
    ) as db:
        db.execute("PRAGMA query_only=ON")
        expand()
        if fetch and candidates and not busy:
            fetch_missing(db, directory, index, state, candidates, posts, protected, expand=expand)
    save_index(index, state)
    if conflicts:
        print(f"Skipped inconsistent context authors for {len(conflicts)} IDs")
    return checked
