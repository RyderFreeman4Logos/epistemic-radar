"""Index dated posts already present in the producer's verified timeline pages."""
import argparse
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
import gzip
import ipaddress
import json
import math
from pathlib import Path
import re
import sqlite3
import stat
import sys
from tempfile import NamedTemporaryFile
from time import monotonic
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
import zlib

if __package__:
    from .post_markdown import SCHEMA, post_locations, render_day
    from .context_graph import DEFAULT_DEPTH, has_body, targets, validate_depth, walk
    from .sync_corpus import ID, POST, START, TIMEZONE, URL, digest, write_json
    from .watch_scope import watch_starts
else:
    from post_markdown import SCHEMA, post_locations, render_day
    from context_graph import DEFAULT_DEPTH, has_body, targets, validate_depth, walk
    from sync_corpus import ID, POST, START, TIMEZONE, URL, digest, write_json
    from watch_scope import watch_starts


ZONE = ZoneInfo(TIMEZONE)
POST_ID = re.compile(r"[0-9]{1,30}")
HOST_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", re.I)
LOCAL_DOMAINS = {"alt", "example", "home", "internal", "invalid", "lan", "local", "localhost", "onion", "test"}
MAX_PAGE_BYTES = 8 * 1024 * 1024


def numeric_id(value):
    return isinstance(value, str) and POST_ID.fullmatch(value) is not None


def quoted_status(row):
    # Fx can pair a nested author's text with the ID of a different ancestor.
    quote = obj(row.get("quote"))
    key = link_id(quote, "id")
    stamp = quote.get("created_timestamp")
    if key and len(key) >= 18 and type(stamp) is int and stamp > 0:
        created = ((int(key) >> 22) + 1288834974657) // 1000
        if abs(created - stamp) > 1:
            return {}
    return quote


def record(row, actor, page_hash, index, start=START):
    if not isinstance(row, dict) or not numeric_id(row.get("id")):
        return None
    item = {
        "post_url": f"https://x.com/i/status/{row['id']}",
        "x_account_id": actor,
        "raw_page_sha256": page_hash,
        "raw_row": index,
    }
    reposter = row.get("reposted_by")
    if reposter is not None:
        if not isinstance(reposter, dict) or reposter.get("id") != actor:
            return None
        return None, {**item, "kind": "repost", "activity_time": None}
    author = row.get("author")
    if not isinstance(author, dict) or author.get("id") != actor:
        return None
    stamp = row.get("created_timestamp")
    if type(stamp) is not int or not 0 <= stamp < 4_102_444_800:
        return None
    posted = datetime.fromtimestamp(stamp, timezone.utc)
    day = posted.astimezone(ZONE).date()
    if day < start:
        return None
    item.update(kind="original", posted_at=posted.isoformat())
    reply = reply_id(row)
    quote = quoted_status(row)
    if reply:
        item.update(kind="reply", reply_to=post_url(reply))
    if isinstance(quote, dict) and numeric_id(quote.get("id")):
        if item["kind"] == "original":
            item["kind"] = "quote"
        item["quotes"] = f"https://x.com/i/status/{quote['id']}"
    return day.isoformat(), item


def snapshot_expired(wal, elapsed):
    if elapsed < 240:
        return False
    if elapsed >= 480:
        return True
    # Give a growing archive one extra interval only while WAL retention is small.
    try:
        return wal.stat().st_size >= 128 * 1024 * 1024
    except OSError:
        return True


def read_pages(archive, starts, end, *, coverage=False, head_rows=None, approved=None):
    # Start with the small watch list. Use the producer's account/timezone/day
    # and window/attempt/page indexes before extracting any page evidence.
    bindings = """
        FROM json_each(:approved) approved
        CROSS JOIN daily_watch_bindings b ON b.watch_key=approved.key
        LEFT JOIN daily_account_resolutions r ON r.watch_key=b.watch_key
    """
    actor_id = "coalesce(json_extract(r.identity,'$.user_id'),json_extract(b.identity,'$.user_id'))"
    approved_windows = f"""
        {bindings}
        CROSS JOIN daily_windows w ON w.account_id=b.account_id
            AND w.timezone=:timezone AND w.local_date BETWEEN approved.value AND :end
    """
    # Keep the attempt start, not a page's file mtime or the finish of a
    # resumed scan. Only page one with an explicit null cursor can be a head.
    scope = f"""
        WITH windows AS MATERIALIZED (
            SELECT w.id,w.local_date,w.utc_end,w.state,{actor_id} actor
            {approved_windows}
            WHERE b.watch_key=json_extract(w.manifest,'$.watch.key')
        )
        SELECT w.local_date,w.actor,w.state,
            max(CASE WHEN p.page IS NOT NULL AND a.started_at<w.utc_end THEN a.started_at END),
            max(CASE WHEN p.page IS NOT NULL AND a.started_at>=w.utc_end THEN a.started_at END)
        FROM windows w LEFT JOIN daily_attempts a ON a.window_id=w.id
        LEFT JOIN daily_pages p ON p.window_id=a.window_id AND p.attempt=a.attempt AND p.page=1
            AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
            AND json_extract(p.evidence,'$.page.http_status')=200
            AND json_type(p.evidence,'$.page.request_cursor')='null'
        GROUP BY w.id
    """
    # On resume the collector re-reads one page. It stores that response in
    # overlap_raw without counting it as a new page. A terminal attempt can
    # clear its cursor, but the first normal page retains the same reference.
    # Only the original page checkpoints above establish homepage coverage.
    sql = f"""
        WITH windows AS MATERIALIZED (
            SELECT w.id,approved.value AS start,approved.key AS watch_key,
                json_extract(w.manifest,'$.watch.key') AS owner,
                {actor_id} AS actor
            {approved_windows}
        ), resumes AS (
            SELECT w.actor,w.start,coalesce(p.cursor,a.cursor) AS cursor
            FROM windows w CROSS JOIN daily_attempts a ON a.window_id=w.id
            LEFT JOIN daily_pages p ON p.window_id=a.window_id AND p.attempt=a.attempt AND p.page=1
            WHERE w.watch_key=w.owner AND a.finished_at IS NOT NULL
              AND json_extract(a.watch,'$.key')=w.watch_key
              AND json_extract(a.watch,'$.provider')='x'
              AND coalesce(json_extract(a.watch,'$.user_id'),w.actor)=w.actor
        ), overlaps AS MATERIALIZED (
            SELECT DISTINCT actor,start,json_extract(cursor,'$.overlap_raw') AS digest
            FROM resumes
            WHERE json_extract(cursor,'$.provider')='fx-twitter-v2'
              AND json_extract(cursor,'$.version')=1 AND json_type(cursor,'$.scan')='object'
              AND json_type(cursor,'$.overlap_raw')='text'
        )
        SELECT w.actor,
            json_extract(p.evidence,'$.page.raw_digest'), json_extract(p.evidence,'$.page.raw_bytes'),
            w.start
        FROM windows w CROSS JOIN daily_pages p ON p.window_id=w.id
        WHERE json_extract(p.evidence,'$.provider')='fx-twitter-v2'
          AND json_extract(p.evidence,'$.page.http_status')=200
        UNION
        SELECT o.actor,o.digest,b.size,o.start
        FROM overlaps o LEFT JOIN blobs b ON b.digest=o.digest
    """
    started = monotonic()
    with closing(sqlite3.connect(archive.as_uri() + "?mode=ro", uri=True, timeout=5)) as db:
        db.execute("PRAGMA query_only=ON")
        if coverage:
            wal = archive.with_name(archive.name + "-wal")
            db.set_progress_handler(lambda: snapshot_expired(wal, monotonic() - started), 10_000)
        db.execute("BEGIN")
        params = {"timezone": TIMEZONE, "end": end.isoformat(),
                  "approved": json.dumps({key: start.isoformat() for key, start in starts.items()})}
        if approved is not None:
            # A watched author can appear on a peer's page before their own first scan.
            for actor, since in db.execute(f"SELECT {actor_id}, min(approved.value) {bindings} GROUP BY 1", params):
                if numeric_id(actor):
                    approved[actor] = date.fromisoformat(since)
        pages = db.execute(sql, params).fetchall()
        heads = db.execute(scope, params).fetchall() if coverage else []
    counts = {}
    for day, actor, state, live, closed in heads:
        qualifying = closed if closed is not None or day != params["end"] else live
        complete = state == "complete" and closed is not None
        count = counts.setdefault(day, {"windows": 0, "verified_heads": 0, "complete_windows": 0})
        count["windows"] += 1
        count["verified_heads"] += int(qualifying is not None)
        count["complete_windows"] += int(complete)
        if head_rows is not None:
            head_rows.append((day, actor, live, closed, qualifying, complete))
    if coverage:
        print(f"SQLite snapshot closed after {monotonic() - started:.1f}s, "
              f"{len(pages)} page references", file=sys.stderr)
    # Sort after closing the SQLite snapshot so this work does not hold up
    # the writer's WAL checkpoint. Non-text values still go through validation.
    pages.sort(key=lambda page: (str(page[0]), str(page[1])))
    return pages, counts


def verified_page_bytes(blobs, page_hash, size):
    if not isinstance(page_hash, str) or not ID.fullmatch(page_hash):
        raise ValueError("invalid page ID")
    if type(size) is not int or not 0 < size <= MAX_PAGE_BYTES:
        raise ValueError("invalid page size")
    blob = blobs / page_hash
    info = blob.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_size != size:
        raise ValueError("invalid page file")
    raw = blob.read_bytes()
    if digest(raw) != page_hash:
        raise ValueError("page hash mismatch")
    return raw


def load_page(blobs, page_hash, size):
    page = json.loads(verified_page_bytes(blobs, page_hash, size))
    if not isinstance(page, dict) or page.get("code") != 200 or not isinstance(page.get("results"), list):
        raise ValueError("invalid Fx timeline page")
    return page["results"]


def obj(value):
    return value if isinstance(value, dict) else {}


def array(value):
    return value if isinstance(value, list) else []


def source_text(value):
    return value if isinstance(value, str) and value.strip() else None


def post_url(post_id):
    return f"https://x.com/i/status/{post_id}"


def link_id(value, field):
    if numeric_id(value.get(field)):
        return value[field]
    url = source_text(value.get("url"))
    match = POST.fullmatch(url) if url else None
    return match[1] if match else None


@lru_cache(maxsize=4096)
def public_host(host):
    if "%" in host:
        return False
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        labels = host.rstrip(".").encode("idna").decode("ascii").split(".")
        suffix = labels[-1].lower()
        return (len(labels) > 1 and not suffix[0:1].isdigit() and suffix not in LOCAL_DOMAINS
                and labels[-2:] != ["home", "arpa"] and all(HOST_LABEL.fullmatch(label) for label in labels))
    return address.is_global and not address.is_multicast and not address.is_reserved


def public_url(value, *, media=False):
    if not source_text(value) or any(char == "\\" or char.isspace() or ord(char) < 32 for char in value):
        return None
    try:
        parsed = urlsplit(value)
        if (parsed.scheme in ("http", "https") and parsed.hostname and parsed.username is None
                and public_host(parsed.hostname)):
            return parsed._replace(query="", fragment="").geturl() if media else value
    except (UnicodeError, ValueError):
        pass
    return None


def profile(value):
    selected = {"id": value["id"]} if numeric_id(value.get("id")) else {}
    for field, renamed in (("screen_name", "handle"), ("name", "name")):
        if text := source_text(value.get(field)):
            selected[renamed] = text
    return selected


def public_media(value):
    media = {}
    for field in ("url", "thumbnail_url"):
        if url := public_url(value.get(field), media=True):
            media[field] = url
    if not media:
        return None
    for field, renamed in (("type", "type"), ("id", "id"), ("format", "format"), ("altText", "alt_text")):
        if text := source_text(value.get(field)):
            media[renamed] = text
    for field in ("width", "height", "duration"):
        number = value.get(field)
        if type(number) in (int, float) and 0 <= number < math.inf:
            # An integral JSON float and an integer compare equal in Python.
            # Give them identical output bytes regardless of page arrival order.
            media[field] = int(number) if type(number) is float and number.is_integer() else number
    return media


def public_article(value):
    article = {field: value[field] for field in ("id", "title", "preview_text", "created_at", "modified_at")
               if source_text(value.get(field))}
    content = obj(value.get("content"))
    paragraphs = [text for block in array(content.get("blocks")) if (text := source_text(obj(block).get("text")))]
    links = []
    for entity in array(content.get("entityMap")):
        entry = obj(obj(entity).get("value"))
        data = obj(entry.get("data"))
        if entry.get("type") == "MARKDOWN" and (markdown := source_text(data.get("markdown"))):
            paragraphs.append(markdown)
        if entry.get("type") == "LINK" and (url := public_url(data.get("url"))):
            links.append(url)
    if paragraphs:
        article["text"] = "\n\n".join(paragraphs)
    if links:
        article["links"] = sorted(set(links))
    media = [obj(value.get("cover_media")), *array(value.get("media_entities"))]
    if media := [item for raw in media if (item := public_media(obj(raw)))]:
        article["media"] = media
    return article


def reply_id(row):
    parent = link_id(obj(row.get("replying_to")), "status")
    alternate = row.get("replying_to_status")
    return parent or (alternate if numeric_id(alternate) else None)


def public_author(row):
    author = obj(row.get("author"))
    if (numeric_id(author.get("id")) and numeric_id(row.get("id"))
            and row.get("type") in ("status", "tweet") and author.get("protected") is False):
        return author["id"]


def compact_post(row, identity):
    plain = obj(row.get("raw_text"))
    body = source_text(plain.get("text")) or source_text(row.get("text"))
    stamp = row.get("created_timestamp")
    posted = datetime.fromtimestamp(stamp, timezone.utc).isoformat() if type(stamp) is int and 0 <= stamp < 4_102_444_800 else None
    result = {"post_id": identity, "post_url": post_url(identity), "author": profile(obj(row.get("author"))),
              "posted_at": posted, "kind": "original", "text": body}
    reply = reply_id(row)
    if reply and reply != identity:
        result.update(kind="reply", reply_to=post_url(reply))
    quote = link_id(quoted_status(row), "id")
    if quote and quote != identity:
        result["quotes"] = post_url(quote)
        if not reply:
            result["kind"] = "quote"
    thread = row.get("conversation_id")
    if numeric_id(thread) and thread != identity:
        result["thread_root"] = post_url(thread)
    card = obj(row.get("card"))
    links = {url for raw in URL.findall(body or "") if (url := public_url(raw.rstrip(".,，。")))}
    for facet in array(plain.get("facets")):
        facet = obj(facet)
        if facet.get("type") == "url":
            if url := public_url(facet.get("replacement")) or public_url(facet.get("original")):
                links.add(url)
    if url := public_url(card.get("url")):
        links.add(url)
        result["link_card"] = {"url": url}
        for field in ("title", "description"):
            if text := source_text(card.get(field)):
                result["link_card"][field] = text
    if links:
        result["links"] = sorted(links)
    source_media = obj(row.get("media"))
    raw_media = array(source_media.get("all")) or [*array(source_media.get("photos")), *array(source_media.get("videos"))]
    if media := [item for raw in [*raw_media, source_media.get("external")] if (item := public_media(obj(raw)))]:
        result["media"] = media
    if article := public_article(obj(row.get("article"))):
        result["article"] = article
    return result


def detail_rank(value):
    text = len(value.get("text", "")) if isinstance(value, dict) else 0
    return text, len(value), json.dumps(value, sort_keys=True)


def merge_attachments(previous, selected):
    if selected.get("media") and previous.get("media") != selected["media"]:
        # Different observations may expose different attachments or alt text.
        # Only collapse exact duplicates, preserving distinct URLs and metadata.
        if not previous.get("media"):
            previous["media"] = selected["media"]
        else:
            variants = {json.dumps(m, sort_keys=True): m for m in previous["media"] + selected["media"]}
            previous["media"] = [variants[k] for k in sorted(variants)]
    if "links" in selected:
        previous["links"] = sorted(set(previous.get("links", ())) | set(selected["links"]))


def merge_post(previous, selected):
    if previous is None or previous == selected:
        return selected
    previous["text"] = max((previous["text"], selected["text"]), key=lambda text: (len(text or ""), text or ""))
    merge_attachments(previous, selected)
    if "article" in selected:
        article = previous.setdefault("article", {})
        merge_attachments(article, selected["article"])
        for key, value in selected["article"].items():
            if key not in ("links", "media"):
                article[key] = max(article.get(key, ""), value, key=lambda text: (len(text), text))
    for field in ("author", "link_card"):
        if field not in previous and field in selected:
            previous[field] = selected[field]
        elif field in previous and field in selected and previous[field] != selected[field]:
            previous[field] = max(previous[field], selected[field], key=detail_rank)
    for field in ("posted_at", "reply_to", "quotes", "thread_root"):
        if field in selected and selected[field] is not None:
            previous[field] = min(previous.get(field) or selected[field], selected[field])
    previous["kind"] = "reply" if "reply_to" in previous else "quote" if "quotes" in previous else "original"
    return previous


def collect_post(row, posts, protected):
    seen = set()
    while identity := link_id(row, "id"):
        if identity in seen:
            break
        seen.add(identity)
        if obj(row.get("author")).get("protected") is True:
            protected.add(identity)
            break
        if identity not in protected:
            candidate = compact_post(row, identity)
            previous = posts.get(identity)
            if previous:
                old = previous["author"].get("id")
                new = candidate["author"].get("id")
                if old and new and old != new:
                    # A nested preview must never change the speaker or body of a direct observation.
                    if len(seen) > 1:
                        break
                    previous = None
            posts[identity] = merge_post(previous, candidate)
        row = quoted_status(row)


def contextual_post(post, posts, canonical, embedded, distances):
    result = post.copy()
    for link, state in (("reply_to", "reply_context"), ("thread_root", "thread_context"), ("quotes", "quote_context")):
        if link not in result:
            continue
        identity = result[link].rsplit("/", 1)[-1]
        target = posts.get(identity)
        if not has_body(target) and not (target and identity in distances and any(targets(target))):
            result[state] = "link_only"
        elif identity in canonical:
            result[state] = "archived"
        elif link == "thread_root":
            result[state] = "link_only"
        elif identity not in distances:
            result[state] = "depth_limit"
        elif identity in embedded or distances[identity] != distances[post["post_id"]] + 1:
            result[state] = "inline_elsewhere"
        else:
            embedded.add(identity)
            result[state] = "inline"
            field = "quote_post" if link == "quotes" else "reply_post"
            result[field] = contextual_post(target, posts, canonical, embedded, distances)
    return result


def compact_rows(days, posts, dated, reposts, protected, depth=DEFAULT_DEPTH):
    for identity in protected:
        posts.pop(identity, None)
    canonical = (dated.keys() | reposts.keys()) & posts.keys()
    # Place shared bodies only on a shortest path. A long chain rendered first
    # must never truncate a branch that is also one hop from a later root.
    distances, _ = walk(posts, canonical, depth)
    embedded = set()
    undated = []
    for identity in sorted(canonical, key=lambda key: (dated.get(key, ("", ""))[1] or "~", post_url(key))):
        post = contextual_post(posts[identity], posts, canonical, embedded, distances)
        if identity in reposts:
            post["reposted_by"] = [info for _, info in sorted(reposts[identity].items())]
            post["repost_time"] = None
        if identity in dated:
            day, post["posted_at"] = dated[identity]
            days[day][identity] = post
        else:
            post["kind"] = "repost"
            undated.append(post)
    return undated


def write_output(path, data):
    temporary = path.with_suffix(".next")
    temporary.write_bytes(data)
    temporary.replace(path)
    return digest(data)


def write_rows(output, title, rows, *, lookup):
    compact = lookup is not None
    path = output / f"{title}.{'md' if compact else 'jsonl'}"
    if compact:
        data = render_day(title, rows)
        locations = post_locations(data, rows)
        for identity, line in locations.items():
            shard = lookup[identity[-2:].zfill(2)]
            if identity in shard:
                raise ValueError(f"duplicate post heading for {identity}")
            shard[identity] = f"{path.name}#L{line}"
    else:
        data = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in rows).encode()
    return {"path": path.name, "rows": len(rows), "sha256": write_output(path, data)}


# A disposable checkpoint contains only merged data and its input references.
# Every run still verifies the raw files. A new day, changed parser or removed
# reference discards the checkpoint so an old contribution cannot leak back.
MAX_CHECKPOINT_BYTES = 192 * 1024 * 1024


def replay_version(today):
    parser = Path(__file__)
    return [today.isoformat(), TIMEZONE, digest(parser.read_bytes()),
            digest(parser.with_name("sync_corpus.py").read_bytes())]


def load_checkpoint(path, pages, version):
    if path is not None:
        try:
            with gzip.open(path, "rb") as stream:
                checksum = stream.readline(66)
                data = stream.read(MAX_CHECKPOINT_BYTES + 1)
            if len(data) <= MAX_CHECKPOINT_BYTES and checksum == (digest(data) + "\n").encode():
                saved = json.loads(data)
                if saved["version"] == version:
                    refs = {tuple(row) for row in saved["pages"]}
                    if refs.issubset(pages):
                        dated = {key: tuple(value) for key, value in saved["dated"].items()}
                        return refs, saved["posts"], dated, saved["reposts"], set(saved["protected"]), saved["context"]
        except (OSError, EOFError, ValueError, KeyError, TypeError, AttributeError, zlib.error):
            pass
    return set(), {}, {}, {}, set(), {}


def save_checkpoint(path, version, pages, posts, dated, reposts, protected, context):
    state = {"version": version, "pages": pages, "posts": posts, "dated": dated,
             "reposts": reposts, "protected": sorted(protected), "context": context}
    data = json.dumps(state, ensure_ascii=False, separators=(",", ":")).encode("utf-8", errors="backslashreplace")
    if len(data) > MAX_CHECKPOINT_BYTES:
        return
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            try:
                with gzip.GzipFile(fileobj=stream, mode="wb", compresslevel=1) as zipped:
                    zipped.write((digest(data) + "\n").encode())
                    zipped.write(data)
                stream.flush()
                temporary.replace(path)
            finally:
                temporary.unlink(missing_ok=True)
    except OSError:
        print("Replay checkpoint unavailable. Full replay remains available.", file=sys.stderr)


def run(archive, watch_keys, output, *, compact=False, checkpoint=None, reply_store=None,
        context_depth=DEFAULT_DEPTH, fetch_context=False):
    validate_depth(context_depth)
    if fetch_context and (not compact or reply_store is None):
        raise ValueError("public context lookup requires compact mode and a private reply store")
    starts = watch_starts(watch_keys, START)
    if not starts:
        raise ValueError("missing approved watch keys")
    archive = archive.resolve()
    today = datetime.now(ZONE).date()
    if checkpoint is not None and (not compact or checkpoint.resolve().is_relative_to(output.resolve())):
        raise ValueError("keep the compact replay checkpoint outside the output directory")
    heads = []
    approved = {}
    if compact:
        pages, coverage = read_pages(archive, starts, today, coverage=True, head_rows=heads, approved=approved)
    else:
        pages, coverage = read_pages(archive, starts, today, coverage=False)
    if compact:
        for account, _, _, since in pages:
            if numeric_id(account):
                start = date.fromisoformat(since)
                approved[account] = min(start, approved.get(account, start))
    version = replay_version(today) if checkpoint is not None else None
    if version is not None:
        # A new actor can make a reply on an already parsed page eligible.
        version.append(sorted([[k, v.isoformat()] for k, v in approved.items()]))
    start = min(START, *starts.values())
    days = {(start + timedelta(days=i)).isoformat(): {} for i in range((today - start).days + 1)}
    cached, posts, dated, reposts, protected, context = load_checkpoint(checkpoint, pages, version)
    accounts = set()
    excluded = 0
    for actor, page_hash, size, account_start in pages:
        if not numeric_id(actor):
            excluded += 1
            continue
        try:
            if (actor, page_hash, size, account_start) in cached:
                verified_page_bytes(archive.parent / "blobs", page_hash, size)
                accounts.add(actor)
                continue
            rows = load_page(archive.parent / "blobs", page_hash, size)
        except (OSError, ValueError):
            excluded += 1
            continue
        accounts.add(actor)
        account_start = date.fromisoformat(account_start)
        contextual = {}
        parents = []
        for index, row in enumerate(rows):
            parsed = record(row, actor, page_hash, index, account_start)
            # Fx can return a watched author's reply on another account's page.
            # The page still counts only for its original owner. Untargeted
            # authors are usable only through a reachable parent edge.
            if compact and parsed is None and isinstance(row, dict) and row.get("reposted_by") is None:
                if actual := public_author(row):
                    if actual != actor and actual in approved:
                        parsed = record(row, actual, page_hash, index, approved[actual])
                    if parsed is None:
                        contextual.setdefault(row["id"], []).append(row)
            if parsed is None:
                continue
            day, item = parsed
            if day is not None and day not in days:
                continue
            if compact:
                identity = row["id"]
                # A repost cannot change a dated speaker or carry its attribution to another speaker.
                if identity in posts and (identity in dated or identity in reposts):
                    author = obj(row.get("author"))
                    if author.get("id") != posts[identity]["author"].get("id"):
                        if day is None and identity in dated:
                            if author.get("protected") is True:
                                protected.add(identity)
                            continue
                        dated.pop(identity, None)
                        reposts.pop(identity, None)
                        del posts[identity]
                collect_post(row, posts, protected)
                if parent := reply_id(row):
                    parents.append(parent)
                if day is None:
                    identity_fields = profile(row["reposted_by"])
                    actors = reposts.setdefault(identity, {})
                    previous = actors.get(actor)
                    if previous is None or (len(identity_fields), sorted(identity_fields.items())) > (len(previous), sorted(previous.items())):
                        actors[actor] = identity_fields
                    # The timestamp belongs to the original reply. Repost time stays unknown.
                    actual = public_author(row)
                    if actual not in approved or reply_id(row) in (None, identity):
                        continue
                    original = record({**row, "reposted_by": None}, actual, page_hash, index, approved[actual])
                    if not original or original[0] not in days:
                        continue
                    day, item = original
                observation = day, item["posted_at"]
                dated[identity] = min(observation, dated.get(identity, observation))
            else:
                by_id = reposts if day is None else days[day]
                by_id.setdefault((actor, item["post_url"]), item)

        # Same-page reply ancestors outrank nested previews, never dated posts or reposts.
        while parents and contextual:
            key = parents.pop()
            if key in dated or key in reposts:
                continue
            for row in contextual.pop(key, ()):
                collect_post(row, posts, protected)
                if parent := reply_id(row):
                    parents.append(parent)
        for observations in contextual.values():
            for row in observations:
                collect_post(row, context, protected)

    if not accounts:
        raise ValueError("no approved, verified timeline pages")
    if compact and excluded:
        raise ValueError(f"cannot refresh compact archive with {excluded} unreadable timeline pages")
    if reply_store is not None and (not compact or reply_store.resolve().is_relative_to(output.resolve())):
        raise ValueError("keep public reply inputs outside the compact archive")
    if checkpoint is not None and len(cached) != len(pages):
        save_checkpoint(checkpoint, version, pages, posts, dated, reposts, protected, context)
    if compact:
        if __package__:
            from .reply_context import enrich, merge_context
        else:
            from reply_context import enrich, merge_context
        merge_context(posts, context, protected)
    if reply_store is not None:
        checked = enrich(archive, reply_store, approved, days, posts, dated, reposts, protected,
                         depth=context_depth, fetch=fetch_context)
        print(f"Checked {checked} local reply references", file=sys.stderr)
    undated = compact_rows(days, posts, dated, reposts, protected, context_depth) if compact else [reposts[key] for key in sorted(reposts)]
    output.mkdir(parents=True, exist_ok=True)
    lookup = {f"{i:02d}": {} for i in range(100)} if compact else None
    catalog = {
        "schema": SCHEMA if compact else "radar-timeline-observations-v1",
        "timezone": TIMEZONE,
        "target_accounts": len(starts),
        "accounts_with_verified_pages": len(accounts),
        "coverage": "partial",
        "days": [
            {"date": day, **write_rows(output, day, sorted(
                items.values(), key=lambda item: (item["posted_at"], item["post_url"])), lookup=lookup)}
            for day, items in days.items()
            if items or day >= START.isoformat()
        ],
        "undated_reposts": write_rows(output, "undated-reposts", undated, lookup=lookup),
    }
    if compact:
        catalog["lookup"] = {}
        for suffix, shard in lookup.items():
            data = "".join(f"{key}\t{shard[key]}\n" for key in sorted(shard)).encode("ascii")
            catalog["lookup"][suffix] = write_output(output / f"lookup-{suffix}.tsv", data)
        for entry in catalog["days"]:
            entry["coverage"] = coverage.get(entry["date"], {"windows": 0, "verified_heads": 0, "complete_windows": 0})
        if __package__:
            from .freshness import snapshot
        else:
            from freshness import snapshot
        status = snapshot(days, heads, starts, today, catalog["days"])
        write_json(output / "freshness.json", status)
        catalog["freshness"] = {"path": "freshness.json", "sha256": digest((output / "freshness.json").read_bytes())}
        lines = ["| 日期 | 入库推文 | 当天读到首页 | 日终后读到首页 | 已登记窗口 | 已核验完整 |",
                 "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for entry in reversed(catalog["days"]):
            count = entry["coverage"]
            meta = status["days"][entry["date"]]
            lines.append(f"| [{entry['date']}]({entry['path']}) | {entry['rows']} | "
                         f"{meta['live_heads']} | {meta['postclose_heads']} | "
                         f"{count['windows']} | {count['complete_windows']} |")
        days_index = "\n".join(lines)
        (output / "README.md").write_text(
            "# 推文目录\n\n按洛杉矶日期归档。推文标题里的时间使用 UTC。"
            "过去日期的首页须在日终后取回。当天显示已取回的首页，完整性在日终后核验。\n\n"
            f"最近一次成功首页检查开始于 {status['last_head_utc'] or '未知'}。"
            "计数仅代表该版本。查看[各账号的首页和发帖时间](freshness.json)及"
            "[发布状态和延迟判读](../docs/operations.md#freshness)。\n\n"
            "按推文 ID 末两位打开索引（如 [lookup-42.tsv](lookup-42.tsv)），"
            "查找完整 ID，按文件名和行号定位原帖或内嵌上下文。\n\n"
            f"{days_index}\n\n[转发时间未知](undated-reposts.md) · {len(undated)} 条\n",
            encoding="utf-8",
        )
    else:
        catalog.update(verified_account_pages=len(pages) - excluded, excluded_account_pages=excluded)
    write_json(output / "catalog.json", catalog)
    if checkpoint is not None:
        print(f"Checked {len(pages)} pages, reused {len(cached)} parsed pages", file=sys.stderr)
    undated_label = "records" if compact else "observations"
    print(f"{sum(day['rows'] for day in catalog['days'])} dated posts, "
          f"{len(undated)} undated repost {undated_label}, {len(accounts)}/{len(starts)} accounts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--watch-keys", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--compact", action="store_true", help="write searchable Markdown for public posts")
    parser.add_argument("--reply-store", type=Path, help="private status inputs and retained reply references")
    parser.add_argument("--checkpoint-dir", type=Path, help="private directory for the compact replay checkpoint")
    parser.add_argument("--context-depth", type=int, default=DEFAULT_DEPTH,
                        help="maximum reply and quote hops per root (default 20)")
    parser.add_argument("--fetch-context", action="store_true", help="bounded public lookups of linked statuses")
    args = parser.parse_args()
    checkpoint = args.checkpoint_dir / "publish.replay.gz" if args.checkpoint_dir else None
    run(args.archive, args.watch_keys, args.output, compact=args.compact, checkpoint=checkpoint,
        reply_store=args.reply_store, context_depth=args.context_depth, fetch_context=args.fetch_context)
