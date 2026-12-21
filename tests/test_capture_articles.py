"""Synthetic queue, retries and public/private publication boundaries."""

import unittest
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import capture_articles as worker

URL = "https://fixture.synthetic/report"
TITLE = "本月报告 [test](https://malformed.synthetic/)"
TEXT = "Unpublished detail only for private archival. " * 8


class WorkerTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.archive = self.base / "private"
        self.db = worker.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("INSERT INTO pages(url,host) VALUES(?,?)", (URL, "fixture.synthetic"))
        self.link(URL, "123")

    def link(self, url, post):
        self.db.execute("INSERT INTO refs VALUES(?,?,?,?)", ("2030-01-02.md", post, url, url))

    def test_card_and_commit_manifest_are_separate(self):
        self.link(URL, "456")
        pair = "e" * 64
        worker.store(self.db, self.archive, URL, TITLE, "A short excerpt", TEXT, pair)
        self.assertEqual(worker.schedule(self.db, 0), [])
        path = worker.filename(TITLE, URL)
        full = self.archive / path
        public = self.base / "public"
        self.assertEqual(worker.render(self.db, public), 1)
        self.assertIn(TEXT.strip(), full.read_text())
        for file in public.rglob("*.md"):
            self.assertNotIn("Unpublished detail", file.read_text())
        card = (public / path).read_text()
        self.assertIn("A short excerpt", card)
        self.assertNotIn("[test](", card)
        for post in ("123", "456"):
            self.assertEqual(card.count("/status/" + post), 1)
        for lang in ("en", "zh"):
            self.assertIn(f"{pair}/{lang}.md", card)
        manifest = self.base / "manifest"
        worker.pending(self.db, self.archive, manifest)
        self.assertEqual(manifest.read_bytes(), f"private/{path}\0".encode())
        full.write_text("Changed outside the worker")
        with self.assertRaises(ValueError):
            worker.pending(self.db, self.archive, manifest)
        with self.assertRaises(ValueError):
            worker.store(self.db, self.archive, URL, TITLE, "", TEXT)
        self.assertEqual(full.read_text(), "Changed outside the worker")
        self.db.execute("DELETE FROM refs")
        empty = self.base / "new"
        self.assertEqual(worker.render(self.db, empty), 0)
        self.assertEqual(list(empty.rglob("*.md")), [empty / "README.md"])
        self.assertIn("0 篇", (empty / "README.md").read_text())

    def test_store_rejects_symlink(self):
        self.archive.mkdir()
        (self.archive / "fixture.synthetic").symlink_to(self.base)
        with self.assertRaises(ValueError):
            worker.store(self.db, self.archive, URL, TITLE, "", TEXT)

    @unittest.skipUnless(find_spec("urllib3") and find_spec("lxml"), "article environment required")
    @patch("tools.capture_articles.signal")
    @patch("tools.capture_articles.time.time", return_value=200)
    @patch("tools.capture_articles.download")
    def test_backoff_blocks_entire_host_until_retry_after(self, download, now, signals):
        self.db.execute("INSERT INTO pages(url,host) VALUES(?,?)", (URL + "2", "fixture.synthetic"))
        self.link(URL + "2", "123")

        def refused(url, reserve):
            reserve("fixture.synthetic")
            raise worker.Refused("http-429", 7200)
        download.side_effect = refused
        self.assertEqual(worker.capture(self.db, self.archive), {"http-429": 1})
        self.assertEqual(download.call_count, 1)
        self.assertEqual(worker.schedule(self.db, 7399), [])
        self.assertEqual(len(worker.schedule(self.db, 7400)), 1)
        self.assertEqual(worker.render(self.db, self.base / "public"), 0)
        self.db.execute("DELETE FROM refs WHERE url<>?", (URL,))
        self.assertEqual(worker.schedule(self.db, 7400), [(URL, 1)])

    @unittest.skipUnless(find_spec("urllib3") and find_spec("lxml"), "article environment required")
    @patch("tools.capture_articles.signal")
    @patch("tools.capture_articles.download")
    def test_conflicting_archive_does_not_block_next_site(self, download, signals):
        other = "https://other.synthetic/report"
        self.db.execute("INSERT INTO pages(url,host) VALUES(?,?)", (other, "other.synthetic"))
        self.link(other, "456")
        title = "Automata"
        path = self.archive / worker.filename(title, URL)
        path.parent.mkdir(parents=True)
        path.write_text("historical")
        download.side_effect = lambda url, reserve: (url, "text/plain", (title + "\n" + TEXT).encode())
        self.assertEqual(worker.capture(self.db, self.archive), {"saved": 1, "archive-conflict": 1})
        self.assertEqual(path.read_text(), "historical")

    @unittest.skipUnless(find_spec("urllib3") and find_spec("lxml"), "article environment required")
    @patch("tools.capture_articles.signal")
    @patch("tools.capture_articles.time.time", return_value=200)
    @patch("tools.capture_articles.download")
    def test_redirect_cannot_lock_out_resolver(self, download, now, signals):
        def unavailable(url, reserve):
            reserve("fixture.synthetic")
            reserve("second.synthetic")
            raise worker.Refused("http-429", 10**17)

        download.side_effect = unavailable
        worker.capture(self.db, self.archive)
        cooldown = dict(self.db.execute("SELECT host,until FROM cooldown"))
        self.assertEqual(cooldown["fixture.synthetic"], 260)
        self.assertEqual(cooldown["second.synthetic"], 200 + 7 * 86400)
        self.assertEqual(worker.schedule(self.db, 200 + 7 * 86400), [(URL, 1)])
