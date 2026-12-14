import json
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import replay_timeline as replay
from tools.reply_chain import load, thread
from tools.reply_context import public_status


def post(uid, actor, parent=None, text=None):
    row = {
        "id": uid,
        "type": "status",
        "created_timestamp": 1797289500,
        "author": {"id": actor, "screen_name": "user" + actor, "protected": False},
        "text": text or f"unique body {uid}",
    }
    if parent:
        row["replying_to"] = {"status": parent}
    return row


class ReplyContextTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = self.root = Path(temp.name)
        self.store = root / "private"
        (self.store / "pins").mkdir(parents=True)
        self.db = root / "archive.sqlite"
        (root / "blobs").mkdir()
        (root / "keys").write_text("x-fixture\n")
        with closing(sqlite3.connect(self.db)) as db:
            db.executescript("""
                CREATE TABLE sources(id TEXT PRIMARY KEY,provider TEXT,external_id TEXT);
                CREATE TABLE daily_capture_cache(source_id TEXT PRIMARY KEY,observation_ids TEXT);
                CREATE TABLE observations(id INTEGER PRIMARY KEY,source_id TEXT,extractor TEXT,
                    raw_digest TEXT,status TEXT,observed_at INTEGER);
                CREATE TABLE blobs(digest TEXT PRIMARY KEY,size INTEGER);
            """)

    def store_row(self, row, *, pin=False, expected=None):
        raw = json.dumps({"code": 200, "status": row}).encode()
        sha = replay.digest(raw)
        if pin:
            path = self.store / "pins" / (sha + ".json")
            path.write_bytes(raw)
            return path
        path = self.root / "blobs" / sha
        path.write_bytes(raw)
        identity = expected or row["id"]
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO sources VALUES(?,'x',?)", (identity, identity))
            db.execute(
                "INSERT INTO daily_capture_cache VALUES(?,?)",
                (identity, json.dumps([int(identity)])),
            )
            db.execute(
                "INSERT INTO observations VALUES(?,?,'fxembed-api-v2',?,'complete',1)",
                (int(identity), identity, sha),
            )
            db.execute("INSERT INTO blobs VALUES(?,?)", (sha, len(raw)))
        return path

    def export(self, rows, *, since="2026-11-27"):
        raw = json.dumps({"code": 200, "results": rows}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)
        pages = [("11", sha, len(raw), since)]
        output = self.root / "export"
        with patch.object(replay, "read_pages", return_value=(pages, {})):
            replay.run(
                self.db,
                self.root / "keys",
                output,
                compact=True,
                checkpoint=self.root / "checkpoint.gz",
                reply_store=self.store,
            )
        return load(output)

    def test_chain_closes_across_actors_and_is_indexed_once(self):
        self.store_row(post("100", "77"), pin=True)
        self.store_row(post("103", "11", "102"), pin=True)
        self.store_row(post("102", "77", "101"))
        self.store_row(post("101", "77", "100"))
        self.store_row(post("99", "77"), pin=True)  # not reachable
        rows = self.export([post("104", "11", "102")])
        found, missing = thread(rows, "https://x.com/example/status/103?s=46")
        self.assertIsNone(missing)
        self.assertEqual([p["post_id"] for p in found], ["100", "101", "102", "103"])
        self.assertEqual(set(rows), {"100", "101", "102", "103", "104"})
        self.assertEqual(rows["104"]["reply_context"], "inline_elsewhere")
        self.assertEqual(rows["103"]["reply_context"], "inline")
        raw = (self.root / "export/2026-12-14.md").read_text()
        self.assertEqual(raw.count("unique body 102"), 1)
        catalog = json.loads((self.root / "export/catalog.json").read_text())
        item = next(e for e in catalog["days"] if e["date"] == "2026-12-14")
        self.assertEqual(item["rows"], 2)
        self.assertEqual(item["coverage"]["verified_heads"], 0)
        with patch("tools.reply_context.LOOKUP", "do not requery"):
            self.assertEqual(self.export([post("104", "11", "102")]), rows)

    def test_promoted_parent_keeps_links_and_canonical_full_text(self):
        self.store_row(post("111", "11", "110", "the full body"), pin=True)
        self.store_row(post("110", "11", text="unique body 110 with more detail"))
        self.export([post("112", "11", "111")])
        rows = self.export(
            [
                post("110", "11"),
                post("111", "11", "110", "the full"),
                post("112", "11", "111"),
            ]
        )
        self.assertEqual(rows["110"]["text"], "unique body 110 with more detail")
        self.assertEqual(rows["111"]["text"], "the full body")
        self.assertEqual(rows["111"]["reply_context"], "archived")
        self.assertEqual(rows["112"]["reply_context"], "archived")
        self.assertEqual(len(rows), 3)

    def test_no_cross_scope_or_protected_parent_and_no_stale_pin(self):
        pin = self.store_row(post("113", "11"), pin=True)
        self.store_row({**post("110", "22"), "author": {"id": "22", "protected": True}})
        self.store_row(post("91", "77"), expected="92")
        src = [post("111", "11", "110"), post("112", "11", "92")]
        self.assertEqual(set(self.export(src)), {"111", "112", "113"})
        pin.unlink()
        self.assertEqual(set(self.export(src)), {"111", "112"})
        self.store_row(post("114", "11"), pin=True)
        self.assertFalse(self.export(src, since="2026-12-15"))
        self.assertIsNone(public_status(b'{"code":404}'))

    def test_bad_checksum_fails_before_publication(self):
        pin = self.store_row(post("113", "11"), pin=True)
        pin.write_bytes(pin.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.export([])
        pin.unlink()
        f = self.store_row(post("112", "22"))
        f.write_bytes(b"x" * f.stat().st_size)
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            self.export([post("113", "11", "112")])

    def test_quote_and_reply_reuse_one_copy_and_cycles_stop(self):
        quote = post("1", "88")
        rows = self.export(
            [{**post("2", "11", "1"), "quote": quote}, post("3", "11", "1")]
        )
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows["2"]["quote_context"], "inline_elsewhere")
        self.assertEqual(rows["3"]["reply_context"], "inline_elsewhere")
        self.store_row(post("4", "22", "5"))
        loop = self.export([post("5", "11", "4")])
        with self.assertRaisesRegex(ValueError, "cycle"):
            thread(loop, "https://x.com/i/status/5")

    def test_cross_account_public_reply_and_two_foreign_parents_with_start_gate(self):
        rows = [
            dict(post("32", "22"), replying_to_status="31"),
            post("31", "33", "30"),
            post("30", "33"),
            post("29", "44"),
            dict(post("28", "44"), author={"id": "44", "protected": True}),
        ]
        raw = json.dumps({"code": 200, "results": rows}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)
        empty = json.dumps({"code": 200, "results": []}).encode()
        blank = replay.digest(empty)
        (self.root / "blobs" / blank).write_bytes(empty)
        pages = [("11", sha, len(raw), "2026-11-27")]

        def go():
            output = self.root / "cross"
            with patch.object(replay, "read_pages", return_value=(pages, {})):
                replay.run(
                    self.db,
                    self.root / "keys",
                    output,
                    compact=True,
                    checkpoint=self.root / "ckpt.gz",
                )
            return load(output)

        self.assertEqual(go(), {})
        pages.append(("22", blank, len(empty), "2026-12-15"))
        self.assertEqual(go(), {})
        pages[-1] = ("22", blank, len(empty), "2026-11-27")
        found = go()
        self.assertEqual(set(found), {"30", "31", "32"})
        self.assertEqual(found["32"]["author"]["id"], "22")
        self.assertEqual(found["32"]["kind"], "reply")
        self.assertEqual(found, go())

    def test_short_pin_cannot_shadow_known_ancestors_or_different_attachments(self):
        def media(name):
            return {"all": [{"url": f"https://pbs.twimg.com/media/{name}"}]}

        self.store_row(
            {**post("2", "77", "1", "original longer text"), "media": media("A")}
        )
        self.store_row(post("1", "77"))
        child = post("3", "11", "2")
        self.export([child])
        self.store_row({**post("2", "77", text="short"), "media": media("B")}, pin=True)
        found = self.export([child])
        self.assertEqual(found["2"]["text"], "original longer text")
        self.assertEqual(set(found), {"1", "2", "3"})
        self.assertEqual(
            {m["url"] for m in found["2"]["media"]},
            {"https://pbs.twimg.com/media/A", "https://pbs.twimg.com/media/B"},
        )

    def test_quoted_reply_has_parent_and_author_conflicts_stop_export(self):
        self.store_row(post("1", "77"))
        rows = self.export([{**post("3", "11"), "quote": post("2", "22", "1")}])
        self.assertEqual(set(rows), {"1", "2", "3"})
        self.store_row(post("1", "44"), pin=True)
        with self.assertRaisesRegex(ValueError, "conflicting author"):
            self.export([post("4", "11", "1")])

    def test_missing_parent_is_explicit_and_negative_cache_expires(self):
        from tools import reply_context

        child = post("3", "11", "2")
        rows = self.export([child])
        found, missing = thread(rows, "https://twitter.com/i/status/3?abc=1")
        self.assertEqual([p["post_id"] for p in found], ["3"])
        self.assertEqual(missing, "2")
        self.store_row(post("2", "77"))
        with patch.object(reply_context, "LOOKUP", "do not retry yet"):
            self.assertEqual(self.export([child]), rows)
        import time

        now = time.time()
        with patch("tools.reply_context.time.time", return_value=now + 21601):
            self.assertEqual(set(self.export([child])), {"3", "2"})
        with self.assertRaisesRegex(ValueError, "invalid parent"):
            thread(
                {"3": dict(rows["3"], reply_to="invalid")}, "https://x.com/i/status/3"
            )

    def test_mutated_catalog_data_and_malformed_public_status(self):
        self.export([post("3", "11")])
        day = self.root / "export/2026-12-14.md"
        day.write_bytes(day.read_bytes() + b"corrupt")
        with self.assertRaisesRegex(ValueError, "checksum"):
            load(self.root / "export")
        self.assertIsNone(
            public_status(b'{"code":200,"status":{"id":"12","type":"status"}}')
        )
        row = {**post("33", "11"), "type": "tweet"}
        self.assertEqual(
            public_status(json.dumps({"code": 200, "tweet": row}).encode(), "33"), row
        )
