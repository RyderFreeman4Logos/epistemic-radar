"""Read one public reply chain from the local compact Markdown archive."""

import argparse
import json
from pathlib import Path

from .post_markdown import media_urls, read_rows
from .sync_corpus import POST, digest


def load(directory):
    catalog = json.loads((directory / "catalog.json").read_bytes())
    rows = {}
    for entry in [*catalog["days"], catalog["undated_reposts"]]:
        name = entry["path"]
        if Path(name).name != name or not name.endswith(".md"):
            raise ValueError("unexpected Markdown path")
        data = (directory / name).read_bytes()
        if digest(data) != entry["sha256"]:
            raise ValueError("archive changed or failed checksum")
        pending = read_rows(data)
        if len(pending) != entry["rows"]:
            raise ValueError("incorrect row count")
        while pending:
            row = pending.pop()
            identity = row["post_id"]
            if identity in rows:
                raise ValueError(f"duplicate post body for {identity}")
            rows[identity] = row
            for key in ("quote_post", "reply_post"):
                if key in row:
                    pending.append(row.pop(key))
    return rows


def thread(rows, url):
    match = POST.fullmatch(url)
    if not match:
        raise ValueError("provide an X or Twitter status URL")
    seen = set()
    result = []
    while match:
        identity = match[1]
        if identity in seen:
            raise ValueError("reply cycle")
        seen.add(identity)
        row = rows.get(identity)
        if not row:
            return list(reversed(result)), identity
        result.append(row)
        if "reply_to" not in row:
            break
        match = POST.fullmatch(row["reply_to"])
        if not match:
            raise ValueError("invalid parent link")
    return list(reversed(result)), None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--posts", type=Path, default=Path("posts"))
    args = parser.parse_args()
    rows, missing = thread(load(args.posts), args.url)
    if missing:
        print(f"Missing ancestor or requested post: https://x.com/i/status/{missing}\n")
    for row in rows:
        print(
            f"@{row['author'].get('handle', '?')} · {row.get('posted_at')} · {row['post_url']}"
        )
        print(row.get("text") or "")
        article = row.get("article", {})
        if text := article.get("text"):
            print(text)
        resources = []
        for item in (row, article):
            resources.extend(item.get("links", ()))
            resources.extend(media_urls(item.get("media", ())))
        if row.get("quotes"):
            resources.append(row["quotes"])
        for resource in dict.fromkeys(resources):
            print(resource)
        print()
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
