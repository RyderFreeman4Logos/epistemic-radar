import json
import sqlite3
import unittest
from contextlib import closing
from datetime import date, datetime, time, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from zoneinfo import ZoneInfo

from tools.retry_timeline import (
    candidates,
    open_fx_cycles,
    retry_at,
    retry_batch,
    run,
    stale_heads,
)
from tools.sync_corpus import digest


class RetryTimelineTest(unittest.TestCase):
    def test_old_failures_cannot_fill_a_batch_while_today_is_due(self):
        zone = ZoneInfo("America/Los_Angeles")
        now = int(datetime(2026, 12, 12, 23, 55, tzinfo=zone).timestamp())
        midnight = int(datetime(2026, 12, 12, tzinfo=zone).timestamp())
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(config=root / "bot.toml", watch_keys=root / "watch.txt",
                                   bot=root / "bot", dry_run=False)
            args.config.write_text(f'state_dir="{root}"\n[daily]\nenabled=true\n[daily.provider]\nkind="fx_twitter"\n')
            args.watch_keys.write_text("approved\n")
            with closing(sqlite3.connect(root / "archive.sqlite")) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id,account_id,attempts,next_attempt_at,manifest,
                        timezone,local_date,utc_end,state,reason,cursor);
                    CREATE TABLE daily_attempts (window_id,attempt,finished_at,started_at,evidence,state,generation);
                    CREATE TABLE daily_watch_bindings (account_id,watch_key,enabled);
                    CREATE TABLE daily_pages (window_id,attempt,page,evidence);
                    CREATE TABLE operational_holds (name);
                    INSERT INTO daily_watch_bindings VALUES ('a','approved',1);
                """)
                ids = [f"{i:064x}" for i in range(25)]
                for i, identity in enumerate(ids):
                    today = i >= 16
                    day = "2026-12-12" if today else "2026-12-11"
                    end = midnight + 86400 if today else midnight
                    due = now + 1 if i == 16 else now - 600
                    finished = now - (3600 if today else 7200) + i
                    delay = 7200 if i == 17 else 0
                    evidence = json.dumps({"reason": "provider_http_failure",
                                           "outcome": {"http_status": 500, "retry_after_seconds": delay}})
                    db.execute("INSERT INTO daily_windows VALUES(?, 'a', 3, ?, ?, ?, ?, ?, 'failed', 'attempt_budget_exhausted', NULL)",
                               (identity, due, '{"watch":{"key":"approved"}}', zone.key, day, end))
                    db.execute("INSERT INTO daily_attempts VALUES(?,3,?,?,?,'failed',4)",
                               (identity, finished, finished - 1, evidence))
                db.commit()
            with patch("tools.retry_timeline.time.time", return_value=now), \
                    patch("tools.retry_timeline.requeue", return_value="accepted") as submit, \
                    patch("builtins.print"):
                run(args)
            chosen = [call.args[2] for call in submit.call_args_list]
            self.assertEqual(chosen, ids[18:22] + ids[:4])

    def test_first_page_retry_keeps_repairs_and_history_in_their_slots(self):
        zone = ZoneInfo("America/Los_Angeles")
        midnight = int(datetime(2026, 12, 12, tzinfo=zone).timestamp())
        now = midnight + 20 * 3600
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            args = SimpleNamespace(config=root / "bot.toml", watch_keys=root / "watch.txt",
                                   bot=root / "bot", dry_run=False)
            repair = root / "telegram-archive-bot-fx-repair"
            repair.touch()
            args.config.write_text(f'state_dir="{root}"\n[daily]\nenabled=true\n[daily.provider]\nkind="fx_twitter"\n')
            archive = root / "archive.sqlite"
            with closing(sqlite3.connect(archive)) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id,account_id,attempts,next_attempt_at,manifest,
                        timezone,local_date,utc_start,utc_end,state,reason,cursor);
                    CREATE TABLE daily_attempts (window_id,attempt,finished_at,started_at,evidence,
                        state,generation,cursor);
                    CREATE TABLE daily_pages (window_id,attempt,page,evidence);
                    CREATE TABLE daily_watch_bindings (account_id,watch_key,enabled);
                    CREATE TABLE operational_holds (name);
                """)
                keys = []

                def add(key, *, history=False, cycle=False, cursor=None, status=500,
                        provider="fx-twitter-v2", future=False, wait=0):
                    rank = len(keys)
                    keys.append(key)
                    identity = f"{rank:064x}"
                    end = midnight if history else midnight + 86400
                    day = "2026-12-11" if history else "2026-12-12"
                    finished = now - 7200 + rank
                    due = now + 1 if future else now - 300 + rank
                    reason = "cursor_or_coverage_gap" if cycle else "provider_http_failure"
                    state = "blocked" if cycle else "failed"
                    outcome = {"http_status": status, "retry_after_seconds": wait}
                    if cursor != "missing":
                        outcome["request_cursor"] = cursor
                    evidence = {"provider": provider, "reason": reason, "outcome": outcome}
                    if cycle:
                        evidence["scan"] = {"gaps": ["cursor_cycle"]}
                    db.execute("INSERT INTO daily_watch_bindings VALUES(?,?,1)", (key, key))
                    db.execute("INSERT INTO daily_windows VALUES(?,?,3,?,?,?,?,?,?,?,?,'loop')",
                               (identity, key, due, json.dumps({"watch": {"key": key}}), zone.key,
                                day, end - 86400, end, state, reason if cycle else "attempt_budget_exhausted"))
                    db.execute("INSERT INTO daily_attempts VALUES(?,3,?,?,?,?,4,'loop')",
                               (identity, finished, finished - 1, json.dumps(evidence), state))
                    return identity

                older = [add(f"older{i}", history=True, cursor="next") for i in range(4)]
                add("older-empty", history=True)
                first = add("first", cursor="next")
                last = add("last", cursor="next")
                previous = add("previous")
                db.execute("INSERT INTO daily_pages VALUES(?,1,1,'{}')", (previous,))
                add("missing", cursor="missing")
                add("non-fx", provider="other")
                add("unavailable", status=503)
                add("denied", status=403)
                add("future", future=True)
                add("retry-after", wait=86400)
                eligible = [add("earliest"), add("later")]
                repairs = [add(f"repair{i}", cycle=True, status=200, cursor="loop") for i in range(2)]
                args.watch_keys.write_text("\n".join(keys))
                db.commit()

                def check(ordinary, *, size=8):
                    half = size // 2
                    with patch("tools.retry_timeline.BATCH_SIZE", size), \
                            patch("tools.retry_timeline.time.time", return_value=now), \
                            patch("tools.retry_timeline.requeue", return_value="accepted") as submit, \
                            patch("builtins.print"):
                        run(args)
                    expected = [(repair, args.config, i, "--refresh-open-fx-empty-cursor") for i in repairs[:half // 2]]
                    expected.extend((args.bot, args.config, i) for i in ordinary + older[:half])
                    self.assertEqual([call.args for call in submit.call_args_list], expected)

                # Two due repairs, two ordinary slots, four older windows.
                check([first, eligible[0]])
                # A single ordinary slot must retain the oldest due window.
                check([first], size=4)
                db.execute("UPDATE daily_attempts SET evidence=json_set(evidence, '$.outcome.request_cursor', null) "
                           "WHERE window_id=?", (first,))
                db.commit()
                check([first, last])

                # No qualifying candidate remains once all three have a stored page.
                db.executemany("INSERT INTO daily_pages VALUES(?,1,1,'{}')", [(i,) for i in [first] + eligible])
                db.commit()
                check([first, last])

                # Fresh repairs can lend one slot. Only ready windows can take it.
                head = json.dumps({"provider": "fx-twitter-v2",
                                   "page": {"http_status": 200, "request_cursor": None}})
                for identity in repairs:
                    db.execute("INSERT INTO daily_pages VALUES(?,3,1,?)", (identity, head))
                db.execute("UPDATE daily_windows SET cursor=NULL WHERE id=?", (eligible[1],))
                db.commit()
                with patch("tools.retry_timeline.time.time", return_value=now), \
                        patch("tools.retry_timeline.requeue", return_value="accepted") as submit, \
                        patch("builtins.print"):
                    run(args)
                self.assertEqual([call.args[2] for call in submit.call_args_list],
                                 [repairs[0], first, eligible[1], last] + older)

    def test_head_age_uses_latest_verified_page_and_distinguishes_replays(self):
        now = 100000
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with closing(sqlite3.connect(archive)) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id PRIMARY KEY,cursor);
                    CREATE TABLE daily_attempts (window_id,attempt,started_at,PRIMARY KEY(window_id,attempt));
                    CREATE TABLE daily_pages (window_id,attempt,page,evidence,PRIMARY KEY(window_id,attempt,page));
                """)
                empty = {"version": 1, "provider": "fx-twitter-v2", "last_raw": None,
                         "scan": {"pages": 0, "ended": False, "next_cursor": None}}
                replay = {**empty, "last_raw": "raw",
                          "scan": {"pages": 1, "ended": False, "overlap_cursor": None, "next_cursor": "next"}}
                windows = {"blank": None, "restart": json.dumps(empty), "overlap": json.dumps(replay),
                           "unknown": "invalid", "recent": None, "unrelated": None}
                db.executemany("INSERT INTO daily_windows VALUES(?,?)", windows.items())
                for identity in windows:
                    for n, age in enumerate((30000, 9000, 7200), start=1):
                        db.execute("INSERT INTO daily_attempts VALUES(?,?,?)", (identity, n, now - age))
                        if identity == "blank":
                            continue
                        evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": None}}
                        page = 1
                        if n == 3:
                            if identity == "restart":
                                evidence["page"]["request_cursor"] = "next"
                            if identity == "overlap":
                                page = 2
                            if identity == "unknown":
                                del evidence["page"]["request_cursor"]
                        db.execute("INSERT INTO daily_pages VALUES(?,?,?,?)", (identity, n, page, json.dumps(evidence)))
                db.commit()
            self.assertEqual(stale_heads(archive, ["blank", "restart", "overlap", "unknown", "recent"], now), {
                "blank": (False, 0), "restart": (False, 91000),
                "overlap": (True, 91000), "unknown": (True, 91000),
            })

    def test_head_ranking_interrupt_discards_all_partial_results(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with closing(sqlite3.connect(archive)) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id PRIMARY KEY, cursor);
                    CREATE TABLE daily_attempts (window_id,attempt,started_at,PRIMARY KEY(window_id,attempt));
                    CREATE TABLE daily_pages (window_id,attempt,page,evidence,PRIMARY KEY(window_id,attempt,page));
                """)
                ids = [f"due-{n}" for n in range(100)]
                db.executemany("INSERT INTO daily_windows VALUES (?,NULL)", [(i,) for i in ids])
                db.commit()
            with patch("tools.retry_timeline.time.monotonic", side_effect=[0, 3]), patch("sys.stderr"):
                self.assertEqual(stale_heads(archive, ids, 100000), {})
            self.assertEqual(set(stale_heads(archive, ids, 100000)), set(ids))

    def test_head_ranking_busy_falls_back_but_schema_errors_surface(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with closing(sqlite3.connect(archive)) as db:
                db.execute("CREATE TABLE daily_windows (id PRIMARY KEY, cursor)")
                db.execute("BEGIN EXCLUSIVE")
                with patch("sys.stderr"):
                    self.assertEqual(stale_heads(archive, ["due"], 100000), {})
                db.rollback()
            with self.assertRaisesRegex(sqlite3.OperationalError, "no such table"):
                stale_heads(archive, ["due"], 100000)

    def test_stale_repairs_keep_their_share_and_fresh_repairs_lend_to_stale_windows(self):
        cycles = ["recent", "older", "oldest"]
        current = [(i, key) for i, key in enumerate(["fifo", "resume", "head", "older_head", "empty"])]
        history = list(range(10))
        stale = {"resume": (True, 1), "head": (False, 20), "older_head": (False, 10),
                 "empty": (False, 0), "older": (True, 50), "oldest": (True, 2)}
        self.assertEqual(retry_batch(cycles, current, history, stale=stale),
                         (["oldest", "older"], [current[0], current[4]], history[:4]))
        del stale["older"]
        self.assertEqual(retry_batch(cycles, current, history, stale=stale),
                         (["oldest"], [current[0], current[4], current[3]], history[:4]))
        self.assertEqual(retry_batch(cycles, current, history[:2], stale=stale),
                         (["oldest"], [current[i] for i in (0, 4, 3, 2, 1)], history[:2]))
        # Fresh ordinary work alone cannot displace a second repair.
        self.assertEqual(retry_batch(cycles, current, history, stale={"empty": (False, 0)}),
                         (cycles[:2], [current[0], current[4]], history[:4]))

    def test_retry_batch_lends_slots_without_starving_either_day_or_repair_type(self):
        for n_cycles in range(10):
            cycles = list(range(n_cycles))
            for n_current in range(10):
                current = list(range(10, 10 + n_current))
                for n_history in range(10):
                    history = list(range(20, 20 + n_history))
                    repairs, today, older = retry_batch(cycles, current[::-1], history[::-1])
                    self.assertEqual(len(repairs + today + older), min(8, n_cycles + n_current + n_history))
                    self.assertGreaterEqual(len(older), min(4, n_history))
                    self.assertGreaterEqual(len(repairs + today), min(4, n_cycles + n_current))
                    self.assertGreaterEqual(len(repairs), min(2, n_cycles))
                    self.assertGreaterEqual(len(today), min(2, n_current))
                    self.assertEqual(repairs, cycles[:len(repairs)])
                    self.assertEqual(today, current[:len(today)])
                    self.assertEqual(older, history[:len(older)])

    def test_open_fx_repair_skips_closed_fenced_unapproved_and_future_windows(self):
        evidence = ('{"provider":"fx-twitter-v2","reason":"cursor_or_coverage_gap",'
                    '"outcome":{"http_status":200,"request_cursor":"loop"},"scan":{"gaps":["cursor_cycle"]}}')
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with sqlite3.connect(archive) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id,account_id,attempts,next_attempt_at,manifest,
                        timezone,utc_start,utc_end,state,reason,cursor);
                    CREATE TABLE daily_attempts (window_id,attempt,cursor,evidence);
                    CREATE TABLE daily_watch_bindings (account_id,watch_key,enabled);
                    CREATE TABLE operational_holds (name);
                    INSERT INTO daily_watch_bindings VALUES ('a','approved',1), ('b','other',1);
                """)
                for identity, account, key, due, end, state in (
                        ("good", "a", "approved", 20, 40, "blocked"),
                        ("closed", "a", "approved", 20, 29, "blocked"),
                        ("fenced", "a", "approved", 20, 40, "collecting"),
                        ("future", "a", "approved", 35, 40, "blocked"),
                        ("foreign", "b", "other", 20, 40, "blocked")):
                    db.execute("INSERT INTO daily_windows VALUES(?,?,3,?,?,'America/Los_Angeles',10,?,?,"
                               "'cursor_or_coverage_gap','loop')",
                               (identity, account, due, '{"watch":{"key":"' + key + '"}}', end, state))
                    db.execute("INSERT INTO daily_attempts VALUES(?,3,'loop',?)", (identity, evidence))
            self.assertEqual(open_fx_cycles(archive, ["approved"], 30), ["good"])
            with sqlite3.connect(archive) as db:
                db.execute("INSERT INTO operational_holds VALUES('restore')")
            self.assertEqual(open_fx_cycles(archive, ["approved"], 30), [])

    def test_transient_waits_for_both_cooldowns_and_keeps_retrying(self):
        self.assertEqual(retry_at("provider_http_failure", 500, 100, 0, None, 3, 3), 1900)
        self.assertEqual(retry_at("provider_http_failure", 500, 100, 4000, None, 3, 3), 4000)
        self.assertEqual(retry_at("provider_http_failure", 500, 100, 0, None, 6, 3), 3700)
        self.assertEqual(retry_at("provider_http_failure", 503, 100, 0, None, 600, 3), 86500)
        self.assertEqual(retry_at("rate_limited", 429, 100, 0, 9200, 3, 3), 9300)

    def test_unavailable_evidence_is_not_guessed(self):
        self.assertIsNone(retry_at("authentication_or_access_denied", 403, 100, 0, None, 3, 3))
        self.assertIsNone(retry_at("provider_http_failure", 501, 100, 0, None, 3, 3))
        self.assertIsNone(retry_at("coverage_gaps", 200, 100, 0, None, 3, 3))
        self.assertIsNone(retry_at("provider_scan_budget", 200, 100, 0, None, 3, 3))
        self.assertIsNotNone(retry_at("cursor_or_coverage_gap", 200, 100, 0, None, 3, 3))

    def test_retries_through_today_with_original_scope_and_respects_holds(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            db = sqlite3.connect(archive)
            db.executescript("""
                CREATE TABLE daily_windows (id,account_id,attempts,next_attempt_at,manifest,
                    timezone,local_date,utc_end,state,reason);
                CREATE TABLE daily_attempts (window_id,attempt,finished_at,started_at,evidence,state,generation);
                CREATE TABLE daily_watch_bindings (account_id,watch_key,enabled);
                CREATE TABLE operational_holds (name);
                CREATE TABLE daily_pages (window_id,attempt,page,evidence);
                CREATE TABLE failure_events (event_id,observed_at,outcome);
                INSERT INTO daily_watch_bindings VALUES ('account','approved',1), ('someone','other',1), ('extra','added',1);
            """)
            cases = [
                ("1", "account", "approved", "2026-11-28", "failed", 20),
                ("2", "account", "approved", "2026-11-28", "blocked", 20),
                ("3", "someone", "other", "2026-11-28", "failed", 20),
                ("4", "account", "approved", "2026-12-09", "failed", 20),
                ("5", "account", "approved", "2026-11-28", "failed", 5),
                ("6", "account", "approved", "2026-11-28", "failed", 20),
                ("7", "account", "approved", "2026-11-28", "failed", 20),
                ("8", "account", "approved", "2026-12-07", "failed", 20),
                ("9", "account", "approved", "2026-12-08", "failed", 5),
                ("10", "extra", "added", "2026-12-06", "failed", 20),
                ("11", "extra", "added", "2026-12-07", "failed", 20),
                ("12", "extra", "added", "2026-12-07", "failed", 5),
            ]
            zone = ZoneInfo("America/Los_Angeles")
            now = int(datetime(2026, 12, 8, 12, tzinfo=zone).timestamp())
            for identity, account, key, day, state, started in cases:
                midnight = date.fromisoformat(day) + timedelta(days=1)
                end = int(datetime.combine(midnight, time(), zone).timestamp())
                db.execute("INSERT INTO daily_windows VALUES(?,?,3,20,?,'America/Los_Angeles',?,?,?,"
                           "'attempt_budget_exhausted')",
                           (identity, account, '{"watch":{"key":"' + key + '"}}', day, end, state))
                evidence = "{}" if identity in ("6", "7") else '{"reason":"timeline_transport"}'
                db.execute("INSERT INTO daily_attempts VALUES(?,3,30,?,?,'failed',4)",
                           (identity, end - 10 + started, evidence))
            for identity, generation in (("6", 4), ("7", 3)):
                event = digest(f"timeline:{identity}:3:{generation}:finish:Internal:Failed".encode())
                db.execute("INSERT INTO failure_events VALUES(?,30,'failed')", (event,))
            db.commit()
            starts = {"approved": date(2026, 11, 27), "added": date(2026, 12, 7)}
            rows = candidates(archive, starts, now, include_day=True)
            self.assertEqual([r[0] for r in rows if r[-1]], ["9"])
            self.assertEqual(sorted(candidates(archive, starts, now)), [
                ("1", 3, 20, 30, "timeline_transport", None, None),
                ("11", 3, 20, 30, "timeline_transport", None, None),
                ("6", 3, 20, 30, "collection_state_or_storage_error", None, None),
                ("7", 3, 20, 30, None, None, None),
                ("8", 3, 20, 30, "timeline_transport", None, None),
                ("9", 3, 20, 30, "timeline_transport", None, None),
            ])
            self.assertIn("10", {row[0] for row in candidates(archive, {**starts, "added": date(2026, 11, 1)}, now)})
            db.execute("INSERT INTO operational_holds VALUES('restore')")
            db.commit()
            self.assertEqual(candidates(archive, starts, now), [])
            db.close()
