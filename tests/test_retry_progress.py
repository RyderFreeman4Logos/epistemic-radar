import json
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools.retry_timeline import effective_attempts, progress_attempts, retry_at


class RetryProgressTest(unittest.TestCase):
    def setUp(self):
        tmp = self.enterContext(TemporaryDirectory())
        self.archive = Path(tmp) / "archive.sqlite"
        self.db = self.enterContext(closing(sqlite3.connect(self.archive)))
        self.db.executescript("""
            CREATE TABLE daily_windows (id TEXT PRIMARY KEY, attempts INTEGER);
            CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,state,pages,evidence,
                                         PRIMARY KEY(window_id,attempt));
            CREATE TABLE daily_pages (window_id,attempt,page,evidence,PRIMARY KEY(window_id,attempt,page));
        """)

    def attempt(self, key, n, state="failed", reason="provider_http_failure", pages=0):
        evidence = {"provider": "fx-twitter-v2", "reason": reason, "outcome": {}}
        if reason == "provider_http_failure":
            evidence["outcome"] = {"http_status": 500, "request_cursor": "next",
                                   "retry_after_seconds": None}
        if reason == "provider_scan_budget":
            evidence["outcome"] = {"max_scan_pages": 24}
        self.db.execute("INSERT INTO daily_attempts VALUES (?,?,?,?,?,?,?)",
                        (key, n, n * 100, n * 100 + 10, state, pages, json.dumps(evidence)))
        for page in range(1, pages + 1):
            stored = {"provider": "fx-twitter-v2", "page": {"http_status": 200,
                       "request_cursor": None if page == 1 else "next"}}
            self.db.execute("INSERT INTO daily_pages VALUES (?,?,?,?)",
                            (key, n, page, json.dumps(stored)))

    def failed_window(self, key, attempts=4, progress=1, *, scan=False):
        self.db.execute("INSERT INTO daily_windows VALUES (?,?)", (key, attempts))
        for n in range(1, attempts + 1):
            if n == progress:
                state, reason = (("open_current_day", "provider_scan_budget") if scan
                                 else ("partial", "page_budget_checkpoint"))
                self.attempt(key, n, state, reason, pages=2)
            else:
                self.attempt(key, n, "failed" if n == attempts else "blocked")

    def test_recent_progress_resets_only_the_local_failure_exponent(self):
        self.failed_window("checkpoint", attempts=13, progress=10)
        self.failed_window("scan", attempts=13, progress=7, scan=True)
        self.failed_window("continuous", attempts=13, progress=None)
        self.failed_window("not_in_batch")
        self.db.commit()
        due = {"checkpoint": 13, "scan": 13, "continuous": 13}
        before = dict(due)
        counts = progress_attempts(self.archive, due)
        self.assertEqual(counts, {"checkpoint": 3, "scan": 6})
        self.assertEqual(due, before)
        self.assertEqual(progress_attempts(self.archive, {}), {})
        finished = 1310

        def wait(key, native=0, provider=None):
            attempts = counts.get(key, due[key])
            return retry_at("provider_http_failure", 500, finished, native,
                            provider, attempts, 3) - finished

        self.assertEqual(wait("checkpoint"), 1800)
        self.assertEqual(wait("scan"), 3600)
        self.assertEqual(wait("continuous"), 28800)
        self.assertEqual(wait("checkpoint", native=finished + 7500), 7500)
        self.assertEqual(wait("checkpoint", provider=8000), 8000)

    def test_only_the_last_eligible_progress_counts(self):
        self.failed_window("multiple", attempts=10, progress=1)
        self.db.execute("DELETE FROM daily_attempts WHERE attempt IN (4,5,6,7)")
        self.attempt("multiple", 4, "open_current_day", "provider_scan_budget", 2)
        self.attempt("multiple", 5, "partial", "page_budget_checkpoint", 2)
        # A zero-page settlement and a later failed attempt with a saved page
        # cannot reset the exponent again.
        self.attempt("multiple", 6, "open_current_day", "provider_scan_budget")
        self.attempt("multiple", 7, "blocked", pages=1)
        self.db.commit()
        self.assertEqual(progress_attempts(self.archive, {"multiple": 10}), {"multiple": 5})

    def test_require_matching_settled_attempt_and_exact_fx_tail(self):
        changes = [
            "UPDATE daily_attempts SET finished_at=NULL WHERE attempt=1",
            "UPDATE daily_attempts SET finished_at=401 WHERE attempt=1",
            "UPDATE daily_attempts SET state='blocked' WHERE attempt=1",
            "UPDATE daily_attempts SET state='open_current_day' WHERE attempt=1",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.reason','provider_scan_budget') WHERE attempt=1",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.provider','other') WHERE attempt=1",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.reason','provider_retry_after') WHERE attempt=1",
            "DELETE FROM daily_pages WHERE page=2",
            "UPDATE daily_pages SET attempt=2 WHERE page=2",
            "UPDATE daily_pages SET evidence='{}' WHERE page=2",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.provider','other') WHERE page=2",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.page.http_status',500) WHERE page=2",
            "UPDATE daily_attempts SET finished_at=NULL WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.retry_after_seconds',60) WHERE attempt=4",
            "UPDATE daily_attempts SET state='collecting' WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.provider','other') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.reason','rate_limited') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.http_status',503) WHERE attempt=4",
            "DELETE FROM daily_attempts WHERE attempt=4",
        ]
        due = {"good": 4, "superseded": 4, "empty": 4, "overlap": 4, "partial_error": 4}
        self.failed_window("good")
        self.failed_window("superseded", attempts=5)
        self.db.execute("UPDATE daily_attempts SET state='failed' WHERE window_id='superseded' AND attempt=4")
        for key in ("empty", "overlap", "partial_error"):
            self.failed_window(key, progress=None)
            self.db.execute("DELETE FROM daily_attempts WHERE window_id=? AND attempt=1", (key,))
        self.attempt("empty", 1, "open_current_day", "provider_scan_budget")
        self.attempt("overlap", 1, "partial", "page_budget_checkpoint")
        self.db.execute("UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.equal_overlap',1) "
                        "WHERE window_id='overlap' AND attempt=1")
        self.attempt("partial_error", 1, "blocked", pages=2)
        for i, sql in enumerate(changes):
            key = f"invalid-{i}"
            self.failed_window(key)
            due[key] = 4
            self.db.execute(sql + " AND window_id=?", (key,))
        self.db.commit()
        self.assertEqual(progress_attempts(self.archive, due), {"good": 3})

    def test_open_fx_500_only_after_both_cooldowns(self):
        now = 410 + 1800
        rows = []

        def add(key, *, today=True, code=500, reason="provider_http_failure", delay=None,
                native=now, finished=410, n=4):
            self.failed_window(key, attempts=n)
            self.db.execute("UPDATE daily_attempts SET finished_at=? WHERE window_id=? AND attempt=?",
                            (finished, key, n))
            rows.append((key, n, native, finished, reason, code, delay, today, False))

        add("due")
        add("zero", delay=0)
        add("closed", today=False)
        add("gateway", code=502)
        add("denied", code=403)
        add("other_reason", reason="timeline_transport")
        add("explicit", delay=60)
        add("native", native=now + 1)
        add("base", finished=411)
        add("initial_budget", n=3)
        self.db.commit()
        self.assertEqual(effective_attempts(self.archive, rows, now, 3), {"due": 3, "zero": 3})
        self.assertEqual(effective_attempts(self.archive, rows, now + 1, 3),
                         {"due": 3, "zero": 3, "native": 3, "base": 3})

    def test_nine_page_claims_use_the_real_six_page_tail_and_skip_empty_settlements(self):
        due = {}
        for key, sizes in (("new", (9, 9, 6)), ("old", (8, 8, 8, 0))):
            due[key] = len(sizes) + 3
            self.db.execute("INSERT INTO daily_windows VALUES (?,?)", (key, due[key]))
            for n, size in enumerate(sizes, 1):
                if n == len(sizes):
                    self.attempt(key, n, "open_current_day", "provider_scan_budget", size)
                else:
                    self.attempt(key, n, "partial", "page_budget_checkpoint", size)
            for n in range(len(sizes) + 1, due[key] + 1):
                self.attempt(key, n, "failed" if n == due[key] else "blocked")
        self.db.commit()
        self.assertEqual(progress_attempts(self.archive, due), {"new": 3, "old": 4})
        self.db.execute("DELETE FROM daily_pages WHERE window_id='new' AND attempt=3 AND page=6")
        self.db.commit()
        self.assertEqual(progress_attempts(self.archive, due), {"new": 4, "old": 4})

    def test_busy_or_interrupted_read_keeps_the_original_exponent(self):
        for code in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_INTERRUPT):
            error = sqlite3.OperationalError()
            error.sqlite_errorcode = code
            with patch("tools.retry_timeline.sqlite3.connect", side_effect=error), patch("builtins.print"):
                self.assertEqual(progress_attempts(self.archive, {"due": 13}), {})
