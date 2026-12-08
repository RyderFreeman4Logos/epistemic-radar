#!/usr/bin/env python3
"""Read one pinned Epistemic Radar day without loading it into the agent context."""

import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tomllib
from zoneinfo import ZoneInfo

if __package__:
    from .post_markdown import SCHEMA, read_rows
    from .replay_timeline import load_page, record
    from .sync_corpus import TIMEZONE, checked_id, digest, program_links, read_cli, reader_export
else:
    from post_markdown import SCHEMA, read_rows
    from replay_timeline import load_page, record
    from sync_corpus import TIMEZONE, checked_id, digest, program_links, read_cli, reader_export

HOME = Path.home()
STATE = Path(os.environ.get("XDG_STATE_HOME", HOME / ".local/state")) / "epistemic-radar"
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME", HOME / ".config")) / "telegram-archive-bot/config.toml"
GIT_ID = re.compile(r"[0-9a-f]{40}")


def day_of(value, today):
    if value == "today":
        return today.isoformat()
    if value == "yesterday":
        return (today - timedelta(days=1)).isoformat()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("use today, yesterday or YYYY-MM-DD")
    return date.fromisoformat(value).isoformat()


def git_head(work):
    result = subprocess.run(["git", "-C", str(work), "rev-parse", "--verify", "HEAD"],
                            check=True, capture_output=True, text=True, timeout=15)
    return result.stdout.strip()


def read_file(work, ref, path, *, raw=False):
    path = PurePosixPath(path)
    if not GIT_ID.fullmatch(ref) or path.is_absolute() or ".." in path.parts:
        raise ValueError("invalid Git snapshot reference")
    return read_cli(["git", "-C", str(work), "show"], f"{ref}:{path}", raw=raw)


def day_slice(work, ref, day, sample):
    catalog = read_file(work, ref, "catalog.json") if not sample else None
    row = {"date": day, "separate_trial": True} if sample else next(
        (row for row in catalog["days"] if row["date"] == day),
        {"date": day, "gap": "date_not_in_catalog"},
    )
    path = f"samples/{day}/manifest.json" if sample else row.get("manifest_path")
    if not path:
        return row, None
    manifest = read_file(work, ref, path)
    if manifest["local_date"] != day or manifest["timezone"] != TIMEZONE:
        raise ValueError("manifest does not match the requested date and timezone")
    return row, manifest


def page_of(rows, offset, limit):
    end = min(offset + limit, len(rows))
    return {"total": len(rows), "next_offset": end if end < len(rows) else None,
            "items": rows[offset:end]}


def rows_for(work, ref, manifest):
    return [row for path in manifest["activity_pages"] for row in read_file(work, ref, path)]


def pinned_export(args, manifest):
    binary = HOME / ".local/bin/telegram-archive-bot"
    mid = checked_id(manifest["manifest_id"])
    export = reader_export(binary, args.config, mid)
    if export.get("manifest_id") != mid or not any(
            row["id"] == manifest["producer_record_id"]
            and digest(row["content"].encode()) == manifest["producer_root_sha256"]
            for row in export["documents"]):
        raise ValueError("local export does not match the published manifest")
    return export["sources"]


def revision_text(source, available):
    revision = source["revision_id"]
    if not revision:
        return None
    if revision not in available:
        raise ValueError("selected revision is missing from the local DA09 export")
    body = available[revision]["body"]
    if digest(body.encode()) != source["text_sha256"]:
        raise ValueError("local source text does not match the pinned revision")
    return body


def episode_rows(rows):
    candidates = {}
    for row in rows:
        for source in row["sources"]:
            for program in source.get("program_candidates", []):
                item = candidates.setdefault(program["key"], {**program, "evidence": []})
                if program["kind"] in {"clip", "livestream"}:
                    item["kind"] = program["kind"]
                evidence = {"activity_id": row["activity_id"], "source_id": source["source_id"],
                            "revision_id": source["revision_id"], "source_urls": source["urls"]}
                if evidence not in item["evidence"]:
                    item["evidence"].append(evidence)
    return [candidates[key] for key in sorted(candidates)]


def search_rows(rows, query, texts):
    terms = query.casefold().split()
    if not terms:
        return rows
    matches = []
    for row in rows:
        indexed = [row["kind"], row["disposition"], row["activity_id"]]
        hit_sources = []
        for source in row["sources"]:
            indexed.extend(source["urls"])
            indexed.extend(p["url"] for p in source.get("program_candidates", []))
            body = revision_text(source, texts) if texts is not None else None
            if body and any(term in body.casefold() for term in terms):
                hit_sources.append({"source_id": source["source_id"], "revision_id": source["revision_id"]})
                indexed.append(body)
        haystack = "\n".join(indexed).casefold()
        if all(term in haystack for term in terms):
            matches.append({"activity_id": row["activity_id"], "observation_id": row["observation_id"],
                            "kind": row["kind"], "disposition": row["disposition"],
                            "activity_time": row["activity_time"], "source_time": row["source_time"],
                            "matching_revisions": hit_sources,
                            "urls": sorted({url for source in row["sources"] for url in source["urls"]})})
    return matches


def changes(old, new):
    prior = defaultdict(list)
    latest = defaultdict(list)
    for row in old:
        prior[row["activity_id"]].append(row)
    for row in new:
        latest[row["activity_id"]].append(row)
    result = []
    for key, variants in latest.items():
        if prior.get(key) == variants:
            continue
        row = max(variants, key=lambda entry: (entry["retrieved_at"], entry["observation_id"]))
        result.append({
            "change": "discovered" if key not in prior else "evidence_changed",
            "activity_id": key,
            "observation_ids": [entry["observation_id"] for entry in variants],
            "kind": row["kind"],
            "activity_time": row["activity_time"],
            "source_time": row["source_time"],
        })
    result.extend({"change": "absent_from_new_snapshot", "activity_id": key}
                  for key in sorted(prior.keys() - latest.keys()))
    return result


def timeline_text(blobs, row, day, chars, pages):
    page_hash = checked_id(row["raw_page_sha256"])
    if page_hash not in pages:
        try:
            size = (blobs / page_hash).lstat().st_size
            pages[page_hash] = load_page(blobs, page_hash, size)
        except FileNotFoundError:
            pages[page_hash] = None
    page = pages[page_hash]
    if page is None:
        return {**row, "text_status": "local_page_missing"}
    index = row["raw_row"]
    if type(index) is not int or not 0 <= index < len(page):
        raise ValueError("timeline row reference is outside its page")
    item = page[index]
    if record(item, row["x_account_id"], page_hash, index) != (day, row):
        raise ValueError("timeline row does not match its retained page")
    plain = item.get("raw_text")
    body = plain.get("text") if isinstance(plain, dict) else None
    field = "raw_text.text"
    if not isinstance(body, str) or not body.strip():
        body, field = item.get("text"), "text"
    if not isinstance(body, str) or not body.strip():
        return {**row, "text_status": "source_text_unavailable"}
    return {**row, "text_status": "provider_snapshot", "text_field": field,
            "text": body[:chars], "text_chars": len(body), "text_sha256": digest(body.encode()),
            "text_truncated": len(body) > chars, "has_article": bool(item.get("article"))}


def timeline_slice(args, ref, day, compact=None):
    folder = "posts" if compact is not None else "range-observations"
    catalog = compact if compact is not None else read_file(args.checkout, ref, f"{folder}/catalog.json")
    schemas = (SCHEMA, "radar-posts-v1") if compact is not None else ("radar-timeline-observations-v1",)
    if catalog["schema"] not in schemas or catalog["timezone"] != TIMEZONE:
        raise ValueError("invalid timeline catalog")
    entry = next((entry for entry in catalog["days"] if entry["date"] == day), None)
    result = {"commit": ref, "date": day, "timezone": TIMEZONE, "coverage": catalog["coverage"],
              "accounts_with_verified_pages": catalog["accounts_with_verified_pages"],
              "target_accounts": catalog["target_accounts"]}
    if entry is None:
        return {**result, "gap": "date_not_in_timeline_index"}
    markdown = catalog["schema"] == SCHEMA
    path = f"{day}.{'md' if markdown else 'jsonl'}"
    if entry["path"] != path:
        raise ValueError("timeline catalog path does not match the date")
    raw = read_file(args.checkout, ref, f"{folder}/{path}", raw=True)
    if digest(raw) != entry["sha256"]:
        raise ValueError("timeline index hash mismatch")
    rows = read_rows(raw) if markdown else [json.loads(line) for line in raw.splitlines()]
    if len(rows) != entry["rows"]:
        raise ValueError("timeline index row count mismatch")
    if args.command == "overview":
        return {**result, "day": entry}
    if args.command == "inspect":
        if args.revision is not None:
            raise ValueError("source revisions require the original DA09 commit")
        rows = [row for row in rows if args.activity_id in (row["post_id"], row["post_url"])]
        if not rows:
            raise ValueError("post ID or URL is outside the selected day")
    if args.command == "episodes":
        candidates = {}
        for row in rows:
            for program in program_links("\n".join(row.get("links", []))):
                item = candidates.setdefault(program["key"], {**program, "post_urls": []})
                item["post_urls"].append(row["post_url"])
        rows = [candidates[key] for key in sorted(candidates)]
    if args.command == "search":
        terms = args.query.casefold().split()
        searchable = [(row, json.dumps(row, ensure_ascii=False).casefold()) for row in rows]
        rows = [row for row, text in searchable if all(term in text for term in terms)]
    result.update(page_of(rows, args.offset, args.limit))
    if compact is not None:
        if args.command == "timeline" and args.text:
            for row in result["items"]:
                if isinstance(text := row.get("text"), str) and len(text) > args.chars:
                    row.update(text=text[:args.chars], text_chars=len(text), text_truncated=True)
        return result
    if args.text:
        with args.config.open("rb") as config:
            blobs = Path(tomllib.load(config)["state_dir"]).expanduser() / "blobs"
        pages = {}
        result["items"] = [timeline_text(blobs, row, day, args.chars, pages) for row in result["items"]]
    return result


def run(args):
    day = day_of(args.date, datetime.now(ZoneInfo(TIMEZONE)).date())
    ref = args.ref or git_head(args.checkout)
    if not args.sample:
        try:
            compact = read_file(args.checkout, ref, "posts/catalog.json")
        except subprocess.CalledProcessError:
            compact = None
        if compact is not None:
            if args.command != "changes":
                return timeline_slice(args, ref, day, compact)
            raise ValueError("use git diff for compact posts or pass the earlier DA09 commit")
    if args.command == "timeline":
        if args.sample:
            raise ValueError("the live trial does not contain the timeline index")
        return timeline_slice(args, ref, day)
    row, manifest = day_slice(args.checkout, ref, day, args.sample)
    result = {"commit": ref, "date": day, "timezone": TIMEZONE, "catalog": row}
    if manifest is None:
        return result
    result.update({key: manifest[key] for key in (
        "manifest_id", "producer_record_id", "producer_root_sha256", "coverage")})
    if "producer_export_sha256" in manifest:
        result["producer_export_sha256"] = manifest["producer_export_sha256"]
    if args.command == "overview":
        result["activity_pages"] = len(manifest["activity_pages"])
        return result
    rows = rows_for(args.checkout, ref, manifest)
    if args.command == "inspect":
        key = checked_id(args.activity_id)
        selected = [row for row in rows if row["activity_id"] == key]
        if not selected:
            raise ValueError("activity is outside the selected day")
        if args.revision:
            revision = checked_id(args.revision)
            source = next((src for row in selected for src in row["sources"]
                           if src["revision_id"] == revision), None)
            if source is None:
                raise ValueError("revision is outside the selected activity")
            body = revision_text(source, pinned_export(args, manifest))
            end = min(args.offset + args.chars, len(body))
            result["body"] = body[args.offset:end]
            result["body_chars"] = len(body)
            result["next_offset"] = end if end < len(body) else None
            result["source"] = source
        else:
            result["activity"] = page_of(selected, args.offset, args.limit)
        return result
    if args.command == "search":
        texts = pinned_export(args, manifest) if args.text else None
        items = search_rows(rows, args.query, texts)
    elif args.command == "episodes":
        items = episode_rows(rows)
    else:
        _, previous = day_slice(args.checkout, args.since, day, args.sample)
        if previous is None:
            raise ValueError("the earlier commit has no selected manifest")
        result["previous_manifest_id"] = previous["manifest_id"]
        result["previous_commit"] = args.since
        items = changes(rows_for(args.checkout, args.since, previous), rows)
    result.update(page_of(items, args.offset, args.limit))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path, default=STATE / "publish")
    parser.add_argument("--ref", help="exact Git commit from an earlier response")
    parser.add_argument("--date", default="today", help="today, yesterday or YYYY-MM-DD")
    parser.add_argument("--sample", action="store_true", help="read the separate live trial snapshot")
    parser.add_argument("--config", type=Path, default=CONFIG, help="local producer for exact text")
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int, default=12)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("overview")
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--text", action="store_true", help="search selected local revision bodies")
    inspect = commands.add_parser("inspect")
    inspect.add_argument("activity_id", help="post ID or URL, or a pinned DA09 activity ID")
    inspect.add_argument("--revision", help="read the exact pinned local source body")
    inspect.add_argument("--chars", type=int, default=4000)
    commands.add_parser("episodes")
    timeline = commands.add_parser("timeline", help="read the early timeline index")
    timeline.add_argument("--text", action="store_true", help="read text from the retained local response")
    timeline.add_argument("--chars", type=int, default=2400)
    compare = commands.add_parser("changes")
    compare.add_argument("--since", required=True, help="prior exact Git commit for the same day")
    args = parser.parse_args()
    if args.offset < 0 or not 1 <= args.limit <= 50 or not 1 <= getattr(args, "chars", 4000) <= 12000:
        parser.error("offset must be nonnegative, limit 1–50 and chars 1–12000")
    try:
        print(json.dumps(run(args), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        print(f"Radar read failed ({type(error).__name__}). Check the pinned commit and local producer.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
