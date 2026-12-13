import json
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from tools.retry_timeline import history_batch, repeated_history, retry_batch, run


class HistoryRetries(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.archive = self.root / "archive.sqlite"
        self.db = self.enterContext(closing(sqlite3.connect(self.archive)))
        self.db.executescript("""
            CREATE TABLE daily_windows (id TEXT PRIMARY KEY, attempts, utc_end, cursor);
            CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,pages,evidence,
                                         PRIMARY KEY(window_id,attempt));
            CREATE TABLE daily_pages (window_id,attempt,page,evidence, PRIMARY KEY(window_id,attempt,page));
        """)

    def add(self, key):
        self.db.execute("INSERT INTO daily_windows VALUES (?,4,100,NULL)", (key,))
        self.db.execute("INSERT INTO daily_attempts VALUES (?,1,100,101,1,'{}')", (key,))
        head = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": None}}
        self.db.execute("INSERT INTO daily_pages VALUES (?,1,1,?)", (key, json.dumps(head)))
        for n in range(2, 5):
            evidence = {"provider": "fx-twitter-v2", "reason": "cursor_or_coverage_gap",
                        "outcome": {"http_status": 200, "request_cursor": f"loop{n}"},
                        "scan": {"gaps": ["cursor_cycle"]}}
            self.db.execute("INSERT INTO daily_attempts VALUES (?,?,110,111,0,?)",
                            (key, n, json.dumps(evidence)))

    def test_only_three_settled_postclose_fx_cycles_after_a_verified_head(self):
        changes = [
            "DELETE FROM daily_attempts WHERE attempt=2",
            "UPDATE daily_attempts SET started_at=99 WHERE attempt=3",
            "UPDATE daily_attempts SET finished_at=NULL WHERE attempt=2",
            "UPDATE daily_attempts SET pages=1 WHERE attempt=3",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.reason','other') WHERE attempt=2",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.provider','other') WHERE attempt=3",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.http_status',500) WHERE attempt=2",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.request_cursor',null) WHERE attempt=2",
            "UPDATE daily_attempts SET evidence=json_remove(evidence,'$.scan.gaps') WHERE attempt=4",
            "UPDATE daily_attempts SET started_at=99 WHERE attempt=1",
            "DELETE FROM daily_pages WHERE page=1",
            "UPDATE daily_pages SET evidence=json_remove(evidence,'$.page.request_cursor') WHERE page=1",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.page.http_status',500) WHERE page=1",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.provider','other') WHERE page=1",
        ]
        due = {"good": 4, "stale": 5}
        for key in ("good", "stale", "not_due"):
            self.add(key)
        for i, change in enumerate(changes):
            key = str(i)
            due[key] = 4
            self.add(key)
            self.db.execute(change + " AND window_id=?", (key,))
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, due), {"good"})

    def test_timeout_returns_to_ordinary_order(self):
        due = {str(i): 4 for i in range(30)}
        for key in due:
            self.add(key)
        self.db.commit()
        with patch("tools.retry_timeline.time.monotonic", side_effect=[0, 3]), patch("sys.stderr"):
            self.assertEqual(repeated_history(self.archive, due), set())
        self.assertEqual(repeated_history(self.archive, {}), set())

    def test_oldest_repeat_reserved_and_only_spare_capacity_lent(self):
        probes = [(i, str(9-i), "cycle") for i in range(8)]
        ordinary = [(i, f"ordinary{i}", "transport") for i in range(8)]
        repeated = {row[1] for row in probes}
        for n, today_count, expected_probes, expected_today in [
                (8, 8, 1, 4), (2, 8, 1, 5), (0, 8, 1, 7), (0, 5, 1, 5),
                (1, 4, 3, 4), (2, 3, 3, 3), (1, 0, 7, 0), (8, 0, 1, 0)]:
            with self.subTest(ordinary=n, today=today_count):
                history = history_batch(probes[::-1] + ordinary[:n], repeated, today_count)
                repairs, today, older = retry_batch([], list(range(today_count)), history)
                self.assertEqual(len(repairs) + len(today), expected_today)
                self.assertEqual([r for r in older if r in probes], probes[:expected_probes])
                self.assertEqual([r for r in older if r in ordinary],
                                 ordinary[:min(n, 8 - expected_today - expected_probes)])

    def test_run_checks_only_due_history_and_lends_slots_to_open_repairs(self):
        args = SimpleNamespace(bot=self.root / "bot", watch_keys=self.root / "watch",
                               config=self.root / "config.toml", dry_run=False)
        args.config.write_text(f'state_dir="{self.root}"\n[daily]\nenabled=true\n[daily.provider]\nkind="fx_twitter"\n')
        args.watch_keys.write_text("approved\n")
        args.bot.with_name("telegram-archive-bot-fx-repair").touch()
        ids = [f"{i:064x}" for i in range(16)]
        for key in ids[:4]:
            self.add(key)
        self.db.executemany("INSERT INTO daily_windows VALUES (?,4,10000,NULL)", [(key,) for key in ids[4:12]])
        self.db.commit()
        # Retry order is the reverse of lexical ID order. The fourth is cooling down.
        rows = [(key, 4, 0, 200 - i, "cursor_or_coverage_gap", 200, 10000 if i == 3 else 0, False, False)
                for i, key in enumerate(ids[:4])]
        rows.extend((key, 4, 0, 200, "timeline_transport", None, None, True, False) for key in ids[4:8])
        with patch("tools.retry_timeline.time.time", return_value=9000), \
                patch("tools.retry_timeline.candidates", return_value=rows), \
                patch("tools.retry_timeline.open_fx_cycles", return_value=ids[8:12]), \
                patch("tools.retry_timeline.repeated_history", wraps=repeated_history) as check, \
                patch("tools.retry_timeline.requeue", return_value="accepted") as submit, \
                patch("builtins.print") as log:
            run(args)
        check.assert_called_once_with(self.archive, dict.fromkeys(ids[:3], 4))
        self.assertEqual([c.args[2] for c in submit.call_args_list], ids[8:11] + ids[4:8] + [ids[2]])
        self.assertIn("ready=7 open_fx_cycles=4 cooldown=1", log.call_args.args[0])
        self.assertIn("selected_today=7 selected_history=1", log.call_args.args[0])
