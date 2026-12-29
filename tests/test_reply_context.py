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


def article_post(uid="6", *, full=False):
    row = post(uid, "11", text="https://x.com/i/article/42")
    row["article"] = {"id": "42", "title": "Sample", "preview_text": "Opening"}
    if full:
        row["article"]["content"] = {"blocks": [{"text": "Opening"}, {"text": "End"}]}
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

    def export(self, rows, *, since="2026-11-27", **options):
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
                **options,
            )
        return load(output)

    def test_bound_actor_pin_does_not_need_a_homepage(self):
        from datetime import date

        self.store_row(post("7", "22", "6"), pin=True)
        self.store_row(post("6", "33"))
        raw = json.dumps({"code": 200, "results": []}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)

        def pages(*args, approved, **kwargs):
            approved["22"] = date(2026, 12, 1)
            return [("11", sha, len(raw), "2026-11-27")], {}

        output = self.root / "export"
        with patch.object(replay, "read_pages", side_effect=pages):
            replay.run(self.db, self.root / "keys", output, compact=True, reply_store=self.store)
        self.assertEqual(set(load(output)), {"6", "7"})
        snapshot = json.loads((output / "freshness.json").read_bytes())
        self.assertIsNone(snapshot["days"]["2026-12-14"]["authors"]["22"]["last_head"])

    def test_hydrated_quote_reopens_earlier_missing_branch(self):
        self.store_row({**post("30", "22"), "quote": post("40", "33", "20")})
        self.store_row(post("20", "44", "10"))
        self.store_row(post("10", "55"))
        roots = [post("99", "11", "40"), post("98", "11", "30")]
        found = self.export(roots)
        self.assertEqual(set(found), {"99", "98", "40", "30", "20", "10"})
        self.assertEqual(found["40"]["reply_to"], replay.post_url("20"))
        self.assertEqual(self.export(roots[::-1]), found)
        self.assertEqual(set(self.export(roots, context_depth=2)), set(found) - {"10"})

    def test_linked_root_and_short_pin_gain_retained_ancestors_on_first_read(self):
        self.store_row(post("3", "11", "2"))
        self.store_row(post("2", "77", "1"), pin=True)
        self.store_row({**post("2", "77", "1"), "quote": post("5", "33")})
        self.store_row(post("1", "88"))
        rows = self.export([post("4", "11", "3"), post("3", "11")])
        self.assertEqual(set(rows), set("12345"))
        self.assertEqual(rows["4"]["reply_context"], "archived")

    def test_one_bounded_batch_can_continue_a_new_reply_chain(self):
        self.enable_queue()
        seen = []

        def fetch(key, **kwargs):
            seen.append(key)
            row = post(key, "77", str(int(key) - 1))
            return 200, json.dumps({"code": 200, "tweet": row}).encode(), 0
        roots = [post("9", "11", "7"), post("8", "11", "7")]
        with (patch("tools.context_fetch.fetch_status", side_effect=fetch),
              patch("tools.reply_context.REQUESTS", 3),
              patch("tools.reply_context.INTERVAL", 0)):
            found = self.export(roots, fetch_context=True)
            self.assertEqual(seen, ["7", "6", "5"])
            self.assertEqual(set(found), set("98765"))
            self.assertEqual(found["5"]["reply_context"], "link_only")
            self.assertEqual(self.export(roots, fetch_context=True, context_depth=3), found)
            self.assertEqual(seen, ["7", "6", "5"])

    def test_network_spacing_does_not_exhaust_the_local_lookup_budget(self):
        self.enable_queue()
        clock = [2000.0]
        seen = []

        def fetch(key, **kwargs):
            seen.append(key)
            row = post(key, "77", str(int(key) - 1))
            return 200, json.dumps({"code": 200, "tweet": row}).encode(), 0

        with (patch("tools.context_fetch.fetch_status", side_effect=fetch),
              patch("tools.reply_context.time.monotonic", side_effect=lambda: clock[0]),
              patch("tools.reply_context.time.time", side_effect=lambda: clock[0]),
              patch("tools.reply_context.time.sleep", side_effect=lambda delay: clock.__setitem__(0, clock[0] + delay))):
            found = self.export([post("9", "11", "8")], fetch_context=True)
        self.assertEqual(seen, list("876543"))
        self.assertEqual(clock[0], 2020.0)
        self.assertEqual(set(found), set("9876543"))

    def test_new_conflicting_lookup_cannot_invalidate_a_valid_pin(self):
        self.store_row(post("3", "11", "2"), pin=True)
        self.store_row(post("3", "77", "1"))
        self.store_row(post("2", "33"))
        for _ in range(2):
            found = self.export([post("4", "11", "3")])
            self.assertEqual(set(found), set("234"))
            self.assertEqual(found["3"]["author"]["id"], "11")

    def test_slow_lookup_can_use_public_request_but_busy_lookup_cannot(self):
        self.enable_queue()
        roots = [post("9", "11", "8"), post("7", "11", "6")]
        clock = [100.0]
        def lookup(db, key):
            if key == "6":
                clock[0] += 13
        def respond(key, **kwargs):
            return 200, json.dumps({"code": 200, "tweet": post(key, "22")}).encode(), 0

        with (patch("tools.context_fetch.fetch_status", side_effect=respond) as fetch,
              patch("tools.reply_context.INTERVAL", 0),
              patch("tools.reply_context.time.monotonic", side_effect=lambda: clock[0])):
            with patch("tools.reply_context.lookup", side_effect=[None, False]):
                self.export(roots, fetch_context=True)
                fetch.assert_not_called()
            with patch("tools.reply_context.lookup", side_effect=lookup):
                rows = self.export(roots, fetch_context=True)
                self.assertEqual(set(rows), set("9876"))
                self.assertEqual(fetch.call_count, 2)

    def test_new_pin_conflict_keeps_the_verified_local_edge(self):
        import time
        self.store_row(dict(post("3", "11"), text=""), pin=True)
        self.store_row(dict(post("3", "11", "2"), text=""))
        self.store_row(post("2", "33"))
        roots = [post("4", "11", "3")]
        first = self.export(roots)
        self.assertIn("2", first)
        raw = json.dumps({"code": 200, "status": post("3", "77")}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)
        with (patch("tools.reply_context.lookup", return_value=(sha, len(raw), "complete")),
              patch("tools.reply_context.time.time", return_value=time.time() + 21610)):
            self.assertEqual(self.export(roots), first)
        state = json.loads((self.store / "references.json").read_bytes())
        self.assertNotIn("3", state["denied"])
        self.assertIn("3", state["hits"])
        self.assertEqual(self.export(roots), first)

    def test_deferred_pin_lookup_never_skips_local_check_or_suppresses_future_lookup(self):
        self.enable_queue()
        self.store_row(dict(post("6", "11", "5"), text=""), pin=True)
        self.store_row(post("5", "22"))
        roots = [dict(post("9", "11", "8"), text="")]
        clock = [100.0]

        def slow(db, key):
            clock[0] += 13

        with (patch("tools.reply_context.lookup", side_effect=slow),
              patch("tools.reply_context.time.monotonic", side_effect=lambda: clock[0]),
              patch("tools.context_fetch.fetch_status", return_value=(404, None, 0)) as fetch,
              patch("tools.reply_context.INTERVAL", 0)):
            self.export(roots, fetch_context=True)
            self.assertEqual([call.args[0] for call in fetch.call_args_list], ["9"])
        self.store_row(post("6", "11", "5"))
        self.assertEqual(self.export(roots)["6"]["text"], "unique body 6")

    def test_empty_refresh_ignores_changing_counters_and_slows_remote_retries(self):
        import time
        self.enable_queue()
        self.store_row(post("2", "33"))
        roots = [post("4", "11", "3")]
        empty = dict(post("3", "22", "2"), text="")
        now = time.time()
        responses = [(200, json.dumps({"code": 200, "tweet": dict(empty, views=n)}).encode(), 0)
                     for n in [10, 11, 12]]
        with patch("tools.context_fetch.fetch_status", side_effect=responses) as fetch:
            for hour in [0, 7, 14]:
                with patch("tools.reply_context.time.time", return_value=now + hour * 3600):
                    self.assertEqual(set(self.export(roots, fetch_context=True)), set("234"))
        self.assertEqual(len(list((self.store / "ancestors").iterdir())), 1)
        self.assertEqual(fetch.call_count, 2)
        self.assertFalse(json.loads((self.store / "references.json").read_bytes()).get("prior"))

    def test_local_metadata_refresh_reuses_the_retained_digest(self):
        import time
        roots = [post("4", "11", "3")]
        empty = dict(post("3", "22", "2"), text="")
        original = self.store_row(empty)
        self.store_row(post("2", "33"))
        self.export(roots)
        raw = json.dumps({"code": 200, "status": dict(empty, likes=7)}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)
        with (patch("tools.reply_context.lookup", return_value=(sha, len(raw), "complete")),
              patch("tools.reply_context.time.time", return_value=time.time() + 21610)):
            self.assertEqual(set(self.export(roots)), set("234"))
        state = json.loads((self.store / "references.json").read_bytes())
        self.assertEqual(state["hits"]["3"][0], original.name)
        self.assertFalse(state.get("prior"))

    def test_empty_watched_reply_body_can_use_a_public_status(self):
        self.enable_queue()
        reply = post("3", "11", "2")
        self.store_row(post("2", "22"))
        raw = json.dumps({"code": 200, "tweet": reply}).encode()
        with patch("tools.context_fetch.fetch_status", return_value=(200, raw, 0)) as fetch:
            found = self.export([{**reply, "text": ""}], fetch_context=True)
        self.assertEqual(fetch.call_count, 1)
        self.assertEqual(found["3"]["text"], reply["text"])
        self.assertEqual(found["2"]["text"], post("2", "22")["text"])

    def test_newly_discovered_parents_respect_producer_and_persisted_cooldown(self):
        import time

        self.enable_queue()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO sources VALUES('5','x','5')")
            db.execute("INSERT INTO daily_capture_work VALUES('5','blocked')")
        (self.store / "references.json").write_text(json.dumps({
            "hits": {}, "later": {}, "retry": {"4": time.time() + 3600}
        }))
        raw = json.dumps({"code": 200, "status": {**post("7", "33", "5"),
                                                 "quote": post("6", "44", "4")}}).encode()
        with (patch("tools.context_fetch.fetch_status", return_value=(200, raw, 0)) as fetch,
              patch("tools.reply_context.INTERVAL", 0)):
            found = self.export([post("8", "11", "7")], fetch_context=True)
        self.assertEqual(fetch.call_count, 1)
        self.assertEqual(set(found), {"8", "7", "6"})
        self.assertEqual(found["6"]["reply_context"], "link_only")

    def test_local_bodyless_status_keeps_edges_and_can_recover(self):
        from tools.reply_chain import conversation

        self.enable_queue()
        self.store_row(dict(post("3", "22", "2"), text=""))
        self.store_row(post("2", "33"))
        roots = [post("4", "11", "3")]
        gap = self.export(roots)
        self.assertEqual(set(gap), {"2", "3", "4"})
        self.assertTrue(conversation(gap, ["4"])["has_gaps"])
        raw = json.dumps({"code": 200, "tweet": post("3", "22", "2")}).encode()
        with patch("tools.context_fetch.fetch_status", return_value=(200, raw, 0)) as fetch:
            found = self.export(roots, fetch_context=True)
            self.assertEqual(found["3"]["text"], "unique body 3")
            self.assertEqual(found, self.export(roots, fetch_context=True))
            self.assertEqual(fetch.call_count, 1)

    def test_sqlite_refresh_without_parent_keeps_previous_public_edge(self):
        import time

        roots = [post("4", "11", "3")]
        self.store_row(post("2", "33"))
        self.store_row(dict(post("3", "22", "2"), text=""))
        self.export(roots)
        raw = json.dumps({"code": 200, "status": post("3", "22")}).encode()
        sha = replay.digest(raw)
        (self.root / "blobs" / sha).write_bytes(raw)
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO observations VALUES(8,'3','fxembed-api-v2',?,'complete',2)", (sha,))
            db.execute("INSERT INTO blobs VALUES(?,?)", (sha, len(raw)))
        with patch("tools.reply_context.time.time", return_value=time.time() + 21610):
            found = self.export(roots)
        self.assertEqual(set(found), set("234"))
        self.assertEqual(found["3"]["text"], "unique body 3")
        self.assertEqual(self.export(roots), found)

    def test_public_refresh_without_parent_keeps_previous_public_edge(self):
        import time

        self.enable_queue()
        self.store_row(post("2", "33"))
        roots = [post("4", "11", "3")]
        responses = [(200, json.dumps({"code": 200, "tweet": row}).encode(), 0)
                     for row in [dict(post("3", "22", "2"), text=""), post("3", "22")]]
        with patch("tools.context_fetch.fetch_status", side_effect=responses) as fetch:
            self.export(roots, fetch_context=True)
            with patch("tools.reply_context.time.time", return_value=time.time() + 21610):
                found = self.export(roots, fetch_context=True)
            self.assertEqual(set(found), set("234"))
            self.assertEqual(found["3"]["text"], "unique body 3")
            self.assertEqual(self.export(roots, fetch_context=True), found)
            self.assertEqual(fetch.call_count, 2)

    def test_remote_metadata_does_not_mask_a_later_local_body(self):
        import time

        self.enable_queue()
        raw = json.dumps({"code": 200, "tweet": dict(post("3", "22", "2"), text="")}).encode()
        self.store_row(post("2", "33"))
        roots = [post("4", "11", "3")]
        with patch("tools.context_fetch.fetch_status", return_value=(200, raw, 0)) as fetch:
            self.export(roots, fetch_context=True)
            self.store_row(post("3", "22", "2"))
            with patch("tools.reply_context.time.time", return_value=time.time() + 21610):
                found = self.export(roots, fetch_context=True)
            self.assertEqual(found["3"]["text"], "unique body 3")
            self.assertEqual(fetch.call_count, 1)

    def test_remote_parent_can_expose_a_shared_root_with_local_ancestors(self):
        self.enable_queue()
        self.store_row(post("7", "11", "6"))
        self.store_row(post("6", "22"))
        raw = json.dumps({"code": 200, "tweet": post("8", "33", "7")}).encode()
        with patch("tools.context_fetch.fetch_status", return_value=(200, raw, 0)) as fetch:
            found = self.export([post("9", "11", "8"), post("7", "11")], fetch_context=True)
        self.assertEqual(set(found), set("6789"))
        self.assertEqual(fetch.call_count, 1)

    def test_automatic_nested_conflict_under_a_pin_is_quarantined(self):
        self.store_row(post("3", "11", "2"), pin=True)
        self.store_row({**post("3", "11"), "quote": post("2", "77")})
        found = self.export([post("2", "11")])
        self.assertEqual(found["2"]["author"]["id"], "11")
        self.assertEqual(json.loads((self.store / "references.json").read_bytes())["conflicts"],
                         {"2": ["11", "77"]})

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

    def enable_queue(self):
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute(
                "CREATE TABLE daily_capture_work(source_id PRIMARY KEY, state TEXT)"
            )

    def test_root_article_prefers_verified_retained_text_and_keeps_coverage(self):
        self.enable_queue()
        row = article_post(full=True)
        row["text"] = "unrelated replacement status text"
        row["article"]["preview_text"] = "different preview"
        self.store_row(row)
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("UPDATE observations SET status='partial'")
        roots = [article_post(), post("7", "11"), article_post("8", full=True)]
        with patch("tools.context_fetch.fetch_status") as fetch:
            found = self.export(roots, fetch_context=True, context_depth=0)
            with patch("tools.reply_context.LOOKUP", "never requery"):
                self.assertEqual(self.export(roots, fetch_context=True), found)
                self.assertEqual(
                    self.export(roots + [article_post(full=True)], fetch_context=True),
                    found,
                )
            fetch.assert_not_called()
        self.assertEqual(found["6"]["article"]["text"], "Opening\n\nEnd")
        self.assertEqual(found["6"]["article"]["preview_text"], "Opening")
        self.assertIn("https://x.com/i/article/42", found["6"]["links"])
        self.assertEqual(found["6"]["text"], roots[0]["text"])
        catalog = json.loads((self.root / "export/catalog.json").read_bytes())
        day = next(e for e in catalog["days"] if e["date"] == "2026-12-14")
        self.assertEqual(day["rows"], 3)
        self.assertEqual(day["coverage"]["complete_windows"], 0)

    def test_root_article_remote_body_after_retained_preview_survives_replay(self):
        self.enable_queue()
        self.store_row(article_post())
        roots = [article_post()]
        raw = json.dumps({"code": 200, "tweet": article_post(full=True)}).encode()
        with patch(
            "tools.context_fetch.fetch_status", return_value=(200, raw, 0)
        ) as fetch:
            self.assertNotIn("text", self.export(roots)["6"]["article"])
            found = self.export(roots, fetch_context=True)
            self.assertEqual(found["6"]["article"]["text"], "Opening\n\nEnd")
            self.assertEqual(self.export(roots, fetch_context=True), found)
            self.assertEqual(self.export(roots), found)
            fetch.assert_called_once()
            self.assertEqual(fetch.call_args.args, ("6",))

    def test_root_article_unavailable_or_mismatched_stays_preview_only(self):
        self.enable_queue()
        wrong_author = dict(
            article_post("1", full=True), author={"id": "22", "protected": False}
        )
        wrong_article = article_post("2", full=True)
        wrong_article["article"]["id"] = "43"
        private = article_post("3", full=True)
        private["author"]["protected"] = True
        self.store_row(wrong_author)
        self.store_row(wrong_article)
        self.store_row(private)
        self.store_row(article_post("10", full=True), expected="4")
        roots = [article_post(str(i)) for i in range(1, 9)]
        wrong_remote = article_post("7", full=True)
        wrong_remote["article"]["id"] = "43"
        echoed = article_post("8", full=True)
        echoed["article"]["content"]["blocks"].pop()
        echoed["article"]["preview_text"] = "Opening changed"
        echoed["article"]["content"]["blocks"][0]["text"] = "Opening changed"

        def respond(key, **kwargs):
            if key == "5":
                return 404, None, 0
            row = {"6": article_post(), "7": wrong_remote, "8": echoed}[key]
            return 200, json.dumps({"code": 200, "status": row}).encode(), 0

        with (
            patch("tools.context_fetch.fetch_status", side_effect=respond) as fetch,
            patch("tools.reply_context.INTERVAL", 0),
        ):
            found = self.export(roots, fetch_context=True)
            self.assertEqual(self.export(roots, fetch_context=True), found)
            self.assertEqual(fetch.call_count, 4)
        for row in found.values():
            self.assertEqual(row["article"], article_post()["article"])
            self.assertIn("https://x.com/i/article/42", row["links"])
        data = (self.root / "export/2026-12-14.md").read_text()
        self.assertEqual(data.count("Preview only"), 8)
        self.assertNotIn("radar-text article.text", data)

    def test_articles_share_request_budget_and_producer_exclusions(self):
        self.enable_queue()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO sources VALUES('9','x','9')")
            db.execute("INSERT INTO daily_capture_work VALUES('9','queued')")
        with (
            patch(
                "tools.context_fetch.fetch_status", return_value=(429, None, 3600)
            ) as fetch,
            patch("tools.reply_context.REQUESTS", 1),
        ):
            roots = [
                article_post("9"),
                article_post("8"),
                post("7", "11"),
                article_post("6"),
            ]
            self.export(roots, fetch_context=True)
            self.export(roots, fetch_context=True)
            fetch.assert_called_once()
            self.assertEqual(fetch.call_args.args, ("8",))

    def test_preview_can_itself_reply_quote_and_be_quoted_across_observations(self):
        self.store_row(post("1", "95"))
        self.store_row(post("2", "96", "1"))
        self.store_row({**post("3", "97"), "quote": post("2", "96")})
        self.store_row({**post("4", "98", "1"), "quote": post("3", "97")})
        # A status that left the daily cache remains available from its CAS.
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("DELETE FROM daily_capture_cache")
        result = self.export([{**post("5", "11", "1"), "quote": post("4", "98")}])
        self.assertEqual(set(result), set("12345"))
        self.assertEqual(result["4"]["reply_to"], replay.post_url("1"))
        self.assertEqual(result["4"]["quotes"], replay.post_url("3"))
        self.assertEqual(result["3"]["quotes"], replay.post_url("2"))
        self.assertEqual(result["2"]["reply_to"], replay.post_url("1"))
        self.assertEqual(result["5"]["reply_context"], "inline")

    def test_recursive_scope_uses_shortest_path_and_keeps_both_inbound_edges(self):
        self.store_row(post("4", "75", "3"))
        self.store_row(post("3", "76", "2"))
        self.store_row(post("2", "77", "1"))
        self.store_row(post("1", "78"))
        roots = [post("5", "11", "4"), post("6", "11", "3")]
        result = self.export(roots, context_depth=2)
        self.assertEqual(set(result), set("23456"))
        self.assertEqual(result["4"]["reply_context"], "inline_elsewhere")
        self.assertEqual(result["6"]["reply_context"], "inline")
        self.assertEqual(result["3"]["reply_context"], "inline")
        self.assertEqual(result["2"]["reply_to"], replay.post_url("1"))
        self.assertEqual(set(self.export(roots, context_depth=0)), {"5", "6"})
        self.assertEqual(set(self.export(roots)), set("123456"))

    def test_twenty_hops_do_not_resolve_number_twenty_one(self):
        from tools import reply_context

        for uid in range(1, 22):
            self.store_row(post(str(uid), "77", str(uid - 1) if uid > 1 else None))
        with patch.object(
            reply_context, "lookup", wraps=reply_context.lookup
        ) as lookup:
            result = self.export([post("22", "11", "21")])
            self.assertEqual(lookup.call_count, 20)
        self.assertEqual(set(result), {str(i) for i in range(2, 23)})
        self.assertEqual(result["2"]["reply_to"], replay.post_url("1"))
        self.assertEqual(
            len(self.export([post("22", "11", "21")], context_depth=21)), 22
        )
        for bad in (True, -1, 65):
            with self.assertRaises(ValueError):
                self.export([], context_depth=bad)

    def test_cross_page_quote_reaches_reply_and_pre_watch_pin_without_promoting_it(
        self,
    ):
        self.store_row(dict(post("1", "11"), created_timestamp=1), pin=True)
        pages = []
        for rows in (
            [post("2", "72", "1"), post("9", "99")],
            [{**post("3", "11"), "quote": {"id": "2"}}],
        ):
            raw = json.dumps({"code": 200, "results": rows}).encode()
            sha = replay.digest(raw)
            (self.root / "blobs" / sha).write_bytes(raw)
            pages.append(("11", sha, len(raw), "2026-11-27"))
        out = self.root / "other"
        with patch.object(replay, "read_pages", return_value=(pages, {})):
            replay.run(
                self.db, self.root / "keys", out, compact=True, reply_store=self.store
            )
        self.assertEqual(set(load(out)), set("123"))
        self.assertEqual(
            sum(
                e["rows"]
                for e in json.loads((out / "catalog.json").read_bytes())["days"]
            ),
            1,
        )

    def test_automatic_author_conflict_is_recorded_without_mixing_speakers(self):
        self.store_row(post("2", "77", "1", "another author with longer text"))
        rows = self.export(
            [{**post("3", "11"), "quote": post("2", "22", text="prior")}]
        )
        self.assertEqual(rows["2"]["author"]["id"], "22")
        self.assertEqual(rows["2"]["text"], "prior")
        self.assertNotIn("reply_to", rows["2"])
        self.assertEqual(
            json.loads((self.store / "references.json").read_bytes())["conflicts"],
            {"2": ["22", "77"]},
        )

    def test_public_fetch_caches_verified_bytes_and_expands_local_descendants(self):
        self.enable_queue()
        self.store_row(post("1", "77"))
        remote = {**post("2", "11", "1"), "quote": post("9", "22", "1")}
        raw = json.dumps({"code": 200, "status": remote}).encode()
        roots = [post("3", "11", "2"), post("4", "11", "2")]
        with patch(
            "tools.context_fetch.fetch_status", return_value=(200, raw, 0)
        ) as fetch:
            self.assertEqual(set(self.export(roots)), {"3", "4"})
            self.assertEqual(
                set(self.export(roots, fetch_context=True, context_depth=0)), {"3", "4"}
            )
            fetch.assert_not_called()
            found = self.export(roots, fetch_context=True)
            self.assertEqual(set(found), set("12349"))
            self.assertEqual(found["3"]["reply_context"], "inline")
            self.assertEqual(fetch.call_count, 1)
            self.assertEqual(fetch.call_args.args, ("2",))
            self.assertEqual(self.export(roots), found)
            self.assertEqual(self.export([post("7", "11")]).keys(), {"7"})
            cached = self.store / "ancestors" / replay.digest(raw)
            self.assertEqual(cached.read_bytes(), raw)
            cached.write_bytes(b"x" * len(raw))
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                self.export(roots)

    def test_private_blocked_busy_and_rate_limited_are_not_repeated(self):
        self.enable_queue()
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("INSERT INTO sources VALUES('5','x','5')")
            db.execute("INSERT INTO daily_capture_work VALUES('5','queued')")
        roots = [post("6", "11", "5"), post("7", "11", "4"), post("8", "11", "3")]
        with patch(
            "tools.context_fetch.fetch_status", return_value=(429, None, 3600)
        ) as fetch:
            found = self.export(roots, fetch_context=True)
            self.assertEqual(set(found), set("678"))
            self.assertEqual(self.export(roots, fetch_context=True), found)
            self.assertEqual(fetch.call_count, 1)
            self.assertEqual(fetch.call_args.args, ("4",))
        import time

        now = time.time()
        remote = post("4", "88")
        remote["author"]["protected"] = True
        raw = json.dumps({"code": 200, "tweet": remote}).encode()
        with patch(
            "tools.context_fetch.fetch_status", return_value=(200, raw, 0)
        ) as fetch:
            with patch("tools.reply_context.time.time", return_value=now + 3605):
                self.assertEqual(
                    set(self.export(roots[:2], fetch_context=True)), {"6", "7"}
                )
            with patch("tools.reply_context.time.time", return_value=now + 86400):
                self.assertEqual(
                    set(self.export(roots[:2], fetch_context=True)), {"6", "7"}
                )
            self.assertEqual(fetch.call_count, 1)
            self.assertFalse((self.store / "ancestors").exists())

    def test_preserve_superseded_evidence_without_repeating_an_expanded_preview(self):
        self.store_row(post("2", "77", text="a very different longer body"))
        self.store_row(post("3", "78", text="same and more"))
        found = self.export(
            [
                {**post("4", "11"), "quote": post("2", "77", text="old wording")},
                {**post("5", "11"), "quote": post("3", "78", text="same")},
            ]
        )
        self.assertEqual(found["2"]["observed_variants"]["text"], ["old wording"])
        self.assertNotIn("observed_variants", found["3"])

    def test_cross_page_conflicts_do_not_overwrite_author_or_discard_variants(self):
        first = {**post("30", "11"), "quote": post("20", "71", text="earlier wording")}
        second = {**post("31", "11"), "quote": post("21", "72", text="first speaker")}
        unrelated = [
            post("20", "71", text="newer alternative wording"),
            post("21", "99", "10", text="impostor's much longer quotation"),
        ]
        pages = []
        for data in ([first, second], unrelated):
            raw = json.dumps({"code": 200, "results": data}).encode()
            sha = replay.digest(raw)
            (self.root / "blobs" / sha).write_bytes(raw)
            pages.append(("11", sha, len(raw), "2026-11-27"))
        output = self.root / "compared"
        for name, sequence in (("a", pages), ("b", pages[::-1]), ("b", pages)):
            with patch.object(replay, "read_pages", return_value=(sequence, {})):
                replay.run(
                    self.db,
                    self.root / "keys",
                    output,
                    compact=True,
                    checkpoint=self.root / (name + ".gz"),
                )
            rows = load(output)
            self.assertEqual(rows["21"]["author"]["id"], "72")
            self.assertEqual(rows["21"]["text"], "first speaker")
            self.assertNotIn("reply_to", rows["21"])
            self.assertEqual(rows["20"]["text"], "newer alternative wording")
            self.assertEqual(
                rows["20"]["observed_variants"], {"text": ["earlier wording"]}
            )

    def test_public_lookup_follows_reply_of_quote_then_quote_of_reply_over_runs(self):
        self.enable_queue()
        root = {**post("9", "11"), "quote": post("8", "81")}
        statuses = {
            "8": post("8", "81", "7"),
            "7": {**post("7", "82"), "quote": post("6", "83", "5")},
            "5": post("5", "84"),
            "6": post("6", "83", "5"),
        }
        seen = []

        def fetch(key, **kwargs):
            seen.append(key)
            return 200, json.dumps({"code": 200, "status": statuses[key]}).encode(), 0

        with (
            patch("tools.context_fetch.fetch_status", side_effect=fetch),
            patch("tools.reply_context.INTERVAL", 0),
        ):
            for _ in range(4):
                found = self.export([root], fetch_context=True)
        self.assertEqual(set(found), set("56789"))
        self.assertEqual(seen[:2], ["8", "7"])
        self.assertCountEqual(seen, ["8", "7", "6", "5"])
        self.assertEqual(found["7"]["quotes"], replay.post_url("6"))
        self.assertEqual(found["6"]["reply_to"], replay.post_url("5"))
        self.assertEqual(self.export([root]), found)
