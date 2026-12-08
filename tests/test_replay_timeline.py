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

    def test_compact_export_publishes_verified_searchable_posts_once(self):
        stamp = int(datetime(2026, 11, 29, 17, tzinfo=timezone.utc).timestamp())
        author = {"id": "456", "screen_name": "author", "name": "公開作者", "private_field": "omit-me"}
        reposter = {"id": "789", "screen_name": "reposter"}
        first = {"id": "100", "author": author, "created_timestamp": stamp, "text": "truncated",
                 "raw_text": {"text": "完整內容\n第二行", "facets": [
                     {"type": "url", "replacement": "https://site.example.com/article"},
                     {"type": "url", "replacement": "http://127.0.0.1/private"},
                     {"type": "url", "replacement": "https://user:password@domain.com/private"},
                 ]},
                 "quote": {"id": "600", "reason": "omit-me"}}
        second = {"id": "200", "author": author, "created_timestamp": stamp + 1, "text": "後續",
                  "replying_to": {"status": "100"}, "conversation_id": "100",
                  "quote": {"id": "600", "author": {"id": "678"}, "text": "被引用的原文"},
                  "media": {"videos": [
                      {"type": "video", "url": "https://video.twimg.com/media/test.mp4?signature=omit-me#fragment",
                       "thumbnail_url": "http://[::1]/private", "duration": 123, "provider": "omit-me"}
                  ]},
                  "article": {"id": "42", "title": "文章標題", "preview_text": "文章摘要", "private": "omit-me",
                              "content": {"blocks": [{"text": "文章內文"}], "entityMap": [{"value": {
                                  "type": "MARKDOWN", "data": {"markdown": "更多內文"}}}]}},
                  "capture_status": "omit-me"}
        repost = {"id": "300", "author": {"id": "888"}, "created_timestamp": stamp - 86400,
                  "raw_text": {"text": "轉載原文"}, "reposted_by": reposter}
        protected = {"id": "400", "author": author, "created_timestamp": stamp, "text": "do-not-publish"}
        protected_again = {**protected, "author": {**author, "protected": True}}
        foreign = {**first, "id": "500", "author": {"id": "999"}}
        pages = [
            ("456", [first, second, protected, foreign]),
            ("789", [{**first, "reposted_by": reposter}, repost]),
            ("456", [protected_again, {**repost, "reposted_by": author}]),
        ]
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "read_pages") as read, \
                patch.object(replay_timeline, "datetime", wraps=datetime) as clock:
            clock.now.side_effect = lambda zone: datetime.fromtimestamp(stamp, zone)
            folder = Path(tmp)
            keys = folder / "keys"
            keys.write_text("first\nsecond\n")
            blobs = folder / "blobs"
            blobs.mkdir()

            def export(observations, output):
                receipts = []
                for actor, rows in observations:
                    raw = json.dumps({"code": 200, "results": rows}).encode()
                    page_hash = digest(raw)
                    (blobs / page_hash).write_bytes(raw)
                    receipts.append((actor, page_hash, len(raw)))
                read.return_value = receipts
                replay_timeline.run(folder / "archive.sqlite", keys, output, compact=True)
                return {path.name: path.read_bytes() for path in output.iterdir()}

            files = export(pages, folder / "compact")
            refreshed = [(actor, [{**row, "likes": 23} for row in rows]) for actor, rows in reversed(pages)]
            self.assertEqual(export(refreshed, folder / "refreshed"), files)
            read.return_value.append(("456", "a" * 64, 1))
            with self.assertRaisesRegex(ValueError, "1 unreadable timeline pages"):
                replay_timeline.run(folder / "archive.sqlite", keys, folder / "compact", compact=True)
            self.assertEqual({path.name: path.read_bytes() for path in (folder / "compact").iterdir()}, files)

        catalog = json.loads(files["catalog.json"])
        self.assertEqual(catalog["schema"], "radar-posts-v1")
        self.assertNotIn("verified_account_pages", catalog)
        for entry in catalog["days"] + [catalog["undated_reposts"]]:
            self.assertEqual(entry["sha256"], digest(files[entry["path"]]))
            self.assertEqual(entry["rows"], len(files[entry["path"]].splitlines()))
        dated = files["2026-11-29.jsonl"]
        self.assertIn("完整內容".encode(), dated)
        self.assertNotIn(b"omit-me", dated)
        self.assertNotIn(b"do-not-publish", dated)
        original, reply = [json.loads(line) for line in dated.splitlines()]
        self.assertEqual(original["post_id"], "100")
        self.assertEqual(original["text"], "完整內容\n第二行")
        self.assertEqual(original["links"], ["https://site.example.com/article"])
        self.assertEqual(original["reposted_by"], [{"id": "789", "handle": "reposter"}])
        self.assertIsNone(original["repost_time"])
        self.assertEqual(original["quote_post"]["text"], "被引用的原文")
        self.assertEqual(original["quote_context"], "inline")
        self.assertEqual(reply["reply_to"], original["post_url"])
        self.assertEqual(reply["reply_context"], "archived")
        self.assertEqual(reply["thread_context"], "archived")
        self.assertEqual(reply["quote_context"], "inline_elsewhere")
        self.assertNotIn("quote_post", reply)
        self.assertNotIn("capture_status", reply)
        self.assertEqual(reply["media"], [{"type": "video", "duration": 123,
                                          "url": "https://video.twimg.com/media/test.mp4"}])
        self.assertEqual(reply["article"]["text"], "文章內文\n\n更多內文")
        undated = json.loads(files["undated-reposts.jsonl"])
        self.assertEqual(undated["text"], "轉載原文")
        self.assertEqual(undated["posted_at"], "2026-11-28T17:00:00+00:00")
        self.assertIsNone(undated["repost_time"])
        self.assertEqual([actor["id"] for actor in undated["reposted_by"]], ["456", "789"])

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
