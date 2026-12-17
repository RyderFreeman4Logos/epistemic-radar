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
from itertools import groupby
from pathlib import Path
from zoneinfo import ZoneInfo

from tools.replay_timeline import verified_page_bytes
from tools.sync_corpus import START, TIMEZONE, checked_id, digest
from tools.watch_scope import watch_starts

BACKFILL_END = date(2026, 12, 6)
BATCH_SIZE = 8
HEAD_FRESH_SECONDS = 2 * 60 * 60
EXTRA_SLOTS = 4
MAX_QUEUE_WAIT = 30 * 60
MAX_READY = 60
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
        print(f"{label} query unavailable, using conservative defaults", file=sys.stderr)
        return []


def progress_attempts(archive, due, *, current=True):
    """Drop earlier successful work from the exponent only with a matching Fx tail page."""
    if not due:
        return {}
    # Limit the lookup to the same failed attempt. On contention the empty
    # fallback leaves the full, conservative lifetime exponent in place.
    query = """
        SELECT w.id, last.attempt - (
            SELECT a.attempt
            FROM daily_attempts a CROSS JOIN daily_pages p
            WHERE a.window_id=w.id AND a.attempt<last.attempt
              AND a.finished_at IS NOT NULL AND a.finished_at<=last.started_at
              AND a.pages>0 AND p.window_id=a.window_id AND p.attempt=a.attempt AND p.page=a.pages
              AND json_extract(a.evidence,'$.provider')='fx-twitter-v2'
              AND ((a.state='partial' AND json_extract(a.evidence,'$.reason')='page_budget_checkpoint')
                OR (a.state='open_current_day' AND json_extract(a.evidence,'$.reason')='provider_scan_budget'))
              AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
              AND json_extract(p.evidence,'$.page.http_status')=200
            ORDER BY a.attempt DESC LIMIT 1
        )
        FROM json_each(?) due CROSS JOIN daily_windows w CROSS JOIN daily_attempts last
        WHERE w.id=due.key AND w.attempts>=due.value
          AND last.window_id=w.id AND last.attempt=due.value
          AND last.state='failed' AND last.finished_at IS NOT NULL
          AND json_extract(last.evidence,'$.provider')='fx-twitter-v2'
          AND json_extract(last.evidence,'$.reason')='provider_http_failure'
          AND json_extract(last.evidence,'$.outcome.http_status')=500
          AND coalesce(json_extract(last.evidence,'$.outcome.retry_after_seconds'),0)=0
    """
    # Historical audits may need to verify the predecessor of a later claim.
    if current:
        query += " AND w.attempts=due.value"
    return {key: count for key, count in ranking_rows(archive, query, due, "Retry progress")
            if count is not None and 0 < count < due[key]}


def effective_attempts(archive, rows, now, native_budget):
    """Only an open-day Fx 500 may use a verified shorter failure streak."""
    due = {key: attempts for key, attempts, native, finished, reason, status, delay, today, _ in rows
           if today and reason == 'provider_http_failure' and status == 500
           and not delay and attempts > native_budget and native <= now
           and finished + 30 * 60 <= now}
    return progress_attempts(archive, due)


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


def empty_cycle(evidence, blobs, verified):
    """An accumulated scan gap alone does not prove that this response looped."""
    scan, outcome = evidence.get("scan") or {}, evidence.get("outcome") or {}
    if not isinstance(scan, dict) or not isinstance(outcome, dict):
        return None
    request = outcome.get("request_cursor")
    if not (evidence.get("provider") == "fx-twitter-v2"
            and evidence.get("reason") == "cursor_or_coverage_gap"
            and outcome.get("http_status") == 200
            and isinstance(request, str) and request
            and scan.get("next_cursor") == request and scan.get("ended") is False
            and type(scan.get("pages")) is int and scan["pages"] > 0
            and isinstance(scan.get("gaps"), list) and "cursor_cycle" in scan["gaps"]):
        return None
    sha, size = outcome.get("raw_digest"), outcome.get("raw_bytes")
    if not isinstance(sha, str) or type(size) is not int:
        raise ValueError("missing raw response metadata")
    if size > 8192:
        return None
    if (sha, size) not in verified:
        page = json.loads(verified_page_bytes(blobs, sha, size))
        verified[sha, size] = (page["cursor"].get("bottom")
                               if isinstance(page, dict) and isinstance(page.get("cursor"), dict)
                               and page.get("code") == 200 and page.get("results") == [] else None)
    return request if verified[sha, size] == request else None


def repeated_history(archive, eligible):
    """Return probe deadlines for proven loops. None defers an inconclusive check one tick."""
    if not eligible:
        return {}
    # Never hold a read transaction while checking files. Bound each history to
    # the nine most recent attempts and stop on any page or change in scan depth.
    query = """
        SELECT w.id, a.attempt, a.started_at, a.finished_at, a.pages, a.evidence, w.utc_end,
          EXISTS (
              SELECT 1 FROM daily_attempts h CROSS JOIN daily_pages p
              WHERE h.window_id=w.id AND h.attempt<w.attempts AND h.started_at>=w.utc_end
                AND p.window_id=h.window_id AND p.attempt=h.attempt AND p.page=1
                AND json_extract(p.evidence,'$.provider')='fx-twitter-v2'
                AND json_extract(p.evidence,'$.page.http_status')=200
                AND json_type(p.evidence,'$.page.request_cursor')='null'
          )
        FROM json_each(?) due
        CROSS JOIN daily_windows w ON w.id=due.key AND w.attempts=due.value
        CROSS JOIN daily_attempts a ON a.window_id=w.id AND a.attempt BETWEEN w.attempts-8 AND w.attempts
        ORDER BY w.id,a.attempt DESC
    """
    rows = ranking_rows(archive, query, eligible, "History")
    held = dict.fromkeys(eligible)
    verified = {}
    for key, group in groupby(rows, key=lambda row: row[0]):
        attempts = list(group)
        if attempts[0][1] != eligible[key]:
            continue
        depth, tails = None, []
        try:
            for offset, (_, n, start, end, pages, raw, close, head) in enumerate(attempts):
                if not head or n != eligible[key] - offset or pages or start < close or end is None:
                    break
                evidence = json.loads(raw) if raw else {}
                if not isinstance(evidence, dict):
                    break
                cursor = empty_cycle(evidence, archive.parent / "blobs", verified)
                if cursor is None:
                    # A failed transport or interruption in between empty responses
                    # does not establish forward progress. Never suppress a new error.
                    if offset and (not evidence.get("reason") or evidence["reason"] in (
                            "interrupted", "provider_http_failure", "timeline_transport")):
                        continue
                    break
                if depth is not None and evidence["scan"]["pages"] != depth:
                    break
                depth = evidence["scan"]["pages"]
                tails.append(cursor)
                if len(tails) == 3:
                    break
        except (OSError, ValueError):
            continue
        # An overlap replay can rotate the token without moving the page boundary.
        if len(tails) == 3:
            held[key] = attempts[0][3] + 7 * 86400
        elif len(tails) == 2 and tails[0] == tails[1]:
            held[key] = attempts[0][3] + 3 * 86400
        else:
            del held[key]
    return held


def history_batch(history, deadlines, today_count, now):
    """Only an otherwise unused slot may probe an old stalled tail."""
    ordinary = [row for row in history if row[1] not in deadlines]
    if len(ordinary) + today_count < BATCH_SIZE:
        probe = min(((deadlines[row[1]], row) for row in history
                     if deadlines.get(row[1]) is not None and deadlines[row[1]] <= now), default=None)
        if probe:
            ordinary.append(probe[1])
    return ordinary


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


def extra_capacity(archive, now, native_budget):
    """Do not keep admitting extra retries ahead of work that the producer cannot drain."""
    query = """
        SELECT count(*) FILTER (WHERE w.reason IN ('operator_retry','operator_refresh_fx_empty_cursor')),
               min(w.next_attempt_at), count(*)
        FROM json_each(?) params CROSS JOIN daily_windows w
        WHERE w.timezone=json_extract(params.value,'$.zone')
          AND (w.state != 'collecting' OR w.lease_until <= json_extract(params.value,'$.at'))
          AND w.state != 'complete' AND w.reason IS NOT 'postclose_head_exhausted'
          AND w.next_attempt_at<=json_extract(params.value,'$.at')
          AND (CASE WHEN w.reason GLOB 'postclose_head_due_*' THEN
                w.reason='postclose_head_due_fx_twitter' AND w.state IN ('failed','collecting')
                AND w.utc_end<=json_extract(params.value,'$.at')
               ELSE w.failures<json_extract(params.value,'$.limit') END)
          AND EXISTS (SELECT 1 FROM daily_watch_bindings b WHERE b.account_id=w.account_id AND b.enabled=1)
    """
    rows = ranking_rows(archive, query, [{"at": now, "zone": TIMEZONE, "limit": native_budget}], "Producer backlog")
    if not rows:
        return 0
    pending, earliest, ready = rows[0]
    if earliest is not None and earliest <= now - MAX_QUEUE_WAIT:
        return 0
    return max(0, min(EXTRA_SLOTS, BATCH_SIZE - pending, MAX_READY - ready))


def catchup_batch(cycles, current, stale, limit):
    """Fill only today's stale slots. Verified repair and fresh head requests can advance immediately."""
    choices = [(0, stale[key][1], key, None) for key in cycles if key in stale]
    choices += [(int(stale[row[1]][0]), stale[row[1]][1], row[1], row)
                for row in current if row[1] in stale]
    selected = sorted(choices)[:limit]
    return ([key for _, _, key, row in selected if row is None],
            [row for _, _, _, row in selected if row is not None], [])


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
    fx = daily["provider"]["kind"] == "fx_twitter"
    corrected = effective_attempts(archive, rows, now, native_budget) if fx else {}
    for identity, attempts, due, finished, reason, status, retry_after, is_today, first_page in rows:
        if identity in cycle_ids:
            continue
        at = retry_at(reason, status, finished, due, retry_after,
                      corrected.get(identity, attempts), native_budget)
        if at is not None and at <= now:
            queue = current if is_today else history
            queue.append((at, checked_id(identity), reason))
            if fx and not is_today and reason == "cursor_or_coverage_gap" and status == 200 and attempts >= 3:
                eligible_gaps[identity] = attempts
            if is_today and first_page:
                first_pages.add(identity)
        else:
            waiting["cooldown" if at is not None else "other_gap"] += 1
    ready = len(current) + len(history)
    results = Counter()
    stale = {}
    if fx:
        stale = stale_heads(archive, cycles + [row[1] for row in current], now)
    extra = getattr(args, "adaptive", False) and datetime.fromtimestamp(now, ZoneInfo(TIMEZONE)).minute % 15 >= 5
    if extra:
        limit = extra_capacity(archive, now, native_budget) if stale else 0
        repairs, fresh, backfill = catchup_batch(cycles, current, stale, limit)
    else:
        deadlines = repeated_history(archive, eligible_gaps)
        history = history_batch(history, deadlines, len(cycles) + len(current), now)
        if deadlines:
            print(f"Radar closed Fx tails: verified={sum(t is not None for t in deadlines.values())} "
                  f"unverified={sum(t is None for t in deadlines.values())} "
                  f"probe={sum(key in deadlines for _, key, _ in history)}")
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
          f"selected_history={len(backfill)} results={dict(results)} "
          f"mode={'catchup' if extra else 'normal'} progress_verified={len(corrected)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bot", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--watch-keys", type=Path, required=True)
    parser.add_argument("--adaptive", action="store_true",
                        help="Reserve quarter-hours for normal batches and use intervening ticks for stale Fx feeds")
    parser.add_argument("--dry-run", action="store_true")
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        raise SystemExit(f"Radar retry queue failed ({type(error).__name__})") from None


if __name__ == "__main__":
    main()
