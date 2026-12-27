import json
import sqlite3
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import watch_backfill as job
from tools.watch_scope import approved_starts


class WatchBackfillTest(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.keys = root / "radar-watch-keys.txt"
        self.extra = root / "radar-extra-watch-keys.txt"
        self.keys.write_text("old\n")
        self.extra.write_text("earlier 2026-12-24\n")
        self.config = root / "config.toml"
        self.config.write_text(
            f'state_dir="{root}"\n[daily]\nenabled=true\ntimezone="America/Los_Angeles"\n'
            '[daily.provider]\nkind="fx_twitter"\n'
        )
        self.db = sqlite3.connect(root / "archive.sqlite")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE daily_watch_bindings(watch_key,account_id,enabled);
            CREATE TABLE daily_windows(account_id,local_date,timezone,manifest);
            CREATE TABLE operational_holds(name);
            INSERT INTO daily_watch_bindings VALUES ('old', 'a', 1), ('new', 'b', 1),
                ('earlier', 'c', 1), ('off', 'd', 0), ('private', 'e', 1);
        """)
        self.today = date(2026, 12, 27)
        self.invoke(initialize=True)
        self.extra.write_text("earlier 2026-12-24\nnew 2026-12-27\noff 2026-12-27\n")

    def invoke(self, day=None, **kw):
        return job.run(self.keys, self.config, Path("collector"), day or self.today, **kw)

    def test_freezes_join_date_skips_old_disabled_unlisted_and_repeated_runs(self):
        with patch.object(job, "admit") as admit:
            self.invoke(dry_run=True)
            self.assertEqual(approved_starts(self.keys)["new"], self.today)
            self.invoke()
            admit.assert_called_once_with(Path("collector"), self.config, "new", self.today)
            dates = approved_starts(self.keys)
            self.assertEqual(dates["new"], date(2026, 12, 6))
            self.assertEqual(dates["earlier"], date(2026, 12, 24))
            self.assertEqual(approved_starts(self.keys, date(2026, 12, 7))["new"], dates["new"])
            self.assertNotIn("private", dates)
            self.db.executemany(
                "INSERT INTO daily_windows VALUES ('b', ?, 'America/Los_Angeles', ?)",
                [(f"2026-12-{n:02}", '{"watch":{"key":"new"}}') for n in range(6, 28)],
            )
            self.db.commit()
            self.invoke(date(2027, 1, 1))
            self.assertEqual(admit.call_count, 1)
            self.extra.write_text("earlier 2026-12-24\n")
            self.assertNotIn("new", approved_starts(self.keys))
            self.invoke()
            self.assertEqual(admit.call_count, 1)

    def test_hold_then_retry_anchors_once_and_preserves_earlier_history(self):
        self.extra.write_text("new 2026-11-27\n")
        self.db.execute("INSERT INTO operational_holds VALUES ('recovery')")
        self.db.commit()
        with patch.object(job, "admit") as admit:
            self.invoke()
            admit.assert_not_called()
            self.db.execute("DELETE FROM operational_holds")
            self.db.commit()
            self.invoke(date(2026, 12, 28))
            admit.assert_called_once_with(Path("collector"), self.config, "new", self.today)
        self.assertEqual(approved_starts(self.keys)["new"], date(2026, 11, 27))

    def test_missing_ledger_does_not_import_existing_roster(self):
        self.keys.with_name("radar-watch-joins.json").unlink()
        with self.assertRaises(FileNotFoundError):
            self.invoke()

    def test_one_failed_key_does_not_block_other_new_keys(self):
        self.extra.write_text("new\nprivate\n")
        with patch.object(job, "admit", side_effect=[ValueError(), None]) as admit:
            with self.assertRaises(RuntimeError):
                self.invoke()
            self.assertEqual({call.args[2] for call in admit.call_args_list}, {"new", "private"})

    def test_single_key_preview_must_match_dates_before_write(self):
        windows = [
            {
                "watch": {"key": "new", "enabled": True},
                "local_date": f"2026-12-{n:02}",
                "timezone": "America/Los_Angeles",
                "id": str(n),
            }
            for n in range(6, 28)
        ]
        with patch.object(job.subprocess, "run") as invoke:
            invoke.return_value.stdout = json.dumps({"dry_run": True, "windows": windows[1:]})
            with self.assertRaises(ValueError):
                job.admit(Path("bot"), self.config, "new", self.today)
            self.assertEqual(invoke.call_count, 1)
            self.assertIn("--dry-run", invoke.call_args.args[0])
            invoke.reset_mock()
            invoke.side_effect = [
                unittest.mock.Mock(
                    stdout=json.dumps({"dry_run": dry, "windows": windows, "created": 20, "existing": 2})
                )
                for dry in (True, False)
            ]
            job.admit(Path("bot"), self.config, "new", self.today)
            args = invoke.call_args.args[0]
            self.assertNotIn("--dry-run", args)
            self.assertEqual(args[args.index("--watch-key") + 1], "new")
            self.assertEqual(args[args.index("--from") + 1], "2026-12-06")
            self.assertEqual(args[args.index("--through") + 1], "2026-12-27")
