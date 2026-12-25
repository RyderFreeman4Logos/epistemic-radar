import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools.publication_receipt import record


SHA = "a" * 40


class PublicationReceiptTest(unittest.TestCase):
    def setUp(self):
        self.path = Path(self.enterContext(TemporaryDirectory())) / "publication.json"
        self.now = self.enterContext(patch("tools.publication_receipt.time.time", return_value=1000))
        self.api = self.enterContext(patch("tools.publication_receipt.subprocess.run"))
        self.api.side_effect = self.confirm

    def confirm(self, command, **options):
        self.assertTrue(options["check"] and options["capture_output"])
        fields = dict(s.split("=", 1) for s in command if "=" in s)
        self.assertEqual(fields["state"], "success")
        self.assertEqual(fields["context"], "radar/publication")
        return subprocess.CompletedProcess(command, 0, json.dumps(fields).encode())

    def read(self):
        return json.loads(self.path.read_bytes())

    def test_quiet_runs_refresh_local_evidence_and_rate_limit_only_the_same_revision(self):
        record(self.path, SHA, 970, 990)
        self.now.return_value = 1899
        record(self.path, SHA, 1890, 0)
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(self.read(), dict(sha=SHA, export=1890, push=990,
                                           remote_verified=1899, reported=1000))
        self.now.return_value = 1900
        record(self.path, SHA, 1895, 0)
        self.assertEqual(self.api.call_count, 2)
        self.assertIn("description=export=1895 push=990 verified=1900", self.api.call_args.args[0])
        record(self.path, "b" * 40, 1899, 0)
        self.assertEqual(self.api.call_count, 3)
        command = self.api.call_args.args[0]
        self.assertIn("repos/RyderFreeman4Logos/epistemic-radar/statuses/" + "b" * 40, command)
        self.assertIn("description=export=1899 push=unknown verified=1900", command)
        self.assertEqual(self.read()["push"], "unknown")

    def test_invalid_local_receipt_is_replaced_without_inventing_a_push(self):
        self.path.write_bytes(b'{"sha":')
        record(self.path, SHA, 970, 0)
        self.assertEqual(self.read(), dict(sha=SHA, export=970, push="unknown",
                                           remote_verified=1000, reported=1000))

    def test_failed_status_preserves_push_and_retries_without_waiting(self):
        self.api.side_effect = subprocess.CalledProcessError(1, "gh")
        with self.assertRaises(subprocess.CalledProcessError):
            record(self.path, SHA, 970, 990)
        self.assertEqual(self.read(), dict(sha=SHA, export=970, push=990,
                                           remote_verified=1000, reported=None))
        self.api.side_effect = self.confirm
        self.now.return_value = 1001
        record(self.path, SHA, 1001, 0)
        self.assertEqual(self.read()["reported"], 1001)
        self.assertEqual(self.read()["push"], 990)
        self.now.return_value = 1901
        self.api.side_effect = None
        self.api.return_value.stdout = b'{"state":"success"}'
        with self.assertRaises(ValueError):
            record(self.path, SHA, 1900, 0)
        self.assertEqual(self.read()["reported"], 1001)
        self.assertEqual(self.read()["remote_verified"], 1901)
