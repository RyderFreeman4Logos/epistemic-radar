import sqlite3
import unittest
from contextlib import closing
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
from zoneinfo import ZoneInfo

from tools import retry_timeline as retry


class CatchUpTest(unittest.TestCase):
    def test_pressure_stops_admission(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        archive = root / 'archive.sqlite'
        conn = self.enterContext(closing(sqlite3.connect(archive)))
        conn.executescript("""
            CREATE TABLE daily_windows (timezone, account_id, reason, state, failures, next_attempt_at, lease_until, utc_end);
            CREATE TABLE daily_watch_bindings (account_id, enabled);
            INSERT INTO daily_watch_bindings VALUES ('actor',1);
        """)

        def add(reason, count, *, at=9999, state='planned', lease=0, failures=0):
            conn.executemany("INSERT INTO daily_windows VALUES (?,'actor',?,?,?,?,?,9900)",
                             [(retry.TIMEZONE, reason, state, failures, at, lease)] * count)
            conn.commit()

        def check(n):
            self.assertEqual(retry.extra_capacity(archive, 10000, 3), n)

        add(None, 70, state='complete')
        add('operator_retry', 8, at=11000)
        add(None, 10, state='collecting', lease=10001)
        add('attempt_budget_exhausted', 3, state='failed', failures=3)
        check(4)
        add('operator_retry', 7)
        check(1)
        add('operator_refresh_fx_empty_cursor', 1)
        check(0)
        conn.execute("DELETE FROM daily_windows")
        add(None, 57, state='partial')
        add('postclose_head_due_fx_twitter', 1, state='failed', failures=3)
        add(None, 1, state='collecting', lease=10000)
        check(1)
        add(None, 1)
        check(0)
        conn.execute("DELETE FROM daily_windows")
        add(None, 1, at=8200)
        check(0)
        with patch.object(retry, "ranking_rows", return_value=[]):
            check(0)

    def test_extra_round_only_takes_stale_open_work(self):
        current = [(1, "recent", "error"), (2, "old", "error"), (3, "direct", "error")]
        ages = {"old": (True, 2), "direct": (False, 8), "cycle": (True, 4)}
        self.assertEqual(retry.catchup_batch(["cycle", "recent-repair"], current, ages, 2),
                         (["cycle"], [current[2]], []))
        self.assertEqual(retry.catchup_batch(["cycle"], current, {}, 4), ([], [], []))

    def test_quarter_hour_schedule_and_ordinary_cli(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        args = SimpleNamespace(bot=root / "bot", watch_keys=root / "watch", config=root / "bot.toml",
                               dry_run=False, adaptive=True)
        args.config.write_text(f'state_dir="{root}"\n[daily]\nenabled=true\n[daily.provider]\nkind="fx_twitter"\n')
        args.watch_keys.write_text("approved\n")
        keys = [f"{i:064x}" for i in range(20)]
        rows = [(key, 3, 0, 1, "timeline_transport", None, None, i < 10, False) for i, key in enumerate(keys)]
        for minute, adaptive, expected in [(0, True, 8), (5, True, 4), (10, True, 4),
                                            (15, True, 8), (35, False, 8)]:
            args.adaptive = adaptive
            stamp = datetime(2026, 12, 15, 9, minute, tzinfo=ZoneInfo(retry.TIMEZONE)).timestamp()
            with patch.object(retry, 'candidates', return_value=rows), patch.object(retry.time, 'time', return_value=stamp), \
                    patch.object(retry, 'stale_heads', return_value={k: (True, i) for i, k in enumerate(keys[:7])}), \
                    patch.object(retry, 'extra_capacity', return_value=4), patch('builtins.print'), \
                    patch.object(retry, 'requeue', return_value='accepted') as submit:
                retry.run(args)
            selected = [c.args[2] for c in submit.call_args_list]
            self.assertEqual(len(selected), expected)
            if expected == 4:
                self.assertEqual(selected, keys[:4])
            else:
                self.assertEqual(selected[-4:], keys[10:14])
