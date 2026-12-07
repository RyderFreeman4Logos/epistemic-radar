from datetime import datetime, timezone
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.replay_timeline import digest, load_page, record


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
