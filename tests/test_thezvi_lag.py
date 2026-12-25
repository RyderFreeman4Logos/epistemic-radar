from contextlib import closing
from datetime import datetime
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import replay_timeline
from tools.post_markdown import read_rows


class TheZviLagTest(unittest.TestCase):
    def test_next_export_includes_the_author_page_despite_unchanged_coverage(self):
        day = "2026-12-13"
        actor = "37547071"

        def stamp(time):
            return int(datetime.fromisoformat(f"{day}T{time}-08:00").timestamp())

        # Issue #8, public IDs and Los Angeles posting times from the author page.
        batch = {
            "2132082067035046002": stamp("03:55:51"),
            "2132091751347245527": stamp("04:34:20"),
            "2132096822432960767": stamp("04:54:29"),
            "2132107167616360511": stamp("05:35:36"),
            "2132143945035735200": stamp("08:01:44"),
            "2132161556653994359": stamp("09:11:43"),
            "2132191084662907235": stamp("11:09:03"),
            "2132199204890001613": stamp("11:41:19"),
            "2132199507811344654": stamp("11:42:31"),
            "2132214433162100774": stamp("12:41:50"),
            "2132248375630376977": stamp("14:56:42"),
        }
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "datetime", wraps=datetime) as clock:
            root = Path(tmp)
            archive, keys, out = root / "archive.sqlite", root / "keys", root / "posts"
            keys.write_text("sample\n")
            (root / "blobs").mkdir()
            with closing(sqlite3.connect(archive)) as db:
                db.executescript("""
                    CREATE TABLE daily_windows (id,account_id,local_date,utc_end,state,timezone,manifest);
                    CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,watch,cursor);
                    CREATE TABLE daily_pages (window_id,attempt,page,evidence,cursor);
                    CREATE TABLE daily_watch_bindings (account_id,watch_key,identity);
                    CREATE TABLE daily_account_resolutions (watch_key,identity);
                    CREATE TABLE blobs (digest PRIMARY KEY,size);
                """)
                db.execute("INSERT INTO daily_watch_bindings VALUES ('a','sample',?)", (json.dumps({"user_id": actor}),))
                db.execute("INSERT INTO daily_windows VALUES ('w','a',?,?,'partial',?,?)",
                           (day, stamp("00:00:00") + 86400, replay_timeline.TIMEZONE, '{"watch":{"key":"sample"}}'))

                def page(attempt, started, posts, cursor=None):
                    rows = [{"id": i, "author": {"id": actor}, "created_timestamp": t, "text": "sample"}
                            for i, t in posts.items()]
                    raw = json.dumps({"code": 200, "results": rows}).encode()
                    digest = replay_timeline.digest(raw)
                    (root / "blobs" / digest).write_bytes(raw)
                    evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": cursor,
                                "raw_digest": digest, "raw_bytes": len(raw)}}
                    watch = json.dumps({"provider": "x", "key": "sample", "user_id": actor})
                    db.execute("INSERT INTO daily_attempts VALUES ('w',?,?,?,?,NULL)",
                               (attempt, started, started + 10, watch))
                    db.execute("INSERT INTO daily_pages VALUES ('w',?,1,?,NULL)", (attempt, json.dumps(evidence)))

                def check(now, head, expected):
                    db.commit()
                    clock.now.return_value = datetime.fromtimestamp(now, replay_timeline.ZONE)
                    replay_timeline.run(archive, keys, out, compact=True, checkpoint=root / "cache.gz")
                    rows = read_rows((out / f"{day}.md").read_bytes())
                    self.assertEqual(len(rows), len(expected))
                    self.assertEqual({r["post_id"]: int(datetime.fromisoformat(r["posted_at"]).timestamp())
                                      for r in rows}, expected)
                    entry = json.loads((out / "catalog.json").read_bytes())["days"][-1]
                    self.assertEqual((entry["date"], entry["rows"]), (day, len(expected)))
                    self.assertEqual(entry["coverage"], {"windows": 1, "verified_heads": 1, "complete_windows": 0})
                    info = json.loads((out / "freshness.json").read_bytes())["days"][day]["authors"][actor]
                    self.assertEqual(info["last_head"], head)
                    self.assertEqual(info["qualifying_head"], head)
                    self.assertEqual(info["latest_post"], max(expected.values(), default=None))
                    self.assertIs(info["complete"], False)

                page(5, stamp("03:09:24"), {"1": stamp("00:00:00") - 1})
                page(9, stamp("15:35:10"), {}, cursor="next")
                check(stamp("16:13:35"), stamp("03:09:24"), {})
                page(12, stamp("16:18:25"), batch)
                check(stamp("16:18:54"), stamp("16:18:25"), batch)
