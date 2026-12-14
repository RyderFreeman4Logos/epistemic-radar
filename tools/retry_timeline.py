"""Requeue recoverable exhausted backfill windows through the producer CLI."""
import argparse
import json
import sqlite3
import subprocess
import sys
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
HEAD_FRESH_SECONDS = 2 * 60 * 60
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


def ranking_rows(archive, query, due, label):
    """Optional ranking cannot admit work. Discard partial results on lock contention or timeout."""
    uri = archive.resolve().as_uri() + "?mode=ro"
    try:
        with closing(sqlite3.connect(uri, uri=True, timeout=1)) as db:
            db.execute("PRAGMA query_only=ON")
            deadline = time.monotonic() + 2
            db.set_progress_handler(lambda: time.monotonic() >= deadline, 1000)
            return db.execute(query, [json.dumps(due)]).fetchall()
    except sqlite3.OperationalError as error:
        if (getattr(error, "sqlite_errorcode", 0) & 0xff) not in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_INTERRUPT):
            raise
        print(f"{label} ranking unavailable, using ordinary retry order", file=sys.stderr)
        return []


def stale_heads(archive, identities, now):
    """Rank only due open windows. Replaying an overlap cannot checkpoint a new head."""
    if not identities:
        return {}
    query = """
        SELECT w.id, CASE WHEN w.cursor IS NULL THEN 1 WHEN json_valid(w.cursor) THEN
                   json_extract(w.cursor,'$.provider')='fx-twitter-v2'
               AND json_extract(w.cursor,'$.version')=1
               AND json_type(w.cursor,'$.last_raw')='null'
               AND json_type(w.cursor,'$.scan.next_cursor')='null'
               AND json_extract(w.cursor,'$.scan.pages')=0
               AND json_extract(w.cursor,'$.scan.ended')=0 END,
            (SELECT max(a.started_at)
             FROM daily_attempts a CROSS JOIN daily_pages p
             WHERE a.window_id=w.id AND p.window_id=a.window_id AND p.attempt=a.attempt
               AND p.page=1 AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
               AND json_extract(p.evidence,'$.page.http_status')=200
               AND json_type(p.evidence,'$.page.request_cursor')='null')
        FROM json_each(?) due CROSS JOIN daily_windows w ON w.id=due.value
    """
    rows = ranking_rows(archive, query, identities, "Current-day")
    return {identity: (not can_checkpoint, last_head or 0)
            for identity, can_checkpoint, last_head in rows
            if last_head is None or last_head < now - HEAD_FRESH_SECONDS}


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


def repeated_history(archive, eligible):
    """Check only already due historical gaps, using the window/attempt/page keys."""
    if not eligible:
        return set()
    query = """
        SELECT w.id FROM json_each(?) due
        CROSS JOIN daily_windows w ON w.id=due.key AND w.attempts=due.value
        WHERE (SELECT count(*) FROM daily_attempts a
               WHERE a.window_id=w.id AND a.attempt BETWEEN w.attempts-2 AND w.attempts
                 AND a.started_at>=w.utc_end AND a.finished_at IS NOT NULL AND a.pages=0
                 AND json_extract(a.evidence,'$.provider')='fx-twitter-v2'
                 AND json_extract(a.evidence,'$.reason')='cursor_or_coverage_gap'
                 AND json_extract(a.evidence,'$.outcome.http_status')=200
                 AND json_type(a.evidence,'$.outcome.request_cursor')='text'
                 AND 'cursor_cycle' IN (SELECT value FROM json_each(a.evidence,'$.scan.gaps'))
              )=3
          AND EXISTS (
              SELECT 1 FROM daily_attempts h CROSS JOIN daily_pages p
              WHERE h.window_id=w.id AND h.attempt<w.attempts-2 AND h.started_at>=w.utc_end
                AND p.window_id=h.window_id AND p.attempt=h.attempt AND p.page=1
                AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
                AND json_extract(p.evidence,'$.page.http_status')=200
                AND json_type(p.evidence,'$.page.request_cursor')='null'
          )
    """
    return {identity for (identity,) in ranking_rows(archive, query, eligible, "History")}


def history_batch(history, repeated, today_count):
    """Reserve the oldest eligible probe, lending unfilled slots to today's backlog."""
    if not repeated:
        return history
    ordinary, probes = [], []
    for row in sorted(history):
        (probes if row[1] in repeated else ordinary).append(row)
    slots = BATCH_SIZE - min(today_count, BATCH_SIZE // 2)
    ordinary = ordinary[:slots - 1]
    limit = 1 if today_count > BATCH_SIZE // 2 else slots - len(ordinary)
    return ordinary + probes[:limit]


def retry_batch(cycles, current, history, *, first_pages=(), stale=None):
    """Share the existing batch between current and closed days, lending unused slots."""
    slots = min(len(cycles) + len(current), max(BATCH_SIZE // 2, BATCH_SIZE - len(history)))
    stale = stale or {}
    # Repairs already use the dedicated reset command. Only the age matters here.
    cycles = sorted(cycles, key=lambda i: (i not in stale, stale[i][1] if i in stale else 0))
    repairs = cycles[:max(slots // 2, slots - len(current))]
    ordered = sorted(current)
    if ordered and (first_pages or stale):
        # Preserve FIFO progress and the first eligible empty HTTP 500 window.
        first = next((row for row in ordered if row[1] in first_pages), None)
        ordered[1:] = sorted(ordered[1:], key=lambda row: (
            row != first, row[1] not in stale, stale.get(row[1])))
    # Lend only repeat repairs with a recent head, and keep at least one repair.
    count = slots - len(repairs)
    while (stale and len(repairs) > 1 and repairs[-1] not in stale
           and count < len(ordered) and ordered[count][1] in stale):
        repairs.pop()
        count += 1
    return repairs, ordered[:count], sorted(history)[:BATCH_SIZE - slots]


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
    eligible_gaps = {}
    first_pages = set()
    rows = candidates(archive, starts, now, include_day=True, include_priority=True)
    for identity, attempts, due, finished, reason, status, retry_after, is_today, first_page in rows:
        if identity in cycle_ids:
            continue
        at = retry_at(reason, status, finished, due, retry_after, attempts, native_budget)
        if at is not None and at <= now:
            queue = current if is_today else history
            queue.append((at, checked_id(identity), reason))
            if not is_today and reason == "cursor_or_coverage_gap" and status == 200 and attempts >= 4:
                eligible_gaps[identity] = attempts
            if is_today and first_page:
                first_pages.add(identity)
        else:
            waiting["cooldown" if at is not None else "other_gap"] += 1
    ready = len(current) + len(history)
    history = history_batch(history, repeated_history(archive, eligible_gaps), len(cycles) + len(current))
    results = Counter()
    stale = {}
    if daily["provider"]["kind"] == "fx_twitter":
        stale = stale_heads(archive, cycles + [row[1] for row in current], now)
    repairs, fresh, backfill = retry_batch(cycles, current, history, first_pages=first_pages, stale=stale)
    for identity in repairs:
        outcome = "preview" if args.dry_run else requeue(
            repair_bot, args.config, checked_id(identity), "--refresh-open-fx-empty-cursor")
        results[outcome, "open_fx_cursor_cycle"] += 1
    for _, identity, reason in fresh + backfill:
        outcome = "preview" if args.dry_run else requeue(args.bot, args.config, identity)
        results[outcome, reason] += 1
    print(f"Radar retry queue: ready={ready} open_fx_cycles={len(cycles)} cooldown={waiting['cooldown']} "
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
