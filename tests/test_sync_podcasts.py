import hashlib
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools.sync_podcasts import write


class SyncTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.output = self.root / "podcasts"
        self.manifest = self.root / "manifest"
        self.cache = self.root / "cache"
        self.en = b"# Episode\r\n\r\nHello!\r\n"
        self.zh = "中文。".encode()
        self.same = ("episode", "zh-zh", self.zh, "另一份".encode())

    def publish(self, rows, history=None):
        write(self.output, self.manifest, rows, self.cache, history)
        for line in self.manifest.read_text().splitlines():
            sha, path = line.split("  ")
            self.assertEqual(
                sha, hashlib.sha256((self.root / path).read_bytes()).hexdigest()
            )

    def test_raw_bytes_repeat_and_history_retention(self):
        rows = [
            ("Test [a]\n title", "en-zh", self.en, self.zh),
            ("中文", "zh-en", self.zh, self.en),
        ]
        self.publish(rows)
        first = self.manifest.read_bytes()
        self.publish(rows)
        self.assertEqual(first, self.manifest.read_bytes())
        self.assertEqual(len(first.splitlines()), 5)
        for file in self.output.glob("*/*.md"):
            self.assertEqual(
                file.read_bytes(), self.en if file.name == "en.md" else self.zh
            )
        history = self.output.rename(self.root / "published")
        self.publish([], history)
        self.assertEqual(
            (history / "README.md").read_bytes(),
            (self.output / "README.md").read_bytes(),
        )

    @patch("tools.sync_podcasts.subprocess.run")
    def test_supplement_once_and_keep_both_originals(self, run):
        def translate(args, **kwargs):
            self.assertEqual(args[:2], ["hymt", "translate-doc"])
            self.assertEqual(args[-1].read_bytes(), self.zh)
            args[-2].write_bytes(self.en)

        run.side_effect = translate
        self.publish([self.same])
        self.publish([self.same])
        self.assertEqual(
            {p.read_bytes() for p in self.output.glob("*/*.md")},
            {self.en, self.zh, self.same[3]},
        )
        history = self.output.rename(self.root / "published")
        self.cache = self.root / "empty"
        self.publish([self.same], history)
        run.assert_called_once()

    @patch(
        "tools.sync_podcasts.subprocess.run",
        side_effect=subprocess.TimeoutExpired("hymt", 5),
    )
    def test_unpublished_files_never_used_as_history(self, run):
        key = hashlib.sha256(
            hashlib.sha256(self.zh).digest() + self.same[3]
        ).hexdigest()
        (self.output / key).mkdir(parents=True)
        (self.output / key / "en.md").write_text("local")
        (self.output / "README.md").write_text(f"- private ({key}/en.md)")
        self.publish([self.same, ("second", "en-zh", self.en, self.zh)])
        self.assertNotIn("private", (self.output / "README.md").read_text())
        self.assertNotIn(key, self.manifest.read_text())
        self.assertEqual(len(self.manifest.read_text().splitlines()), 3)
        run.assert_called_once()
