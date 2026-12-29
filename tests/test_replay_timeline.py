from datetime import date, datetime, timezone
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import replay_timeline
from tools.post_markdown import SCHEMA, read_rows, render_day
from tools.replay_timeline import digest, load_page, record
from tools.research import timeline_text


class TimelineReplayTest(unittest.TestCase):
    def test_wal_limits_extended_snapshot(self):
        with TemporaryDirectory() as tmp:
            wal = Path(tmp) / "archive.sqlite-wal"
            expired = replay_timeline.snapshot_expired
            self.assertFalse(expired(wal, 239))
            self.assertTrue(expired(wal, 240))
            wal.touch()
            self.assertFalse(expired(wal, 240))
            self.assertTrue(expired(wal, 480))
            with wal.open("wb") as f:
                f.truncate(128 * 1024 * 1024)
            self.assertTrue(expired(wal, 300))

    def test_direct_author_wins_over_conflicting_preview_in_both_orders(self):
        direct = {"id": "42", "author": {"id": "2"}, "text": "original"}
        preview = {"id": "42", "author": {"id": "9", "name": "Unknown"}, "text": "much longer body"}
        quoting = {"id": "55", "author": {"id": "3"}, "quote": preview}
        for versions in ((direct, quoting), (quoting, direct)):
            posts = {}
            for item in versions:
                replay_timeline.collect_post(item, posts, set())
            self.assertEqual(posts["42"], replay_timeline.compact_post(direct, "42"))

    def test_conflicting_repost_and_parent_cannot_reattribute_watched_replies(self):
        reply = {"id": "1", "type": "status", "author": {"id": "22", "protected": False},
                 "text": "reply", "created_timestamp": 1797289500, "replying_to_status": "90"}
        reposter = {"id": "11"}
        foreign = dict(reply, author={"id": "33", "protected": False},
                       text="another speaker", replying_to_status="80")
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "read_pages") as read:
            root = Path(tmp)
            (root / "blobs").mkdir()
            keys, out = root / "keys", root / "out"
            keys.write_text("host\npeer\n")

            def page(actor, rows):
                raw = json.dumps({"code": 200, "results": rows}).encode()
                (root / "blobs" / digest(raw)).write_bytes(raw)
                return actor, digest(raw), len(raw), "2026-11-27"

            peer = page("22", [])
            good = page("11", [reply, dict(reply, id="2"), dict(reply, id="3", reposted_by=reposter),
                               dict(reply, id="5")])
            other = page("11", [
                dict(reply, id="4", author=reposter, replying_to_status="1"), foreign,
                dict(foreign, id="2", reposted_by=reposter),
                dict(foreign, id="3", reposted_by={"id": "11", "name": "wrong source"}),
                dict(foreign, id="5", author={"id": "33", "protected": True}, reposted_by=reposter),
            ])
            for first, last in ((good, other), (other, good)):
                with self.subTest(first=first[1]):
                    cache = root / first[1]
                    read.return_value = [peer, first], {}
                    replay_timeline.run(root / "db", keys, out, compact=True, checkpoint=cache)
                    read.return_value = [peer, first, last], {}
                    for checkpoint in (None, cache, cache):
                        replay_timeline.run(root / "db", keys, out, compact=True, checkpoint=checkpoint)
                        rows = read_rows((out / "2026-12-14.md").read_bytes())
                        self.assertEqual([r["author"]["id"] for r in rows], ["22", "22", "22", "11"])
                        self.assertTrue(all(r["text"] == "reply" for r in rows))
                        self.assertNotIn("reposted_by", rows[1])
                        self.assertEqual(rows[2]["reposted_by"], [reposter])
                        authors = json.loads((out / "freshness.json").read_text())["days"]["2026-12-14"]["authors"]
                        self.assertEqual(set(authors), {"11", "22"})

    def test_bad_nested_quote_cannot_overwrite_another_author_or_edge(self):
        stamp = 1798237646
        correct = str((stamp * 1000 - 1288834974657) << 22)
        other = str(int(correct) - (5244000 << 22))
        quote = {"id": correct, "created_timestamp": stamp, "text": "reply", "author": {"id": "2"}}
        row = {"id": "3", "author": {"id": "3"}, "created_timestamp": stamp + 10, "quote": quote}
        bad = {**row, "quote": {**quote, "id": other}}
        self.assertNotIn("quotes", record(bad, "3", "a", 0)[1])
        for versions in ((row, bad), (bad, row)):
            posts = {}
            for item in versions:
                replay_timeline.collect_post(item, posts, set())
            self.assertNotIn(other, posts)
            self.assertEqual(posts["3"]["quotes"], replay_timeline.post_url(correct))
            self.assertEqual(posts[correct]["author"]["id"], "2")

    def test_direct_reply_ancestor_takes_precedence_over_conflicting_quote(self):
        def status(key, actor, parent=None):
            return {"id": key, "author": {"id": actor, "protected": False}, "type": "status",
                    "text": "by " + actor, "created_timestamp": 1797289500, "replying_to_status": parent}

        page = [status("4", "11", "3"), status("3", "33", "2"), status("2", "77"),
                dict(status("5", "11"), quote=status("3", "88"))]
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "read_pages") as read, \
                patch.object(replay_timeline, "load_page") as load:
            root = Path(tmp)
            (root / "keys").write_text("host\n")
            read.return_value = [("11", "a" * 64, 1, "2026-11-27")], {}
            for rows in (page, page[::-1]):
                load.return_value = rows
                replay_timeline.run(root / "db", root / "keys", root / "out", compact=True)
                reply, quote = read_rows((root / "out/2026-12-14.md").read_bytes())
                parent = reply["reply_post"]
                self.assertEqual(parent["author"]["id"], "33")
                self.assertEqual(parent["text"], "by 33")
                self.assertEqual(parent["reply_post"]["post_id"], "2")
                self.assertEqual(quote["quote_context"], "inline_elsewhere")

    def test_displaced_repost_cannot_backdate_another_author(self):
        direct = {"id": "4", "author": {"id": "11", "protected": False}, "type": "status",
                  "text": "host", "created_timestamp": 1797289500, "replying_to_status": "3"}
        repost = dict(direct, author={"id": "22", "protected": False}, reposted_by={"id": "11"},
                      text="peer", created_timestamp=1797289500 - 10 * 86400)
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "read_pages") as read, \
                patch.object(replay_timeline, "load_page") as load:
            root = Path(tmp)
            (root / "keys").write_text("host 2026-12-12\npeer 2026-12-01\n")
            read.return_value = [("11", "a" * 64, 1, "2026-12-12"), ("22", "b" * 64, 1, "2026-12-01")], {}
            for rows in ([repost, direct], [direct, repost]):
                load.side_effect = [rows, []]
                replay_timeline.run(root / "db", root / "keys", root / "out", compact=True)
                self.assertEqual(read_rows((root / "out/2026-12-04.md").read_bytes()), [])
                item, = read_rows((root / "out/2026-12-14.md").read_bytes())
                self.assertEqual(item["author"]["id"], "11")
                self.assertNotIn("reposted_by", item)

    def test_replay_advances_with_los_angeles_day(self):
        today = datetime(2026, 12, 8, 7, 59, tzinfo=timezone.utc)
        rows = [
            {"id": str(i), "author": {"id": "456"}, "text": "body",
             "created_timestamp": int(datetime(2026, 12, 8, hour, tzinfo=timezone.utc).timestamp())}
            for i, hour in enumerate((7, 8), 1)
        ]
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "datetime", wraps=datetime) as clock, \
                patch.object(replay_timeline, "read_pages", return_value=([("456", "a" * 64, 1, "2026-11-27")], {})) as read, \
                patch.object(replay_timeline, "load_page", return_value=rows):
            clock.now.side_effect = lambda zone: today.astimezone(zone)
            folder = Path(tmp)
            keys = folder / "watch-keys.txt"
            keys.write_text("approved-key\n")
            replay_timeline.run(folder / "archive.sqlite", keys, folder / "index")
            read.assert_called_once_with(folder / "archive.sqlite", {"approved-key": date(2026, 11, 27)},
                                         date(2026, 12, 7), coverage=False)
            index = json.loads((folder / "index/catalog.json").read_text())
            self.assertNotIn("lookup", index)
            self.assertFalse(list((folder / "index").glob("lookup-*.tsv")))
            self.assertEqual(index["days"][-1]["date"], "2026-12-07")
            self.assertEqual(index["days"][-1]["rows"], 1)
            self.assertEqual(timeline_text(folder, json.loads((folder / "index/2026-12-07.jsonl").read_text()),
                                           "2026-12-07", 20, {"a" * 64: rows})["text"], "body")

    def test_only_the_extended_watch_can_publish_earlier_posts(self):
        def posted(day, actor):
            return {"id": actor, "author": {"id": actor}, "text": "body",
                    "created_timestamp": int(datetime.fromisoformat(day + "T17:00:00+00:00").timestamp())}

        pages = [("1", "a" * 64, 1, "2026-11-27"), ("2", "b" * 64, 1, "2026-09-11")]
        with TemporaryDirectory() as tmp, patch.object(replay_timeline, "read_pages", return_value=(pages, {})), \
                patch.object(replay_timeline, "load_page", side_effect=[[posted("2026-09-11", "1")],
                                                                        [posted("2026-09-11", "2")]]):
            folder = Path(tmp)
            keys = folder / "keys"
            keys.write_text("general\npersonal 2026-09-11\n")
            replay_timeline.run(folder / "archive.sqlite", keys, folder / "index")
            history = (folder / "index/2026-09-11.jsonl").read_text().splitlines()
            self.assertEqual([json.loads(row)["x_account_id"] for row in history], ["2"])
            self.assertFalse((folder / "index/2026-09-12.jsonl").exists())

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

    def test_watched_replies_on_peer_page_and_reposts_without_own_window(self):
        day = "2026-12-01"
        stamp = int(datetime.fromisoformat(day + "T18:00:00+00:00").timestamp())
        reply = {"id": "1", "type": "status", "author": {"id": "22", "protected": False},
                 "text": "reply", "created_timestamp": stamp, "replying_to_status": "90"}
        repost = {**reply, "id": "2", "reposted_by": {"id": "11"}}
        raw = json.dumps({"code": 200, "results": [
            reply, repost, repost, dict(repost, id="3", created_timestamp=stamp - 86400),
            dict(repost, id="4", replying_to_status=None), dict(repost, id="5", author={"id": "22"}),
            dict(repost, id="6", author={"id": "22", "protected": True}),
            dict(reply, id="7", author={"id": "33", "protected": False}),
            dict(repost, id="8", reposted_by={"id": "33"}),
        ]}).encode()
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            archive, keys, out = folder / "archive.sqlite", folder / "keys", folder / "compact"
            (folder / "blobs").mkdir()
            (folder / "blobs" / digest(raw)).write_bytes(raw)
            with sqlite3.connect(archive) as db:
                db.executescript("""
                CREATE TABLE daily_windows (id,account_id,local_date,utc_end,state,timezone,manifest);
                CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,watch,cursor);
                CREATE TABLE daily_pages (window_id,attempt,page,evidence,cursor);
                CREATE TABLE daily_watch_bindings (account_id,watch_key,identity);
                CREATE TABLE daily_account_resolutions (watch_key,identity);
                CREATE TABLE blobs (digest PRIMARY KEY,size);
                INSERT INTO daily_watch_bindings VALUES ('a','host','{"user_id":"11"}');
                INSERT INTO daily_watch_bindings VALUES ('b','peer','{"user_id":"33"}');
                INSERT INTO daily_account_resolutions VALUES ('peer','{"user_id":"22"}');
                INSERT INTO daily_windows VALUES ('w','a','2026-12-01',1,'complete',
                    'America/Los_Angeles','{"watch":{"key":"host"}}');
                INSERT INTO daily_attempts VALUES ('w',1,2,3,NULL,NULL);
                """)
                evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": None,
                            "raw_digest": digest(raw), "raw_bytes": len(raw)}}
                db.execute("INSERT INTO daily_pages VALUES ('w',1,1,?,NULL)", (json.dumps(evidence),))

            def export(watches):
                keys.write_text(watches)
                replay_timeline.run(archive, keys, out, compact=True, checkpoint=folder / "cache.gz")
                return read_rows((out / f"{day}.md").read_bytes())

            self.assertEqual(export("host\n"), [])
            rows = export("host\npeer 2026-12-01\n")
            self.assertEqual([r["post_id"] for r in rows], ["1", "2"])
            self.assertEqual(rows[1]["kind"], "reply")
            self.assertEqual(rows[1]["posted_at"], rows[0]["posted_at"])
            self.assertEqual(rows[1]["reposted_by"], [{"id": "11"}])
            self.assertIsNone(rows[1]["repost_time"])
            undated = read_rows((out / "undated-reposts.md").read_bytes())
            self.assertEqual([r["post_id"] for r in undated], ["3", "4", "5"])
            catalog = json.loads((out / "catalog.json").read_text())
            self.assertEqual(catalog["accounts_with_verified_pages"], 1)
            entry = next(d for d in catalog["days"] if d["date"] == day)
            self.assertEqual(entry["coverage"], {"windows": 1, "verified_heads": 1, "complete_windows": 1})
            clocks = json.loads((out / "freshness.json").read_text())["days"][day]["authors"]["22"]
            self.assertEqual(clocks["latest_post"], stamp)
            self.assertIsNone(clocks["last_head"])
            self.assertIsNone(clocks["complete"])
            self.assertEqual(export("host\npeer 2026-12-02\n"), [])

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

            def export(observations, output, checkpoint=None):
                receipts = []
                for actor, rows in observations:
                    raw = json.dumps({"code": 200, "results": rows}).encode()
                    page_hash = digest(raw)
                    (blobs / page_hash).write_bytes(raw)
                    receipts.append((actor, page_hash, len(raw), "2026-11-27"))
                read.return_value = receipts, {"2026-11-29": {"windows": 2, "verified_heads": 1, "complete_windows": 0}}
                replay_timeline.run(folder / "archive.sqlite", keys, output, compact=True, checkpoint=checkpoint)
                return {path.name: path.read_bytes() for path in output.iterdir()}

            files = export(pages, folder / "compact")
            cache = folder / "verified.gz"
            subset = export(pages[:1], folder / "initial", cache)
            self.assertNotEqual(subset, files)
            with patch.object(replay_timeline, "load_page", wraps=load_page) as parse:
                # A newly approved actor can promote a reply from an older
                # page. Revisit that page once when the actor scope changes.
                export(pages[:2], folder / "expanded", cache)
                self.assertEqual(parse.call_count, 2)
            with patch.object(replay_timeline, "load_page", wraps=load_page) as parse:
                self.assertEqual(export(list(reversed(pages)), folder / "incremental", cache), files)
                self.assertEqual(parse.call_count, 1)
            self.assertEqual(cache.stat().st_mode & 0o777, 0o600)
            with patch.object(replay_timeline, "load_page", side_effect=AssertionError):
                self.assertEqual(export(pages, folder / "repeat", cache), files)
            # A removed input invalidates the entire aggregate, including protection decisions.
            self.assertEqual(export(pages[:1], folder / "narrower", cache), subset)
            cache.write_bytes(b"broken gzip")
            self.assertEqual(export(pages, folder / "recovered", cache), files)
            page = blobs / read.return_value[0][0][1]
            original_bytes = page.read_bytes()
            page.write_bytes(original_bytes.replace(b"truncated", b"tampering"))
            with self.assertRaisesRegex(ValueError, "1 unreadable timeline pages"):
                replay_timeline.run(folder / "archive.sqlite", keys, folder / "damaged",
                                    compact=True, checkpoint=cache)
            self.assertFalse((folder / "damaged").exists())
            page.write_bytes(original_bytes)
            refreshed = [(actor, [{**row, "likes": 23} for row in rows]) for actor, rows in reversed(pages)]
            self.assertEqual(export(refreshed, folder / "refreshed"), files)
            read.return_value[0].append(("456", "a" * 64, 1, "2026-11-27"))
            with self.assertRaisesRegex(ValueError, "1 unreadable timeline pages"):
                replay_timeline.run(folder / "archive.sqlite", keys, folder / "compact", compact=True)
            self.assertEqual({path.name: path.read_bytes() for path in (folder / "compact").iterdir()}, files)

        catalog = json.loads(files["catalog.json"])
        self.assertEqual(catalog["schema"], SCHEMA)
        self.assertNotIn("verified_account_pages", catalog)
        shards = {f"{i:02d}": b"" for i in range(100)}
        shards["00"] = (b"100\t2026-11-29.md#L3\n200\t2026-11-29.md#L22\n"
                        b"300\tundated-reposts.md#L3\n600\t2026-11-29.md#L17\n")
        self.assertEqual(catalog["lookup"], {key: digest(data) for key, data in shards.items()})
        self.assertEqual({name: data for name, data in files.items() if name.endswith(".tsv")},
                         {f"lookup-{key}.tsv": data for key, data in shards.items()})
        self.assertIn(b"(lookup-42.tsv)", files["README.md"])
        for entry in catalog["days"] + [catalog["undated_reposts"]]:
            self.assertEqual(entry["sha256"], digest(files[entry["path"]]))
            self.assertEqual(entry["rows"], len(read_rows(files[entry["path"]])))
        self.assertIn(b"[2026-11-29](2026-11-29.md)", files["README.md"])
        self.assertEqual(catalog["days"][-1]["coverage"], {"windows": 2, "verified_heads": 1, "complete_windows": 0})
        self.assertFalse(any(name.endswith(".jsonl") for name in files))
        dated = files["2026-11-29.md"]
        self.assertIn("完整內容".encode(), dated)
        self.assertNotIn(b"omit-me", dated)
        self.assertNotIn(b"do-not-publish", dated)
        original, reply = read_rows(dated)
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
        undated, = read_rows(files["undated-reposts.md"])
        self.assertEqual(undated["text"], "轉載原文")
        self.assertEqual(undated["posted_at"], "2026-11-28T17:00:00+00:00")
        self.assertIsNone(undated["repost_time"])
        self.assertEqual([actor["id"] for actor in undated["reposted_by"]], ["456", "789"])

    def test_lookup_follows_only_heading_targets_and_requires_unique_matching_ids(self):
        def post(key, **fields):
            return {"post_id": key, "post_url": replay_timeline.post_url(key), "author": {"name": "A]"},
                    "text": "body", **fields}

        root = post("1", text="甲\u2028乙\n## [fake](<https://x.com/i/status/2>)",
                    reply_post=post("147", quote_post=post("1234567890123456709")))
        lookup = {"01": {}, "47": {}, "09": {}}
        with TemporaryDirectory() as tmp:
            output = Path(tmp)
            replay_timeline.write_rows(output, "day", [root], lookup=lookup)
            self.assertEqual(lookup, {"01": {"1": "day.md#L3"}, "47": {"147": "day.md#L11"},
                                      "09": {"1234567890123456709": "day.md#L16"}})
            self.assertEqual((output / "day.md").read_bytes(), render_day("day", [root]))
            with self.assertRaisesRegex(ValueError, "duplicate post heading"):
                replay_timeline.write_rows(output, "other", [post("147")], lookup=lookup)
            with self.assertRaisesRegex(ValueError, "duplicate post heading"):
                replay_timeline.write_rows(output, "other", [post("3"), post("3")], lookup=lookup)
            with self.assertRaisesRegex(ValueError, "headings do not match"):
                replay_timeline.write_rows(output, "other", [post("3", post_id="4")], lookup=lookup)
            self.assertFalse((output / "other.md").exists())

    def test_numeric_media_representation_is_stable_across_replay_order(self):
        def encode(width):
            media = replay_timeline.public_media({"url": "https://i.example.com/test", "width": width})
            return json.dumps(media)
        self.assertEqual(encode(100), encode(100.0))
        self.assertEqual(encode(0), encode(-0.0))
        self.assertIn("0.5", encode(0.5))

    def test_markdown_exact_body_and_untrusted_markers(self):
        body = "\n正文\u2028續行  \n\n<!-- radar-post {\"post_id\":0} -->\n![img](https://host.com/a)\r\n&[原文]\x00\t\n"
        post = {"post_id": "1", "post_url": "https://x.com/i/status/1", "posted_at": None,
                "author": {"name": "A --> test"}, "text": body,
                "article": {"text": "長文\n\n繁體", "preview_text": "摘要"},
                "link_card": {"description": "內容"}}
        rendered = render_day("2026-12-08", [post])
        self.assertEqual(read_rows(rendered), [post])
        self.assertEqual(rendered.count(b"\n<!-- radar-post "), 1)
        self.assertNotIn(b"![img]", rendered)
        self.assertTrue(all(not line.endswith((b" ", b"\t")) for line in rendered.split(b"\n")))

    def test_fx_overlap_replay_recovers_posts_without_claiming_another_head(self):
        stamp = int(datetime.fromisoformat("2026-12-01T18:00:00+00:00").timestamp())
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            archive = folder / "archive.sqlite"
            blobs = folder / "blobs"
            blobs.mkdir()
            keys = folder / "watch"
            keys.write_text("approved\n")
            with sqlite3.connect(archive) as db:
                db.executescript("""
                CREATE TABLE daily_windows (id,account_id,local_date,utc_end,state,timezone,manifest);
                CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,watch,cursor);
                CREATE TABLE daily_pages (window_id,attempt,page,evidence,cursor);
                CREATE TABLE daily_watch_bindings (account_id,watch_key,identity);
                CREATE TABLE daily_account_resolutions (watch_key,identity);
                CREATE TABLE blobs (digest PRIMARY KEY,size);
                INSERT INTO daily_watch_bindings VALUES ('a','approved','{"user_id":"123"}');
                INSERT INTO daily_windows VALUES ('w','a','2026-12-01',1,'failed',
                    'America/Los_Angeles','{"watch":{"key":"approved"}}');
                """)

                def page(*ids):
                    raw = json.dumps({"code": 200, "cursor": {"bottom": "next"}, "results": [
                        {"id": i, "author": {"id": "456" if i == "9" else "123", "protected": i == "8"},
                         "created_timestamp": stamp, "text": "public post " + i} for i in ids]}).encode()
                    h = digest(raw)
                    db.execute("INSERT INTO blobs VALUES (?,?)", (h, len(raw)))
                    (blobs / h).write_bytes(raw)
                    return h, len(raw)

                def cursor(h, provider="fx-twitter-v2", version=1):
                    return json.dumps({"provider": provider, "version": version, "scan": {}, "overlap_raw": h})

                def attempt(at, value, key="approved", finished=2, actor="123"):
                    watch = json.dumps({"key": key, "provider": "x", "user_id": actor})
                    db.execute("INSERT INTO daily_attempts VALUES ('w',?,1,?,?,?)", (at, finished, watch, value))

                normal, size = page("1")
                overlap, _ = page("1", "2", "8", "9")
                resumed, _ = page("3")
                invalid, _ = page("4")
                attempt(1, None)  # The final attempt cleared its cursor. Page one retained it.
                evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200, "request_cursor": "next",
                            "raw_digest": normal, "raw_bytes": size}}
                db.execute("INSERT INTO daily_pages VALUES ('w',1,1,?,?)", (json.dumps(evidence), cursor(overlap)))
                attempt(2, cursor(resumed))  # No normal page after the overlap.
                attempt(3, cursor(normal))
                attempt(4, cursor(resumed))
                attempt(5, cursor(invalid, provider="other"))
                attempt(6, cursor(invalid), key="not-approved")
                attempt(7, cursor(invalid, version=2))
                attempt(8, cursor(invalid), finished=None)
                attempt(9, cursor(invalid), actor="456")

            out = folder / "compact"
            cache = folder / "verified.gz"
            with patch.object(replay_timeline, "load_page", wraps=load_page) as parse:
                replay_timeline.run(archive, keys, out, compact=True, checkpoint=cache)
                rows = read_rows((out / "2026-12-01.md").read_bytes())
                self.assertEqual([r["post_id"] for r in rows], ["1", "2", "3"])
                self.assertEqual(parse.call_count, 3)
            catalog = json.loads((out / "catalog.json").read_text())
            day = next(d for d in catalog["days"] if d["date"] == "2026-12-01")
            self.assertEqual(day["coverage"], {"windows": 1, "verified_heads": 0, "complete_windows": 0})
            blob = blobs / resumed
            blob.write_bytes(blob.read_bytes().replace(b"public", b"broken"))
            with self.assertRaisesRegex(ValueError, "unreadable"):
                replay_timeline.run(archive, keys, out, compact=True, checkpoint=cache)


    def test_closed_day_coverage_needs_a_postclose_head_with_an_explicit_null_cursor(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with sqlite3.connect(archive) as db:
                db.executescript("""
                CREATE TABLE daily_windows (id,account_id,local_date,utc_end,state,timezone,manifest);
                CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,watch,cursor);
                CREATE TABLE daily_pages (window_id,attempt,page,evidence,cursor);
                CREATE TABLE daily_watch_bindings (account_id,watch_key,identity);
                CREATE TABLE blobs (digest PRIMARY KEY,size);
                CREATE TABLE daily_account_resolutions (watch_key,identity);
                INSERT INTO daily_watch_bindings VALUES ('a','approved','{"user_id":"1"}');
                """)
                for identity, day, started, cursor in (("early", "2026-12-07", 99, {"request_cursor": None}),
                        ("good", "2026-12-07", 100, {"request_cursor": None}),
                        ("opaque", "2026-12-07", 100, {"request_cursor": "next"}),
                        ("missing", "2026-12-07", 100, {}),
                        ("live", "2026-12-08", 99, {"request_cursor": None})):
                    db.execute("INSERT INTO daily_windows VALUES(?,'a',?,100,'complete',?,?)",
                               (identity, day, replay_timeline.TIMEZONE, '{"watch":{"key":"approved"}}'))
                    db.execute("INSERT INTO daily_attempts VALUES(?,1,?,NULL,NULL,NULL)", (identity, started))
                    evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200, **cursor}}
                    db.execute("INSERT INTO daily_pages VALUES(?,1,1,?,NULL)", (identity, json.dumps(evidence)))
            _, counts = replay_timeline.read_pages(archive, {"approved": date(2026, 11, 27)},
                                                   date(2026, 12, 8), coverage=True)
            self.assertEqual(counts, {
                "2026-12-07": {"windows": 4, "verified_heads": 1, "complete_windows": 1},
                "2026-12-08": {"windows": 1, "verified_heads": 1, "complete_windows": 0},
            })

    def test_snapshot_preserves_binding_scope_and_resolution_for_page_references(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            with sqlite3.connect(archive) as db:
                db.executescript("""
                CREATE TABLE daily_windows (id,account_id,local_date,utc_end,state,timezone,manifest,
                    UNIQUE(account_id,timezone,local_date));
                CREATE TABLE daily_attempts (window_id,attempt,started_at,finished_at,watch,cursor,PRIMARY KEY(window_id,attempt));
                CREATE TABLE daily_pages (window_id,attempt,page,evidence,cursor,PRIMARY KEY(window_id,attempt,page));
                CREATE TABLE daily_watch_bindings (account_id,watch_key PRIMARY KEY,identity);
                CREATE TABLE blobs (digest PRIMARY KEY,size);
                CREATE TABLE daily_account_resolutions (watch_key PRIMARY KEY,identity);
                INSERT INTO daily_watch_bindings VALUES ('a','general','{"user_id":"1"}');
                INSERT INTO daily_watch_bindings VALUES ('a','extended','{"user_id":"2"}');
                INSERT INTO daily_watch_bindings VALUES ('b','excluded','{"user_id":"3"}');
                INSERT INTO daily_account_resolutions VALUES ('extended','{"user_id":"4"}');
                """)
                windows = [
                    ("early", "a", "2026-09-11", replay_timeline.TIMEZONE, "extended"),
                    ("shared", "a", "2026-11-27", replay_timeline.TIMEZONE, "general"),
                    ("unapproved", "b", "2026-11-27", replay_timeline.TIMEZONE, "excluded"),
                    ("foreign", "a", "2026-11-27", "UTC", "general"),
                ]
                for identity, account, day, zone, key in windows:
                    db.execute("INSERT INTO daily_windows VALUES (?,?,?,100,'complete',?,?)",
                               (identity, account, day, zone, json.dumps({"watch": {"key": key}})))
                    db.execute("INSERT INTO daily_attempts VALUES (?,1,100,NULL,NULL,NULL)", (identity,))
                    evidence = {"provider": "fx-twitter-v2", "page": {"http_status": 200,
                                "request_cursor": None, "raw_digest": identity, "raw_bytes": 10}}
                    db.execute("INSERT INTO daily_pages VALUES (?,1,1,?,NULL)", (identity, json.dumps(evidence)))
                db.execute("INSERT INTO daily_pages SELECT window_id, attempt, 2, evidence, cursor FROM daily_pages")
            pages, counts = replay_timeline.read_pages(
                archive, {"general": date(2026, 11, 27), "extended": date(2026, 9, 11)}, date(2026, 12, 8),
                coverage=True,
            )
            self.assertEqual(pages, [("1", "shared", 10, "2026-11-27"), ("4", "early", 10, "2026-09-11"),
                                     ("4", "shared", 10, "2026-09-11")])
            self.assertEqual(counts, {
                day: {"windows": 1, "verified_heads": 1, "complete_windows": 1}
                for day in ("2026-09-11", "2026-11-27")
            })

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
