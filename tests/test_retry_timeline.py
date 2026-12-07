from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from tools.retry_timeline import candidates, retry_at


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

    def test_only_exhausted_closed_approved_windows_and_respect_holds(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            db = sqlite3.connect(archive)
            db.executescript("""
                CREATE TABLE daily_windows (id,account_id,attempts,next_attempt_at,manifest,
                    timezone,local_date,utc_end,state,reason);
                CREATE TABLE daily_attempts (window_id,attempt,finished_at,started_at,evidence,state);
                CREATE TABLE daily_watch_bindings (account_id,watch_key,enabled);
                CREATE TABLE operational_holds (name);
                INSERT INTO daily_watch_bindings VALUES ('account','approved',1), ('someone','other',1);
            """)
            cases = [
                ("1", "account", "approved", "2026-11-28", "failed", 20),
                ("2", "account", "approved", "2026-11-28", "blocked", 20),
                ("3", "someone", "other", "2026-11-28", "failed", 20),
                ("4", "account", "approved", "2026-12-07", "failed", 20),
                ("5", "account", "approved", "2026-11-28", "failed", 5),
            ]
            for identity, account, key, day, state, started in cases:
                db.execute("INSERT INTO daily_windows VALUES(?,?,3,20,?,'America/Los_Angeles',?,10,?,"
                           "'attempt_budget_exhausted')",
                           (identity, account, '{"watch":{"key":"' + key + '"}}', day, state))
                db.execute("INSERT INTO daily_attempts VALUES(?,3,30,?,?,'failed')",
                           (identity, started, '{"reason":"timeline_transport"}'))
            db.commit()
            self.assertEqual(candidates(archive, ["approved"]), [("1", 3, 20, 30, "timeline_transport", None, None)])
            db.execute("INSERT INTO operational_holds VALUES('restore')")
            db.commit()
            self.assertEqual(candidates(archive, ["approved"]), [])
            db.close()
