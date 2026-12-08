"""Index dated posts already present in the producer's verified timeline pages."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sqlite3
import stat
from zoneinfo import ZoneInfo

if __package__:
    from .sync_corpus import ID, START, TIMEZONE, digest, write_json
else:
    from sync_corpus import ID, START, TIMEZONE, digest, write_json


ZONE = ZoneInfo(TIMEZONE)
POST_ID = re.compile(r"[0-9]{1,30}")
MAX_PAGE_BYTES = 8 * 1024 * 1024


def numeric_id(value):
    return isinstance(value, str) and POST_ID.fullmatch(value) is not None


def record(row, actor, page_hash, index):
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
    if day < START:
        return None
    item.update(kind="original", posted_at=posted.isoformat())
    reply = row.get("replying_to")
    quote = row.get("quote")
    if isinstance(reply, dict) and numeric_id(reply.get("status")):
        item.update(kind="reply", reply_to=f"https://x.com/i/status/{reply['status']}")
    if isinstance(quote, dict) and numeric_id(quote.get("id")):
        if item["kind"] == "original":
            item["kind"] = "quote"
        item["quotes"] = f"https://x.com/i/status/{quote['id']}"
    return day.isoformat(), item


def read_pages(archive, keys, end):
    sql = f"""
        SELECT DISTINCT coalesce(json_extract(r.identity,'$.user_id'),json_extract(b.identity,'$.user_id')),
            json_extract(p.evidence,'$.page.raw_digest'), json_extract(p.evidence,'$.page.raw_bytes')
        FROM daily_pages p JOIN daily_windows w ON w.id=p.window_id
        JOIN daily_watch_bindings b USING(account_id)
        LEFT JOIN daily_account_resolutions r ON b.watch_key=r.watch_key
        WHERE w.timezone=? AND w.local_date BETWEEN ? AND ?
          AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
          AND json_extract(p.evidence,'$.page.http_status')=200
          AND b.watch_key IN ({','.join('?' * len(keys))})
        ORDER BY 1,2
    """
    with sqlite3.connect(archive.as_uri() + "?mode=ro", uri=True, timeout=5) as db:
        db.execute("PRAGMA query_only=ON")
        return db.execute(sql, [TIMEZONE, START.isoformat(), end.isoformat(), *keys]).fetchall()


def load_page(blobs, page_hash, size):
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
    page = json.loads(raw)
    if not isinstance(page, dict) or page.get("code") != 200 or not isinstance(page.get("results"), list):
        raise ValueError("invalid Fx timeline page")
    return page["results"]


def write_rows(path, rows):
    data = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in rows)
    temporary = path.with_suffix(".next")
    temporary.write_text(data, encoding="utf-8")
    temporary.replace(path)
    return {"path": path.name, "rows": len(rows), "sha256": digest(data.encode())}


def run(archive, watch_keys, output):
    keys = set(watch_keys.read_text().splitlines())
    if not keys or "" in keys:
        raise ValueError("missing approved watch keys")
    archive = archive.resolve()
    today = datetime.now(ZONE).date()
    pages = read_pages(archive, sorted(keys), today)
    # shortcut: rescan the retained pages until a full refresh no longer fits the publisher timeout.
    days = {(START + timedelta(days=i)).isoformat(): {} for i in range((today - START).days + 1)}
    reposts = {}
    accounts = set()
    excluded = 0
    for actor, page_hash, size in pages:
        if not numeric_id(actor):
            excluded += 1
            continue
        try:
            rows = load_page(archive.parent / "blobs", page_hash, size)
        except (OSError, ValueError):
            excluded += 1
            continue
        accounts.add(actor)
        for index, row in enumerate(rows):
            parsed = record(row, actor, page_hash, index)
            if parsed is None:
                continue
            day, item = parsed
            if day is not None and day not in days:
                continue
            by_id = reposts if day is None else days[day]
            by_id.setdefault((actor, item["post_url"]), item)

    if not accounts:
        raise ValueError("no approved, verified timeline pages")
    output.mkdir(parents=True, exist_ok=True)
    catalog = {
        "schema": "radar-timeline-observations-v1",
        "timezone": TIMEZONE,
        "target_accounts": len(keys),
        "accounts_with_verified_pages": len(accounts),
        "verified_account_pages": len(pages) - excluded,
        "excluded_account_pages": excluded,
        "coverage": "partial",
        "days": [
            {"date": day, **write_rows(output / f"{day}.jsonl", sorted(
                items.values(), key=lambda item: (item["posted_at"], item["post_url"])))}
            for day, items in days.items()
        ],
        "undated_reposts": write_rows(output / "undated-reposts.jsonl",
                                     [reposts[key] for key in sorted(reposts)]),
    }
    write_json(output / "catalog.json", catalog)
    print(f"{sum(day['rows'] for day in catalog['days'])} dated posts, "
          f"{len(reposts)} undated repost observations, {len(accounts)}/{len(keys)} accounts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--watch-keys", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    run(args.archive, args.watch_keys, args.output)
