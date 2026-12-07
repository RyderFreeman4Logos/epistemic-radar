import copy
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from tools.sync_corpus import CONTRACT, TIMEZONE, digest, read_cli, selected_snapshot


class CorpusTest(unittest.TestCase):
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
        with self.assertRaises(subprocess.CalledProcessError):
            read_cli(command, "print('{}'); raise SystemExit(1)")
        with patch("tools.sync_corpus.MAX_EXPORT", 12):
            with self.assertRaisesRegex(ValueError, "byte budget"):
                read_cli(command, "print(' ' * 1000)")


if __name__ == "__main__":
    unittest.main()
