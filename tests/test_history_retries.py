import json
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from tools.retry_timeline import history_batch, repeated_history, retry_batch, run
from tools.sync_corpus import digest


class HistoryRetries(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "blobs").mkdir()
        self.archive = self.root / "archive.sqlite"
        self.db = self.enterContext(closing(sqlite3.connect(self.archive)))
        self.db.executescript("""
            CREATE TABLE daily_windows (id TEXT PRIMARY KEY, attempts, utc_end, cursor);
            CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,pages,evidence,
                                         PRIMARY KEY(window_id,attempt));
            CREATE TABLE daily_pages (window_id,attempt,page,evidence, PRIMARY KEY(window_id,attempt,page));
        """)

    def response(self, request="tail", results=None, bottom="tail", depth=1):
        raw = json.dumps({"code": 200, "cursor": {"bottom": bottom}, "results": results or []}).encode()
        (self.root / "blobs" / digest(raw)).write_bytes(raw)
        return json.dumps({"provider": "fx-twitter-v2", "reason": "cursor_or_coverage_gap",
                           "outcome": {"http_status": 200, "request_cursor": request,
                                       "raw_digest": digest(raw), "raw_bytes": len(raw)},
                           "scan": {"gaps": ["cursor_cycle"], "next_cursor": request, "ended": False, "pages": depth}})

    def add(self, key):
        self.db.execute("INSERT INTO daily_windows VALUES (?,4,100,NULL)", (key,))
        self.db.execute("INSERT INTO daily_attempts VALUES (?,1,100,101,1,'{}')", (key,))
        head = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": None}}
        self.db.execute("INSERT INTO daily_pages VALUES (?,1,1,?)", (key, json.dumps(head)))
        for n in range(2, 5):
            self.db.execute("INSERT INTO daily_attempts VALUES (?,?,110,111,0,?)",
                            (key, n, self.response()))

    def test_only_matching_empty_postclose_tails_after_a_verified_head(self):
        changes = [
            "UPDATE daily_attempts SET started_at=99 WHERE attempt=4",
            "UPDATE daily_attempts SET finished_at=NULL WHERE attempt=4",
            "UPDATE daily_attempts SET pages=1 WHERE attempt=3",
            "UPDATE daily_attempts SET pages=1 WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.reason','other') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.provider','other') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.http_status',500) WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.outcome.request_cursor',null) WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_remove(evidence,'$.scan.gaps') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.scan.next_cursor','other') WHERE attempt=4",
            "UPDATE daily_attempts SET evidence=json_set(evidence,'$.scan.ended',1) WHERE attempt=4",
            "UPDATE daily_attempts SET started_at=99 WHERE attempt=1",
            "DELETE FROM daily_pages WHERE page=1",
            "UPDATE daily_pages SET evidence=json_remove(evidence,'$.page.request_cursor') WHERE page=1",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.page.http_status',500) WHERE page=1",
            "UPDATE daily_pages SET evidence=json_set(evidence,'$.provider','other') WHERE page=1",
        ]
        due = {"good": 4}
        for key in ("good", "not_due"):
            self.add(key)
        for i, change in enumerate(changes):
            key = str(i)
            due[key] = 4
            self.add(key)
            self.db.execute(change + " AND window_id=?", (key,))
        for key, response in (("not-empty", self.response(results=[{}])),
                              ("moving", self.response(bottom="new")),
                              ("changed", self.response("new", bottom="new", depth=2))):
            self.add(key)
            due[key] = 4
            self.db.execute("UPDATE daily_attempts SET evidence=? WHERE window_id=? AND attempt=4",
                            (response, key))
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, due), {"good": 111 + 7 * 86400})

    def test_rotating_cursors_must_stall_three_times_at_one_depth(self):
        self.add("a")
        for n in range(2, 5):
            response = self.response(str(n), bottom=str(n))
            self.db.execute("UPDATE daily_attempts SET evidence=? WHERE attempt=?", (response, n))
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, {"a": 4}), {"a": 111 + 7 * 86400})
        self.db.execute("UPDATE daily_attempts SET pages=1 WHERE attempt=2")
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, {"a": 4}), {})

    def test_interruption_does_not_clear_a_repeated_tail_but_a_page_does(self):
        self.add("a")
        self.db.execute("UPDATE daily_attempts SET evidence='{}' WHERE attempt=3")
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, {"a": 4}), {"a": 111 + 3 * 86400})
        self.db.execute("UPDATE daily_attempts SET pages=1 WHERE attempt=3")
        self.db.commit()
        self.assertEqual(repeated_history(self.archive, {"a": 4}), {})

    def test_query_deadline_defers_only_possible_loops(self):
        due = {str(i): 4 for i in range(30)}
        for key in due:
            self.add(key)
        self.db.commit()
        with patch("tools.retry_timeline.time.monotonic", side_effect=[0, 3]), patch("sys.stderr"):
            held = repeated_history(self.archive, due)
        self.assertEqual(held, dict.fromkeys(due))
        normal = (10, "fresh", "transport")
        self.assertEqual(history_batch([normal, (1, "2", "cycle")], held, 0, 1000), [normal])

    def test_ambiguous_evidence_waits_for_next_tick_without_blocking_other_work(self):
        self.add("a")
        self.db.commit()
        with patch("tools.retry_timeline.ranking_rows", return_value=[]):
            self.assertEqual(repeated_history(self.archive, {"a": 4}), {"a": None})
        self.assertEqual(repeated_history(self.archive, {"a": 5}), {"a": None})
        raw, = (self.root / "blobs").iterdir()
        raw.write_bytes(b"x" * raw.stat().st_size)
        self.assertEqual(repeated_history(self.archive, {"a": 4}), {"a": None})
        self.assertEqual(repeated_history(self.archive, {}), {})

    def test_only_one_due_probe_can_use_an_idle_slot(self):
        probes = [(i, str(i), "cycle") for i in range(8)]
        ordinary = [(i + 10, f"ordinary{i}", "transport") for i in range(8)]
        deadlines = {str(i): 100 - i for i in range(8)}
        deadlines["7"] = None
        for n, today_count, now, expected_probes, expected_today in [
                (8, 8, 100, 0, 4), (2, 8, 100, 0, 6), (0, 8, 100, 0, 8),
                (0, 5, 93, 0, 5), (1, 4, 94, 1, 4), (2, 3, 100, 1, 3), (0, 0, 100, 1, 0)]:
            with self.subTest(ordinary=n, today=today_count, now=now):
                history = history_batch(probes + ordinary[:n], deadlines, today_count, now)
                repairs, today, older = retry_batch([], list(range(today_count)), history)
                self.assertEqual(len(repairs) + len(today), expected_today)
                self.assertEqual([r for r in older if r in probes], [probes[6]] * expected_probes)
                self.assertEqual([r for r in older if r in ordinary], ordinary[:min(n, 8 - expected_today)])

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
        self.assertEqual([c.args[2] for c in submit.call_args_list], ids[8:12] + ids[4:8])
        self.assertIn("ready=7 open_fx_cycles=4 cooldown=1", log.call_args.args[0])
        self.assertIn("selected_today=8 selected_history=0", log.call_args.args[0])
