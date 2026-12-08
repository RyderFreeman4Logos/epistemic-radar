from datetime import date, datetime, time, timedelta
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from zoneinfo import ZoneInfo

from tools.retry_timeline import candidates, retry_at
from tools.sync_corpus import digest


class RetryTimelineTest(unittest.TestCase):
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
            self.assertEqual(sorted(candidates(archive, ["approved"], ["added"], now)), [
                ("1", 3, 20, 30, "timeline_transport", None, None),
                ("11", 3, 20, 30, "timeline_transport", None, None),
                ("6", 3, 20, 30, "collection_state_or_storage_error", None, None),
                ("7", 3, 20, 30, None, None, None),
                ("8", 3, 20, 30, "timeline_transport", None, None),
                ("9", 3, 20, 30, "timeline_transport", None, None),
            ])
            db.execute("INSERT INTO operational_holds VALUES('restore')")
            db.commit()
            self.assertEqual(candidates(archive, ["approved"], ["added"], now), [])
            db.close()
