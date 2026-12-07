from datetime import datetime, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.replay_timeline import digest, load_page, record
from tools.research import timeline_text


class TimelineReplayTest(unittest.TestCase):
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
