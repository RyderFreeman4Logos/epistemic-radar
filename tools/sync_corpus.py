#!/usr/bin/env python3
"""Publish a scoped, links-only view of the producer's immutable DA09 exports."""

import argparse
from collections import Counter
from contextlib import closing
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import selectors
import sqlite3
import subprocess
from tempfile import NamedTemporaryFile
import time
import tomllib
from urllib.parse import parse_qs, urlsplit
from zoneinfo import ZoneInfo

CONTRACT = "daily-reader-v1"
TIMEZONE = "America/Los_Angeles"
START = date(2026, 11, 27)
PAGE_SIZE = 16
MAX_EXPORT = 200_000_000
ID = re.compile(r"[0-9a-f]{64}")
REASON = re.compile(r"[a-z][a-z0-9_]{0,79}")
POST = re.compile(r"https?://(?:www\.)?(?:x|twitter)\.com/[\w]{1,20}/status/([0-9]{1,30})(?:[/?#].*)?", re.ASCII | re.I)
URL = re.compile(r'https?://[^\s<>"\]\)]+', re.I)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_cli(prefix, *args, raw=False):
    command = [*prefix, *args]
    deadline = time.monotonic() + 180
    data = bytearray()
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as child:
        try:
            with selectors.DefaultSelector() as ready:
                ready.register(child.stdout, selectors.EVENT_READ)
                while True:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0 or not ready.select(remaining):
                        raise subprocess.TimeoutExpired(command, 180)
                    block = os.read(child.stdout.fileno(), min(65536, MAX_EXPORT + 1 - len(data)))
                    if not block:
                        break
                    data.extend(block)
                    if len(data) > MAX_EXPORT:
                        raise ValueError("producer export exceeds byte budget")
            code = child.wait(timeout=max(0, deadline - time.monotonic()))
            if code:
                raise subprocess.CalledProcessError(code, command)
        except BaseException:
            child.kill()
            raise
    return data if raw else json.loads(data)


def read_producer(prefix, *args, raw=False):
    # RC5 opens the live store under the same publication lock as the collector.
    for delay in (1, 3):
        try:
            return read_cli(prefix, *args, raw=raw)
        except subprocess.CalledProcessError:
            time.sleep(delay)
    return read_cli(prefix, *args, raw=raw)


def reader_export(bot, config, identity, *, raw=False):
    original = config.read_text(encoding="utf-8")
    parsed = tomllib.loads(original)
    if "export_bytes" in parsed.get("reader", {}):
        return read_producer([str(bot), "--config", str(config)], "reader-export", identity, raw=raw)
    setting = f"export_bytes = {MAX_EXPORT}\n"
    if "reader" in parsed:
        # shortcut: preserve the producer bound for inline or dotted reader tables.
        updated, edits = re.subn(r"(?m)^([ \t]*\[reader\][ \t]*(?:#[^\n]*)?)\n",
                                lambda match: match[0] + setting, original, count=1)
        if not edits:
            return read_producer([str(bot), "--config", str(config)], "reader-export", identity, raw=raw)
    else:
        updated = original + "\n[reader]\n" + setting
    parsed.setdefault("reader", {})["export_bytes"] = MAX_EXPORT
    if tomllib.loads(updated) != parsed:
        raise ValueError("export override changed producer configuration")
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=config.parent,
                            prefix=".radar-export-", suffix=".toml") as copy:
        copy.write(updated)
        copy.flush()
        return read_producer([str(bot), "--config", copy.name], "reader-export", identity, raw=raw)


def checked_id(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError("invalid DA09 identifier")
    return value


def post_links(urls):
    return sorted({f"https://x.com/i/status/{match[1]}" for url in urls
                   if (match := POST.fullmatch(url))})


def program_links(body):
    candidates = {}
    for raw in URL.findall(body):
        try:
            url = urlsplit(raw.rstrip(".,，。"))
            host = (url.hostname or "").removeprefix("www.")
            if url.username is not None or url.port is not None:
                continue
        except ValueError:
            continue
        parts = url.path.strip("/").split("/")
        query = parse_qs(url.query)
        key = ""
        canonical = ""
        kind = ""
        if host == "youtu.be" or host in {"youtube.com", "m.youtube.com"}:
            video = ""
            kind = "video"
            if host == "youtu.be" and len(parts) == 1:
                video = parts[0]
            elif parts == ["watch"]:
                video = query.get("v", [""])[0]
            elif len(parts) == 2 and parts[0] in {"live", "shorts"}:
                kind = "clip" if parts[0] == "shorts" else "livestream"
                video = parts[1]
            if re.fullmatch(r"[A-Za-z0-9_-]{11}", video):
                key, canonical = f"youtube:{video}", f"https://www.youtube.com/watch?v={video}"
        elif host in {"x.com", "twitter.com"} and len(parts) == 3 and parts[:2] == ["i", "spaces"]:
            if re.fullmatch(r"[A-Za-z0-9]{8,30}", parts[2]):
                key, canonical, kind = f"x-space:{parts[2]}", f"https://x.com/i/spaces/{parts[2]}", "space"
        elif host == "open.spotify.com" and len(parts) == 2 and parts[0] == "episode":
            if re.fullmatch(r"[A-Za-z0-9]{8,30}", parts[1]):
                key, canonical, kind = f"spotify:{parts[1]}", f"https://open.spotify.com/episode/{parts[1]}", "episode"
        elif host == "podcasts.apple.com" and re.fullmatch(r"/[a-z]{2}/podcast/(?:[^/]+/)?id[0-9]+", url.path):
            episode = query.get("i", [""])[0]
            if re.fullmatch(r"[0-9]{1,20}", episode):
                show_id = parts[-1]
                key, canonical, kind = f"apple:{episode}", f"https://podcasts.apple.com/{parts[0]}/podcast/{show_id}?i={episode}", "episode"
        if key and (key not in candidates or kind in {"clip", "livestream"}):
            candidates[key] = {"key": key, "url": canonical, "kind": kind,
                               "availability": "unverified"}
    return [candidates[key] for key in sorted(candidates)]


def reason(value):
    return value if isinstance(value, str) and REASON.fullmatch(value) else None


def time_evidence(value):
    result = {"certainty": value["certainty"]}
    for field in ("timestamp", "earliest", "latest"):
        if field in value:
            result[field] = value[field]["seconds"]
    return result


def selected_snapshot(export, manifest_id, day, window_ids):
    window_ids = set(window_ids)
    manifest = export["manifest"]
    if (export["manifest_id"], export["contract"], manifest["local_date"],
            manifest["timezone"], manifest["window_id"]) != (
            manifest_id, CONTRACT, day, TIMEZONE, None):
        raise ValueError("unexpected producer export scope")
    root = None
    accounts = {}
    entries = {}
    for record in export["documents"]:
        original = record["content"].encode()
        sha = digest(original)
        record_id = checked_id(record["id"])
        # Older RC5 records are body-addressed; newer builds bind the complete record.
        unsigned = json.dumps({**record, "id": ""}, ensure_ascii=False,
                              separators=(",", ":")).encode()
        if record_id not in (sha, digest(unsigned)):
            raise ValueError("DA09 document digest mismatch")
        document_id = digest(json.dumps([1, "daily_manifest", record_id],
                                        separators=(",", ":")).encode())
        document = json.loads(original)
        if document["contract"] != CONTRACT:
            raise ValueError("unknown DA09 document contract")
        if document_id == manifest_id and document == manifest:
            root = (record_id, sha)
        if document.get("window_id") in window_ids:
            accounts[document["window_id"]] = document
        for entry in document.get("entries", []):
            if not window_ids.intersection(entry["window_ids"]):
                continue
            identity = checked_id(entry["activity_id"]), checked_id(entry["observation_id"])
            if identity in entries and entries[identity] != entry:
                # The same observation can occur in multiple account pages.
                if {**entries[identity], "window_ids": []} != {**entry, "window_ids": []}:
                    raise ValueError("conflicting DA09 observation")
                entry = {**entry, "window_ids": sorted(set(entries[identity]["window_ids"] + entry["window_ids"]))}
            entries[identity] = entry
    if root is None:
        raise ValueError("missing DA09 root document")

    represented = [w for w in manifest["windows"] if w["window_id"] in window_ids]
    if {w["window_id"] for w in represented} != accounts.keys():
        raise ValueError("account manifest closure mismatch")
    index = []
    for (activity, observation), entry in sorted(entries.items()):
        observed = entry["observation"]
        sources = []
        for source in entry["sources"]:
            revision = source["revision_id"]
            programs = []
            if revision is not None:
                checked_id(revision)
                body = export["sources"][revision]["body"]
                if digest(body.encode()) != source["text_sha256"]:
                    raise ValueError("DA09 body digest mismatch")
                programs = program_links(body)
            sources.append({
                "source_id": checked_id(source["source_id"]),
                "revision_id": revision,
                "text_sha256": source["text_sha256"],
                "role": source["role"],
                "capture_status": source["capture_status"],
                "missing_reason": reason(source["missing_reason"]),
                "urls": post_links(source["original_urls"]),
                "body_in_repository": False,
                "body_availability": "local_revision" if revision else "producer_missing",
                **({"program_candidates": programs} if programs else {}),
            })
        index.append({
            "activity_id": activity,
            "observation_id": observation,
            "kind": observed["activity"]["kind"],
            "activity_time": time_evidence(observed["activity_time"]),
            "source_time": time_evidence(observed["source_time"]),
            "retrieved_at": observed["retrieved_at"],
            "window_ids": sorted(window_ids.intersection(entry["window_ids"])),
            "disposition": entry["disposition"],
            "sources": sources,
            "context_omission_count": len(entry["context_omissions"]),
        })

    states = Counter(w["state"] for w in represented)
    coverage = {
        "windows_in_manifest": len(represented),
        "window_states": dict(states),
        "activity_count": len({entry["activity_id"] for entry in index}),
        "indexed_observations": len(index),
        "observation_dispositions": dict(Counter(e["disposition"] for e in index)),
        "sources_with_local_revision": len({s["revision_id"] for e in index
                                            for s in e["sources"] if s["revision_id"]}),
        "context_omissions": sum(e["context_omission_count"] for e in index),
        "pending_activity_count": sum(a["pending_activity_count"] for a in accounts.values()),
        "notion_verified_activities": sum(a["published_activity_count"] for a in accounts.values()),
    }
    summary = {
        "manifest_id": manifest_id,
        "producer_record_id": root[0],
        "producer_root_sha256": root[1],
        "producer_contract": CONTRACT,
        "local_date": day,
        "timezone": TIMEZONE,
        "utc_start": manifest["utc_start"],
        "utc_end": manifest["utc_end"],
        "sop": {k: manifest["sop"][k] for k in ("id", "version")},
        "coverage": coverage,
        "account_windows": [
            {"window_id": w["window_id"], "state": w["state"], "reason": reason(w["reason"]),
             "body_complete": accounts[w["window_id"]]["body_complete"],
             "admission_complete": accounts[w["window_id"]]["admission_complete"],
             "collection_complete": accounts[w["window_id"]]["collection_complete"],
             "notion_publication_verified": accounts[w["window_id"]]["publication_verified"]}
            for w in represented
        ],
    }
    return summary, index


def write_json(path, value, *, immutable=False):
    data = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
    if path.exists():
        if path.read_bytes() == data:
            return
        if immutable:
            raise ValueError(f"immutable corpus snapshot changed: {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".next")
    temp.write_bytes(data)
    temp.replace(path)


def catalog_inputs(archive, days, keys, now):
    windows = {day: {} for day in days}
    heads = {}
    # shortcut: reads the RC5 index schema until the producer has read-only metadata endpoints.
    query = f"""
        SELECT id,local_date,state,utc_start,utc_end FROM daily_windows
        WHERE timezone=? AND local_date BETWEEN ? AND ?
          AND json_extract(manifest,'$.watch.key') IN ({','.join('?' * len(keys))})
    """
    uri = archive.resolve().as_uri() + "?mode=ro"
    bounds = [TIMEZONE, days[0], days[-1]]
    with closing(sqlite3.connect(uri, uri=True, timeout=5)) as db:
        db.execute("PRAGMA query_only=ON")
        db.execute("BEGIN")
        for identity, day, state, start, end in db.execute(query, [*bounds, *keys]):
            state = "planned" if state == "open_current_day" and not start <= now < end else state
            windows[day][checked_id(identity)] = state
        for day, identity in db.execute("""
            SELECT local_date,manifest_id FROM reader_heads
            WHERE window_id IS NULL AND timezone=? AND local_date BETWEEN ? AND ?
        """, bounds):
            if day in heads:
                raise ValueError("multiple combined DA09 heads for one day")
            heads[day] = checked_id(identity)
    return windows, heads


def run(args):
    with args.bot.open("rb") as installed:
        binary_sha256 = hashlib.file_digest(installed, "sha256").hexdigest()
    version = subprocess.run([str(args.bot), "--version"], capture_output=True,
                             timeout=10, check=True, text=True).stdout.strip()
    keys = set(args.watch_keys.read_text().splitlines())
    if not keys or "" in keys:
        raise ValueError("missing approved watch keys")
    now = datetime.now(ZoneInfo(TIMEZONE))
    today = now.date()
    days = [(START + timedelta(days=i)).isoformat() for i in range((today - START).days + 1)]
    with args.config.open("rb") as config:
        archive = Path(tomllib.load(config)["state_dir"]).expanduser() / "archive.sqlite"
    windows, heads = catalog_inputs(archive, days, sorted(keys), int(now.timestamp()))

    catalog_path = args.output / "catalog.json"
    old_catalog = json.loads(catalog_path.read_text()) if catalog_path.exists() else {}
    previous = {row["date"]: row for row in old_catalog.get("days", [])}
    catalog = []
    failures = 0
    for day in reversed(days):
        row = {
            "date": day,
            "open_day": day == today.isoformat(),
            "target_windows": len(keys),
            "admitted_windows": len(windows[day]),
            "planner_states": dict(Counter(windows[day].values())),
        }
        if day in heads:
            identity = heads[day]
            approval = digest(json.dumps(sorted(windows[day])).encode())[:16]
            rel = Path("corpus", day, f"{identity}.{approval}", "manifest.json")
            try:
                if not (args.output / rel).exists():
                    export = reader_export(args.bot, args.config, identity, raw=True)
                    summary, entries = selected_snapshot(
                        json.loads(export), identity, day, windows[day].keys())
                    summary["producer_export_sha256"] = digest(export)
                    pages = []
                    for i in range(0, len(entries), PAGE_SIZE):
                        page = rel.with_name(f"activities-{1 + i // PAGE_SIZE:04}.json")
                        write_json(args.output / page, entries[i:i + PAGE_SIZE], immutable=True)
                        pages.append(page.as_posix())
                    summary["activity_pages"] = pages
                    write_json(args.output / rel, summary, immutable=True)
                saved = json.loads((args.output / rel).read_text())
                row.update(manifest_path=rel.as_posix(), manifest_id=identity,
                           producer_record_id=saved["producer_record_id"],
                           producer_root_sha256=saved["producer_root_sha256"], coverage=saved["coverage"])
            except (ValueError, KeyError, subprocess.SubprocessError) as error:
                failures += 1
                old = previous.get(day, {})
                for field in ("manifest_path", "manifest_id", "producer_record_id",
                              "producer_root_sha256", "coverage"):
                    if field in old:
                        row[field] = old[field]
                row.update(pending_head=identity, gap=f"export_{type(error).__name__}")
        else:
            row["gap"] = "combined_manifest_pending"
        catalog.append(row)
    current = {"schema": "radar-links-v1", "timezone": TIMEZONE, "start": START.isoformat(),
               "producer_runtime": {"binary_sha256": binary_sha256, "version": version},
               "days": catalog}
    old_timestamp = old_catalog.pop("last_catalog_change_at", None)
    current["last_catalog_change_at"] = (
        old_timestamp if current == old_catalog and old_timestamp else
        datetime.now(timezone.utc).isoformat(timespec="seconds")
    )
    write_json(catalog_path, current)
    print(f"{len(catalog)} dates, {sum('manifest_id' in row for row in catalog)} readable, "
          f"{failures} export errors")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bot", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--watch-keys", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, sqlite3.Error, subprocess.SubprocessError) as error:
        raise SystemExit(f"DA09 synchronization failed ({type(error).__name__})") from None


if __name__ == "__main__":
    main()
