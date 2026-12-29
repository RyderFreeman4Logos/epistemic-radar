"""Exercise the private queue to public archive boundary with synthetic files."""

import os
import unittest
from contextlib import redirect_stdout
from hashlib import md5, sha256
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import manual_captures as archive
from tools.publish_captures import render

URL = "https://x.com/author/status/42"
THREAD = (
    "### T1 @author (Author)\n\n- ID: `42`\n- URL: " + URL + "\n\nFirst post\n\n"
    "> **Quoted reply chain (quote depth 1/3): @other/43**\n>\n"
    "> #### Q1 @other (Other)\n>\n> - ID: `43`\n>\n> A quoted post 🐟\n>\n"
    ">> **Linked reply chain (quote depth 2/3): @third/44**\n>>\n"
    ">> #### L1 @third (Third)\n>>\n>> - ID: `44`\n>>\n>> Linked body\n"
).replace("\n", "\r\n").encode()


class ManualCapturesTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.items = self.root / "items"
        self.origins = self.root / "origins"
        self.origins.mkdir(mode=0o700)
        self.scratch = self.root / "public"
        self.records = {}

    def submit(self, files, url=URL):
        key = md5(url.encode()).hexdigest()
        for name, data in files.items():
            path = self.items / key / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        (self.origins / key).write_text(url + "\n")
        return key

    def cli(self, *args):
        output = StringIO()
        with patch.object(archive, "__file__", str(self.scratch / "tools/manual_captures.py")), \
                patch("sys.argv", ["manual_captures", *args]), redirect_stdout(output):
            archive.main()
        return output.getvalue().splitlines()

    def read(self, name):
        return (self.scratch / name).read_bytes()

    def test_bundle_and_single_article_share_nested_posts_and_restore_exact_bytes(self):
        files = {
            "article.md": THREAD,
            "summary.md": "摘要\n\n---\n\nhttps://x.com/other/status/45\n".encode(),
            "article_zh.md": "译文\n![图](images/figure.png)".encode(),
            "images/figure.png": b"\x89PNG\r\n\x1a\n\x00",
        }
        bundle = self.submit(files)
        single = self.submit({"article.md": THREAD}, "https://x.com/other/status/43")
        changes, accepted, failed = render(self.items, [bundle, single], self.records, {}, self.scratch)
        self.assertEqual(failed, {})
        self.assertCountEqual(accepted, [bundle, single])
        bodies = {name for name in changes if name.startswith("captures/_tweets/")}
        self.assertEqual(len(bodies), 3)
        for key in (bundle, single):
            self.assertEqual(set(self.records[key]["bodies"]), bodies)
        record = self.records[bundle]
        self.assertEqual(dict(archive.unpack_capture(record, self.read)), files)
        self.assertIn("context\t" + record["path"], self.cli("find", "45"))
        self.cli("restore", bundle[:16], str(self.root / "restored"))
        self.cli("restore", single, str(self.root / "single"))
        self.assertEqual((self.root / "single/article.md").read_bytes(), THREAD)
        self.assertEqual(archive.load_files(self.root / "restored"), files)
        (self.scratch / next(iter(bodies))).write_bytes(b"changed")
        with self.assertRaises(ValueError):
            dict(archive.unpack_capture(record, self.read))

    def test_find_shared_url_returns_context_and_body(self):
        key = self.submit({"article.md": THREAD})
        _, accepted, failed = render(self.items, [key], self.records, {}, self.scratch)
        self.assertEqual((accepted, failed), ([key], {}))
        record = self.records[key]
        body = next(name for name in record["bodies"] if "/42--" in name)
        self.assertCountEqual(self.cli("find", URL + "?s=20"), [
            "context\t" + record["path"], "body\t" + body,
        ])

    def test_replay_cannot_succeed_with_a_missing_tweet(self):
        key = self.submit({"article.md": THREAD})
        previous, accepted, failed = render(self.items, [key], self.records, {}, self.scratch)
        self.assertEqual((accepted, failed), ([key], {}))
        body = self.records[key]["bodies"][0]
        expected = previous.pop(body)
        retry = self.root / "retry"
        changes, accepted, failed = render(self.items, [key], self.records, previous, retry)
        self.assertEqual((accepted, failed), ([key], {}))
        self.assertEqual(changes, {body: expected})
        self.assertEqual((retry / body).read_bytes(), self.read(body))

    def test_missing_or_private_origin_cannot_be_authorized_by_article_text(self):
        files = {"article.md": b"Source: https://x.com/author/status/42\n\nPublic-looking text"}
        missing = self.submit(files)
        (self.origins / missing).unlink()
        private = self.submit(files, "https://example.org/article?token=synthetic")
        changes, accepted, failed = render(self.items, [missing, private], self.records, {}, self.scratch)
        self.assertCountEqual(failed, [missing, private])
        self.assertEqual((changes, accepted, self.records), ({}, [], {}))

    def test_public_copy_masks_sensitive_query_without_changing_private_files(self):
        raw = b"[link](https://example.org/page?id=1&token=synthetic)"
        key = self.submit({"article.md": raw})
        changes, accepted, failed = render(self.items, [key], self.records, {}, self.scratch)
        self.assertEqual((accepted, failed), ([key], {}))
        self.assertEqual((self.items / key / "article.md").read_bytes(), raw)
        self.assertFalse(any(b"synthetic" in self.read(path) for path in changes))
        restored = dict(archive.unpack_capture(self.records[key], self.read))
        self.assertEqual(restored, {"article.md": raw.replace(b"synthetic", b"REDACTED")})

    def test_public_copy_removes_assignments_and_private_chat_links(self):
        text = b'TEST_API_KEY="0123456789abcdefghijklmn"\nhttps://chatgpt.com/c/private-entry\n'
        public = archive.public_files({"article.md": text})["article.md"]
        self.assertNotIn(b"012345", public)
        self.assertNotIn(b"private-entry", public)

    def test_upload_requires_opt_in(self):
        key = sha256(THREAD).hexdigest()
        (self.items / key).mkdir(parents=True)
        (self.items / key / "article.md").write_bytes(THREAD)
        with patch.dict(os.environ):
            os.environ.pop("RADAR_CAPTURE_UPLOADS", None)
            changes, accepted, failed = render(self.items, [key], self.records, {}, self.scratch)
            self.assertIn(key, failed)
            self.assertEqual((changes, accepted, self.records), ({}, [], {}))
            os.environ["RADAR_CAPTURE_UPLOADS"] = "1"
            _, accepted, failed = render(self.items, [key], self.records, {}, self.scratch)
            self.assertEqual((accepted, failed), ([key], {}))

    def test_legacy_approval_is_bound_to_exact_files(self):
        files = {"article.md": b"Archive with no source line"}
        key = self.submit(files)
        (self.origins / key).unlink()
        approved = {key: {name: sha256(raw).hexdigest() for name, raw in files.items()}}
        _, accepted, failed = render(self.items, [key], {}, {}, self.scratch, approved)
        self.assertEqual((accepted, failed), ([key], {}))
        (self.items / key / "extra.txt").write_bytes(b"outside the approved snapshot")
        changes, accepted, failed = render(self.items, [key], {}, {}, self.root / "retry", approved)
        self.assertIn(key, failed)
        self.assertEqual((changes, accepted), ({}, []))

    def test_invalid_key_is_rejected_before_emitting_anything(self):
        key = self.submit({"article.md": THREAD})
        with self.assertRaises(ValueError):
            archive.compile_capture("../" + key, self.items / key, self.fail)
