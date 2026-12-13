"""Requeue recoverable exhausted backfill windows through the producer CLI."""
import argparse
import json
import sqlite3
import subprocess
import time
import tomllib
from collections import Counter
from contextlib import closing
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from tools.sync_corpus import START, TIMEZONE, checked_id, digest
from tools.watch_scope import watch_starts

BACKFILL_END = date(2026, 12, 6)
BATCH_SIZE = 8
RETRY_BASE = {
    "account_lookup_transport": 30 * 60,
    "timeline_transport": 30 * 60,
    "collection_state_or_storage_error": 30 * 60,
    "interrupted": 30 * 60,
    "provider_unavailable": 30 * 60,
    "invalid_timeline_page": 60 * 60,
    "provider_invalid_json": 60 * 60,
    "cursor_or_coverage_gap": 60 * 60,
    "cursor_stalled": 60 * 60,
    "rate_limited": 2 * 60 * 60,
    "timeline_capability_unavailable": 6 * 60 * 60,
}


def retry_at(reason, status, finished, next_attempt, retry_after, attempts, native_budget):
    if reason == "provider_http_failure":
        delay = 30 * 60 if status in (408, 425, 500, 502, 503, 504) else None
    else:
        delay = RETRY_BASE.get(reason)
    if delay is None:
        return None
    completed_cycles = max(0, (attempts - 1) // native_budget)
    backoff = min(24 * 60 * 60, delay * 2 ** min(completed_cycles, 6))
    return max(next_attempt, finished + max(backoff, retry_after or 0))


def candidates(archive, starts, now, *, include_day=False, include_priority=False):
    uri = archive.resolve().as_uri() + "?mode=ro"
    today = datetime.fromtimestamp(now, ZoneInfo(TIMEZONE)).date().isoformat()
    # shortcut: queries the RC5 retry evidence until a read-only producer endpoint exposes it.
    query = """
        SELECT w.id,w.attempts,w.next_attempt_at,a.finished_at,
               coalesce(json_extract(a.evidence,'$.reason'),
                        CASE WHEN a.state='interrupted' THEN 'interrupted' END),
               json_extract(a.evidence,'$.outcome.http_status'),
               json_extract(a.evidence,'$.outcome.retry_after_seconds'),a.generation,w.local_date,
               CASE WHEN w.local_date=?
                         AND json_extract(a.evidence,'$.provider')='fx-twitter-v2'
                         AND json_extract(a.evidence,'$.reason')='provider_http_failure'
                         AND json_extract(a.evidence,'$.outcome.http_status')=500
                         AND json_type(a.evidence,'$.outcome.request_cursor')='null'
                    THEN NOT EXISTS (SELECT 1 FROM daily_pages p WHERE p.window_id=w.id)
                    ELSE 0 END
        FROM daily_windows w JOIN daily_attempts a ON a.window_id=w.id AND a.attempt=w.attempts
        JOIN daily_watch_bindings b ON b.account_id=w.account_id
           AND b.watch_key=json_extract(w.manifest,'$.watch.key')
        JOIN json_each(?) approved ON approved.key=b.watch_key AND w.local_date>=approved.value
        WHERE w.timezone=? AND w.local_date BETWEEN ? AND ? AND b.enabled=1
          AND w.state='failed' AND w.reason IN ('attempt_budget_exhausted','postclose_head_exhausted')
          AND (w.utc_end>? OR a.started_at>=w.utc_end) AND a.finished_at IS NOT NULL
          AND NOT EXISTS (SELECT 1 FROM operational_holds)
    """
    with closing(sqlite3.connect(uri, uri=True, timeout=5)) as db:
        db.execute("PRAGMA query_only=ON")
        approved = json.dumps({key: start.isoformat() for key, start in starts.items()})
        rows = db.execute(query, [today, approved, TIMEZONE, min(starts.values()).isoformat(), today, now]).fetchall()
        result = []
        for identity, attempts, due, finished, reason, status, retry_after, generation, day, first_page in rows:
            if reason is None:
                # RC5 stores collector exceptions in the matching failure event.
                event = digest(f"timeline:{identity}:{attempts}:{generation}:finish:Internal:Failed".encode())
                if db.execute(
                    "SELECT 1 FROM failure_events WHERE event_id=? AND observed_at=? AND outcome='failed'",
                    (event, finished),
                ).fetchone():
                    reason = "collection_state_or_storage_error"
            row = (identity, attempts, due, finished, reason, status, retry_after)
            if include_day:
                row += (day == today,)
            if include_priority:
                row += (bool(first_page),)
            result.append(row)
        return result


def open_fx_cycles(archive, keys, now):
    uri = archive.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True, timeout=5)) as db:
        return [identity for (identity,) in db.execute("""
            SELECT w.id FROM daily_windows w
            JOIN daily_attempts a ON a.window_id=w.id AND a.attempt=w.attempts AND a.cursor=w.cursor
            JOIN daily_watch_bindings b ON b.account_id=w.account_id AND b.watch_key=json_extract(w.manifest,'$.watch.key')
            WHERE w.timezone=? AND w.utc_start<=? AND ?<w.utc_end AND w.next_attempt_at<=?
              AND b.enabled=1 AND b.watch_key IN (SELECT value FROM json_each(?))
              AND ((w.state='blocked' AND w.reason='cursor_or_coverage_gap')
                OR (w.state='failed' AND w.reason='attempt_budget_exhausted')
                OR (w.state='open_current_day' AND w.reason='operator_retry'))
              AND json_extract(a.evidence,'$.provider')='fx-twitter-v2'
              AND json_extract(a.evidence,'$.reason')='cursor_or_coverage_gap'
              AND json_extract(a.evidence,'$.outcome.http_status')=200
              AND json_type(a.evidence,'$.outcome.request_cursor')='text'
              AND 'cursor_cycle' IN (SELECT value FROM json_each(a.evidence,'$.scan.gaps'))
              AND NOT EXISTS (SELECT 1 FROM operational_holds)
            ORDER BY w.next_attempt_at,w.id
        """, [TIMEZONE, now, now, now, json.dumps(keys)])]


def requeue(bot, config, identity, *options):
    try:
        result = subprocess.run([str(bot), "--config", str(config), "daily-retry", identity, *options],
                                capture_output=True, timeout=30, check=False)
    except subprocess.TimeoutExpired:
        return "unconfirmed"
    if result.returncode == 0:
        return "accepted"
    if b"database is locked" in result.stderr.lower():
        return "sqlite_busy"
    return "rejected"


def retry_batch(cycles, current, history, *, first_pages=()):
    """Share the existing batch between current and closed days, lending unused slots."""
    slots = min(len(cycles) + len(current), max(BATCH_SIZE // 2, BATCH_SIZE - len(history)))
    # Empty cursor repairs and transient failures compete only for today's share.
    repairs = cycles[:max(slots // 2, slots - len(current))]
    ordered = sorted(current)
    fresh = ordered[:slots - len(repairs)]
    # Only rank already eligible windows. Keep the oldest ordinary retry in the batch.
    if 2 <= len(fresh) < len(ordered) and first_pages:
        first = next((row for row in ordered if row[1] in first_pages), None)
        if first is not None and first not in fresh:
            fresh[-1] = first
    return repairs, fresh, sorted(history)[:BATCH_SIZE - slots]


def run(args):
    with args.config.open("rb") as config_file:
        config = tomllib.load(config_file)
    daily = config.get("daily", {})
    if not daily.get("enabled") or daily.get("provider", {}).get("kind", "disabled") == "disabled":
        print("Retry queue idle because daily collection is disabled")
        return
    archive = Path(config["state_dir"]).expanduser() / "archive.sqlite"
    native_budget = daily.get("max_attempts", 3)
    starts = watch_starts(args.watch_keys, START)
    if not starts or type(native_budget) is not int or native_budget < 1:
        raise ValueError("missing approved scope or invalid native retry budget")
    extra_watch_keys = args.watch_keys.with_name("radar-extra-watch-keys.txt")
    if extra_watch_keys.is_file():
        for key, start in watch_starts(extra_watch_keys, BACKFILL_END + timedelta(days=1)).items():
            starts[key] = min(start, starts.get(key, start))
    now = int(time.time())
    repair_bot = args.bot.with_name("telegram-archive-bot-fx-repair")
    cycles = open_fx_cycles(archive, sorted(starts), now) if repair_bot.is_file() else []
    cycle_ids = set(cycles)
    current, history = [], []
    waiting = Counter()
    first_pages = set()
    rows = candidates(archive, starts, now, include_day=True, include_priority=True)
    for identity, attempts, due, finished, reason, status, retry_after, is_today, first_page in rows:
        if identity in cycle_ids:
            continue
        at = retry_at(reason, status, finished, due, retry_after, attempts, native_budget)
        if at is not None and at <= now:
            queue = current if is_today else history
            queue.append((at, checked_id(identity), reason))
            if is_today and first_page:
                first_pages.add(identity)
        else:
            waiting["cooldown" if at is not None else "other_gap"] += 1
    results = Counter()
    repairs, fresh, backfill = retry_batch(cycles, current, history, first_pages=first_pages)
    for identity in repairs:
        outcome = "preview" if args.dry_run else requeue(
            repair_bot, args.config, checked_id(identity), "--refresh-open-fx-empty-cursor")
        results[outcome, "open_fx_cursor_cycle"] += 1
    for _, identity, reason in fresh + backfill:
        outcome = "preview" if args.dry_run else requeue(args.bot, args.config, identity)
        results[outcome, reason] += 1
    print(f"Radar retry queue: ready={len(current) + len(history)} open_fx_cycles={len(cycles)} cooldown={waiting['cooldown']} "
          f"other_gap={waiting['other_gap']} selected_today={len(repairs) + len(fresh)} "
          f"selected_history={len(backfill)} results={dict(results)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bot", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--watch-keys", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        raise SystemExit(f"Radar retry queue failed ({type(error).__name__})") from None


if __name__ == "__main__":
    main()
