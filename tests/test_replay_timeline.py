from datetime import date, datetime, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import replay_timeline
from tools.replay_timeline import digest, load_page, record
from tools.research import timeline_text


class TimelineReplayTest(unittest.TestCase):
    def test_replay_advances_with_los_angeles_day(self):
        today = datetime(2026, 12, 8, 7, 59, tzinfo=timezone.utc)
        rows = [
            {"id": str(i), "author": {"id": "456"}, "text": "body",
             "created_timestamp": int(datetime(2026, 12, 8, hour, tzinfo=timezone.utc).timestamp())}
            for i, hour in enumerate((7, 8), 1)
        ]
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "datetime", wraps=datetime) as clock, \
                patch.object(replay_timeline, "read_pages", return_value=[("456", "a" * 64, 1)]) as read, \
                patch.object(replay_timeline, "load_page", return_value=rows):
            clock.now.side_effect = lambda zone: today.astimezone(zone)
            folder = Path(tmp)
            keys = folder / "watch-keys.txt"
            keys.write_text("approved-key\n")
            replay_timeline.run(folder / "archive.sqlite", keys, folder / "index")
            read.assert_called_once_with(folder / "archive.sqlite", ["approved-key"], date(2026, 12, 7))
            index = json.loads((folder / "index/catalog.json").read_text())
            self.assertEqual(index["days"][-1]["date"], "2026-12-07")
            self.assertEqual(index["days"][-1]["rows"], 1)
            self.assertEqual(timeline_text(folder, json.loads((folder / "index/2026-12-07.jsonl").read_text()),
                                           "2026-12-07", 20, {"a" * 64: rows})["text"], "body")

    def test_local_day_owner_repost_and_content(self):
        row = {"id": "123", "author": {"id": "456"}, "text": "body",
               "created_timestamp": int(datetime(2026, 11, 28, 0, tzinfo=timezone.utc).timestamp())}
        day, item = record(row, "456", "a" * 64, 0)
        self.assertEqual(day, "2026-11-27")
        self.assertEqual(item["post_url"], "https://x.com/i/status/123")
        self.assertNotIn("text", item)
        self.assertIsNone(record(row, "789", "a" * 64, 0))
        day, item = record({**row, "reposted_by": {"id": "789"}}, "789", "a" * 64, 0)
        self.assertIsNone(day)
        self.assertIsNone(item["activity_time"])
        self.assertNotIn("posted_at", item)

    def test_page_integrity(self):
        raw = json.dumps({"code": 200, "results": []}).encode()
        identity = digest(raw)
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            blob = folder / identity
            blob.write_bytes(raw)
            self.assertEqual(load_page(folder, identity, len(raw)), [])
            blob.write_bytes(raw.replace(b"200", b"404"))
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                load_page(folder, identity, len(raw))

    def test_text_uses_the_pinned_actor_post_and_page(self):
        item = {"id": "123", "author": {"id": "456"}, "raw_text": {"text": "preserved body"},
                "created_timestamp": int(datetime(2026, 11, 27, 16, tzinfo=timezone.utc).timestamp())}
        raw = json.dumps({"code": 200, "results": [item]}).encode()
        identity = digest(raw)
        day, row = record(item, "456", identity, 0)
        with TemporaryDirectory() as tmp:
            blobs = Path(tmp)
            self.assertEqual(timeline_text(blobs, row, day, 10, {})["text_status"], "local_page_missing")
            (blobs / identity).write_bytes(raw)
            result = timeline_text(blobs, row, day, 9, {})
            self.assertEqual(result["text"], "preserved")
            self.assertTrue(result["text_truncated"])
            self.assertEqual(result["text_sha256"], digest(b"preserved body"))
            with self.assertRaisesRegex(ValueError, "does not match"):
                timeline_text(blobs, {**row, "x_account_id": "789"}, day, 10, {})
