import copy
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from tools.sync_corpus import (
    CONTRACT, MAX_EXPORT, TIMEZONE, catalog_inputs, digest, program_links, read_cli, read_producer,
    reader_export, selected_snapshot,
)
from tools.research import timeline_slice
from tools.post_markdown import SCHEMA, render_day


class CorpusTest(unittest.TestCase):
    def test_compact_search_reads_published_unicode_context_without_local_producer(self):
        day = "2026-12-08"
        post = {"post_id": "123", "post_url": "https://x.com/i/status/123", "author": {},
                "posted_at": None, "text": "正文", "article": {"text": "引用上下文"}}
        args = SimpleNamespace(checkout=Path("unused"), command="search", query="引用上下文", offset=0, limit=1)
        for schema, suffix, data in (
            ("radar-posts-v1", "jsonl", (json.dumps(post, ensure_ascii=False) + "\n").encode()),
            (SCHEMA, "md", render_day(day, [post])),
        ):
            with self.subTest(schema=schema):
                path = f"{day}.{suffix}"
                catalog = {"schema": schema, "timezone": TIMEZONE, "coverage": "partial",
                           "accounts_with_verified_pages": 1, "target_accounts": 1,
                           "days": [{"date": day, "path": path, "rows": 1, "sha256": digest(data)}]}
                with patch("tools.research.read_file", return_value=data) as read:
                    result = timeline_slice(args, "a" * 40, day, catalog)
                    self.assertEqual(result["items"], [post])
                    read.assert_called_once_with(args.checkout, "a" * 40, f"posts/{path}", raw=True)
                with patch("tools.research.read_file", return_value=data + b"\n"):
                    with self.assertRaisesRegex(ValueError, "hash mismatch"):
                        timeline_slice(args, "a" * 40, day, catalog)

    def fixture(self):
        window = "a" * 64
        other = "b" * 64
        manifest = {
            "contract": CONTRACT, "window_id": None, "local_date": "2026-11-27",
            "timezone": TIMEZONE, "utc_start": 1795766400, "utc_end": 1795852800,
            "sop": {"id": "x-daily-briefing-v1", "version": "1.0.0"},
            "windows": [{"window_id": window, "state": "partial", "reason": "unknown_activity_time"}],
        }

        def document(value):
            body = json.dumps({"contract": CONTRACT, **value}, separators=(",", ":"))
            return {"id": digest(body.encode()), "content": body}

        root = document(manifest)
        manifest_id = digest(json.dumps([1, "daily_manifest", root["id"]],
                                        separators=(",", ":")).encode())
        account = document({
            "window_id": window, "pending_activity_count": 2, "published_activity_count": 0,
            "body_complete": False, "admission_complete": False, "collection_complete": False,
            "publication_verified": False,
        })
        body = "Text remains local"
        entry = {
            "activity_id": "1" * 64, "observation_id": "2" * 64, "window_ids": [window],
            "observation": {
                "activity": {"kind": "repost"}, "activity_time": {"certainty": "unknown"},
                "source_time": {"certainty": "instant", "timestamp": {"seconds": 100}},
                "retrieved_at": 200,
            },
            "sources": [{
                "source_id": "3" * 64, "revision_id": "4" * 64, "role": "root",
                "capture_status": "complete", "missing_reason": None,
                "text_sha256": digest(body.encode()),
                "original_urls": ["https://x.com/public/status/12345?s=secret", "https://private.example/a"],
            }],
            "disposition": "partial", "context_omissions": [{}],
        }
        invisible = {**entry, "activity_id": "5" * 64, "window_ids": [other]}
        export = {"manifest": manifest, "manifest_id": manifest_id, "contract": CONTRACT,
                  "documents": [root, account, document({"entries": [entry, invisible]})],
                  "sources": {"4" * 64: {"body": body, "metadata": {}}}}
        return export, manifest_id, "2026-11-27", {window: "partial"}.keys()

    def test_scope_revision_and_unknown_repost_time(self):
        summary, entries = selected_snapshot(*self.fixture())
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["activity_time"], {"certainty": "unknown"})
        self.assertEqual(entries[0]["source_time"]["timestamp"], 100)
        self.assertEqual(summary["coverage"]["pending_activity_count"], 2)
        self.assertEqual(entries[0]["sources"][0]["urls"], ["https://x.com/i/status/12345"])
        self.assertNotIn("Text remains local", json.dumps(entries))
        self.assertEqual(selected_snapshot(*self.fixture()), (summary, entries))

    def test_rejects_changed_root_or_body(self):
        args = self.fixture()
        wrong = (copy.deepcopy(args[0]), *args[1:])
        wrong[0]["documents"][0]["content"] += " "
        with self.assertRaisesRegex(ValueError, "document digest"):
            selected_snapshot(*wrong)
        wrong = (copy.deepcopy(args[0]), *args[1:])
        wrong[0]["sources"]["4" * 64]["body"] += " changed"
        with self.assertRaisesRegex(ValueError, "body digest"):
            selected_snapshot(*wrong)

    def test_cli_cannot_publish_failed_or_oversized_output(self):
        command = [sys.executable, "-c"]
        self.assertEqual(read_cli(command, "print(' {} ')", raw=True), b" {} \n")
        with self.assertRaises(subprocess.CalledProcessError):
            read_cli(command, "print('{}'); raise SystemExit(1)")
        with patch("tools.sync_corpus.MAX_EXPORT", 12):
            with self.assertRaisesRegex(ValueError, "byte budget"):
                read_cli(command, "print(' ' * 1000)")

    def test_producer_recovers_from_one_failed_read(self):
        expected = {"windows": []}
        failed = subprocess.CalledProcessError(1, ["daily-status"])
        with patch("tools.sync_corpus.read_cli", side_effect=[failed, expected]) as calls:
            with patch("tools.sync_corpus.time.sleep"):
                self.assertEqual(read_producer(["bot"], "daily-status"), expected)
        self.assertEqual(calls.call_count, 2)

    def test_reader_export_raises_only_the_default_bound_in_a_private_copy(self):
        with TemporaryDirectory() as tmp:
            config = Path(tmp) / "config.toml"
            original = 'state_dir = "."\n[reader] # reader settings\nenabled = true\n'
            config.write_text(original)
            paths = []

            def inspect(prefix, *command, raw):
                path = Path(prefix[2])
                paths.append(path)
                self.assertEqual(command, ("reader-export", "head"))
                self.assertTrue(raw)
                parsed = tomllib.loads(path.read_text())
                if path != config:
                    self.assertEqual(path.stat().st_mode & 0o777, 0o600)
                return parsed

            with patch("tools.sync_corpus.read_producer", side_effect=inspect):
                self.assertEqual(reader_export("bot", config, "head", raw=True),
                                 {"state_dir": ".", "reader": {"enabled": True, "export_bytes": MAX_EXPORT}})
                self.assertFalse(paths[0].exists())
                self.assertEqual(config.read_text(), original)
                config.write_text(original + "export_bytes = 100000000\n")
                self.assertEqual(reader_export("bot", config, "head", raw=True)["reader"]["export_bytes"],
                                 100_000_000)
                self.assertEqual(paths[-1], config)

    def test_catalog_inputs_match_scope_and_closed_day_state(self):
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "archive.sqlite"
            db = sqlite3.connect(archive)
            db.execute("CREATE TABLE daily_windows (id,local_date,state,utc_start,utc_end,timezone,manifest)")
            allow = '{"watch":{"key":"approved"}}'
            db.executemany("INSERT INTO daily_windows VALUES(?,?,?,?,?,?,?)", [
                ("1" * 64, "2026-11-27", "open_current_day", 10, 20, TIMEZONE, allow),
                ("2" * 64, "2026-11-28", "open_current_day", 20, 30, TIMEZONE, allow),
                ("3" * 64, "2026-11-27", "partial", 10, 20, "UTC", allow),
                ("4" * 64, "2026-11-27", "partial", 10, 20, TIMEZONE, '{"watch":{"key":"other"}}'),
            ])
            db.execute("CREATE TABLE reader_heads (window_id,local_date,timezone,manifest_id)")
            db.executemany("INSERT INTO reader_heads VALUES(?,?,?,?)", [
                (None, "2026-11-27", TIMEZONE, "5" * 64),
                ("1" * 64, "2026-11-27", TIMEZONE, "6" * 64),
                (None, "2026-11-27", "UTC", "7" * 64),
            ])
            db.commit()
            db.close()
            windows, heads = catalog_inputs(archive, ["2026-11-27", "2026-11-28"], ["approved"], 22)
            self.assertEqual(windows, {"2026-11-27": {"1" * 64: "planned"},
                                       "2026-11-28": {"2" * 64: "open_current_day"}})
            self.assertEqual(heads, {"2026-11-27": "5" * 64})

    def test_program_links_keep_stable_ids_and_unknown_availability(self):
        links = program_links("""
            https://youtu.be/ABCDEFGHIJK?t=9
            https://www.youtube.com/watch?v=ABCDEFGHIJK&utm_source=post
            https://www.youtube.com/live/ZYXWVUTSRQP
            https://www.youtube.com/shorts/LMNOPQRSTUV
            https://podcasts.apple.com/us/podcast/example/id1234?i=9876
            https://user@www.youtube.com/watch?v=KKKKKKKKKKK
            https://www.youtube.com/channel/ABCDEFGHIJK
        """)
        self.assertEqual(len(links), 4)
        self.assertTrue(all(row["availability"] == "unverified" for row in links))
        self.assertEqual({row["kind"] for row in links}, {"clip", "livestream", "episode", "video"})
        self.assertEqual(links[0]["url"], "https://podcasts.apple.com/us/podcast/id1234?i=9876")


if __name__ == "__main__":
    unittest.main()
