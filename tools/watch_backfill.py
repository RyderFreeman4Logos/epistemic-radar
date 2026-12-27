"""Admit a fixed three-week history for each newly approved X watch."""

import argparse
import fcntl
import json
import os
import sqlite3
import subprocess
import time
import tomllib
from contextlib import closing
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from tools.sync_corpus import TIMEZONE, write_json
from tools.watch_scope import LOOKBACK, approved_starts


def admit(bot, config, key, joined):
    days = {(joined - timedelta(days=i)).isoformat() for i in range(LOOKBACK.days + 1)}
    args = [
        str(bot),
        "--config",
        str(config),
        "daily-backfill",
        "--watch-key",
        key,
        "--from",
        min(days),
        "--through",
        max(days),
    ]
    ids = set()
    for preview in (True, False):
        result = subprocess.run(
            args + (["--dry-run"] if preview else []), check=True, capture_output=True, timeout=30
        )
        report = json.loads(result.stdout)
        windows = report["windows"]
        planned = {w["id"] for w in windows}
        if (
            report["dry_run"] is not preview
            or len(planned) != len(windows)
            or len(windows) != len(days)
            or {w["local_date"] for w in windows} != days
            or any(
                w["watch"]["key"] != key or not w["watch"]["enabled"] or w["timezone"] != TIMEZONE
                for w in windows
            )
        ):
            raise ValueError("Unexpected single-account backfill plan")
        if not preview and (ids != planned or report["created"] + report["existing"] != len(days)):
            raise ValueError("Backfill receipt differs from preview")
        ids = planned


def run(keys, config, bot, today, *, initialize=False, dry_run=False):
    ledger = keys.with_name("radar-watch-joins.json")
    starts = approved_starts(keys)
    if initialize:
        if ledger.exists() or not starts:
            raise ValueError("Initialize once with a nonempty existing roster")
        write_json(ledger, dict.fromkeys(starts))
        return
    # A missing ledger must never trigger a bulk import of the old roster.
    joined = json.loads(ledger.read_bytes())
    settings = tomllib.loads(config.read_text())
    daily = settings["daily"]
    if not daily["enabled"] or daily["provider"]["kind"] != "fx_twitter" or daily["timezone"] != TIMEZONE:
        return
    archive = Path(settings["state_dir"]).expanduser() / "archive.sqlite"
    pending = []
    with closing(sqlite3.connect(archive.resolve().as_uri() + "?mode=ro", uri=True, timeout=5)) as db:
        active = dict(db.execute("SELECT watch_key,account_id FROM daily_watch_bindings WHERE enabled=1"))
        for key, start in starts.items():
            if key not in active or start > today:
                continue
            anchor = joined.setdefault(key, today.isoformat())
            if anchor is None:
                continue
            end = date.fromisoformat(anchor)
            (count,) = db.execute(
                """
                SELECT count(DISTINCT local_date) FROM daily_windows
                WHERE account_id=? AND timezone=? AND local_date BETWEEN ? AND ?
                  AND json_extract(manifest,'$.watch.key')=?
            """,
                (active[key], TIMEZONE, (end - LOOKBACK).isoformat(), anchor, key),
            ).fetchone()
            if count < LOOKBACK.days + 1:
                pending.append((key, end))
        held = db.execute("SELECT 1 FROM operational_holds LIMIT 1").fetchone()
    print(f"Approved={len(starts)} missing_history={len(pending)} hold={bool(held)}")
    if dry_run:
        return
    write_json(ledger, joined)
    if held or not pending:
        return
    # Rotate on each five-minute tick so a failed registration cannot starve later keys.
    start = int(time.time() // 300) % len(pending)
    failures = []
    for key, end in (pending[start:] + pending[:start])[:3]:
        if key in approved_starts(keys):
            try:
                admit(bot, config, key, end)
            except (OSError, subprocess.SubprocessError, ValueError, KeyError) as exc:
                failures.append(type(exc).__name__)
    if failures:
        raise RuntimeError(f"History registration failed, will retry {failures}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch-keys", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--bot", required=True, type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--initialize", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    os.umask(0o077)
    with args.watch_keys.with_name("radar-watch-joins.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        run(
            args.watch_keys,
            args.config,
            args.bot,
            datetime.now(ZoneInfo(TIMEZONE)).date(),
            initialize=args.initialize,
            dry_run=args.dry_run,
        )
