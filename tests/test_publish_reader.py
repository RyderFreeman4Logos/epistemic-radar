"""Local Git objects and synthetic captures only. No public or private corpus needed."""

import io
import json
import unittest
from contextlib import chdir, redirect_stdout
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import publish_reader as reader
from tools.manual_captures import compile_capture, indexes
from tools.publish_captures import URL, blob, git

KEY = "a" * 32
THREAD = (
    "### T1 @first (First)\r\n\r\n- ID: `1`\r\n\r\nA 🐟\r\n\r\n"
    "> #### Q1 @other (Other)\r\n>\r\n> - ID: `2`\r\n>\r\n> Quote\r\n"
).encode()


class ReaderTest(unittest.TestCase):
    def setUp(self):
        self.state = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.manual = self.state / "manual"
        self.manual.mkdir(mode=0o700)
        repo = self.state / "publish"
        repo.mkdir()
        self.enterContext(chdir(repo))
        git("init", "-q")
        git("config", "core.autocrlf", "true")
        git("remote", "add", "origin", URL)
        self.assets = {"tools/reader/" + name: (name + "\r\n").encode() for name in reader.ASSETS}
        self.source = dict(self.assets)
        records = {}
        for key, host, data in [
            (KEY, "example.org", THREAD),
            ("a" * 64, "x.com", b"inline\n"),
            ("b" * 32, "twitter.com", b"legacy"),
            ("b" * 64, "mobile.x.com", b"mobile"),
            ("c" * 32, "example.org", b"unrelated"),
        ]:
            base = self.state / key
            base.mkdir()
            (base / "article.md").write_bytes(data)
            (base / "summary.md").write_bytes(b"excluded summary")
            (base / "image.png").write_bytes(b"excluded asset")
            records[key] = compile_capture(key, base, self.source.__setitem__, origin=f"https://{host}/url")
        for name, lines in indexes(records):
            self.source[name] = ("\n".join(lines) + "\n").encode()
        self.source["captures/x.com/unused.md"] = b"excluded"
        self.source["tools/reader/private.txt"] = b"excluded"

    def snapshot(self):
        site = self.state / "src" / "site"
        for name, data in self.source.items():
            target = site / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        return reader.write_tree(site, {name: blob(data) for name, data in self.source.items()})

    def test_git_only_exact_bytes_and_allowlist(self):
        revision = self.snapshot()
        Path("tools/reader").mkdir(parents=True)
        Path("tools/reader/index.html").write_bytes(b"working tree ignored")
        site = self.state / "out" / "site"
        site.parent.mkdir()
        files = reader.build(revision, site)
        expected = {KEY: THREAD, "a" * 64: b"inline\n", "b" * 32: b"legacy", "b" * 64: b"mobile"}
        self.assertEqual(set(files), {
            *reader.ASSETS, ".nojekyll", reader.BUILD, "catalog.tsv",
            "captures/lookup-aa.tsv", "captures/lookup-bb.tsv", *(f"threads/{k}.md" for k in expected),
        })
        published = reader.write_tree(site, files)
        for name in reader.ASSETS:
            self.assertEqual(git("cat-file", "blob", f"{published}:{name}"), self.assets["tools/reader/" + name])
        catalog = (site / "catalog.tsv").read_bytes()
        self.assertEqual(catalog, b"".join(f.read_bytes() for f in sorted((site / "captures").glob("*.tsv"))))
        rows = [line.split("\t") for line in catalog.decode().splitlines()]
        self.assertEqual([key for key, _, _ in rows], sorted(expected))
        for key, path, digest in rows:
            self.assertIn(path, self.source)
            self.assertEqual(digest, sha256(expected[key]).hexdigest())
            self.assertEqual(git("cat-file", "blob", f"{published}:threads/{key}.md"), expected[key])
        self.assertEqual((site / reader.BUILD).read_bytes(), reader.marker(reader.site_files(published)))

    def test_corrupted_body_aborts(self):
        body = next(name for name in self.source if name.startswith("captures/_tweets/"))
        self.source[body] += b"changed"
        with self.assertRaisesRegex(ValueError, "tweet digest mismatch"):
            reader.build(self.snapshot(), self.state / "site")

    def test_pending_retries_without_rebuild_then_skips_until_receipt_changes(self):
        revision = self.snapshot()
        site = self.state / "out" / "site"
        site.parent.mkdir()
        published = reader.write_tree(site, reader.build(revision, site))
        ready = self.manual / "pages-ready" / KEY
        with patch.object(reader, "git", side_effect=lambda *a, **kw: b"code" if a[0] == "ls-tree" else git(*a, **kw)), \
                patch.object(reader, "project", return_value=published) as project, \
                patch.object(reader, "remote_head", return_value=published) as remote, \
                patch.object(reader, "live", side_effect=[False, True, True]), redirect_stdout(io.StringIO()):
            reader.publish(self.state)
            self.assertFalse(ready.exists())
            reader.publish(self.state)
            self.assertEqual(ready.read_text(), sha256(THREAD).hexdigest() + "\n")
            self.assertEqual(ready.stat().st_mode & 0o777, 0o600)
            self.assertTrue(json.loads((self.manual / "reader.json").read_bytes())["ready"])
            reader.publish(self.state)
            self.assertEqual(project.call_count, 1)
            self.assertEqual(remote.call_count, 2)
            (self.manual / "receipts.jsonl").write_bytes(b"{}\n")
            reader.publish(self.state)
            self.assertEqual(project.call_count, 2)

    def test_existing_branch_must_belong_to_reader_and_preserve_threads(self):
        old = {"threads/one.md": blob(b"original")}
        with patch.object(reader.subprocess, "check_output", return_value=(reader.REPO + "/PUBLIC/main").encode()), \
                patch.object(reader, "git", return_value=b"source") as command, \
                patch.object(reader, "remote_head", return_value="previous"), \
                patch.object(reader, "build", return_value={}) as build, \
                patch.object(reader, "site_files", return_value=old):
            with self.assertRaisesRegex(ValueError, "unrelated"):
                reader.project(self.manual)
            old[reader.BUILD] = blob(reader.marker(old))
            with self.assertRaisesRegex(ValueError, "changed or missing"):
                reader.project(self.manual)
            build.return_value = old.copy()
            self.assertEqual(reader.project(self.manual), "previous")
            self.assertEqual({call.args[0] for call in command.call_args_list}, {"fetch", "rev-parse"})

    def test_live_marker_requires_an_exact_match(self):
        expected = reader.marker({"index.html": blob(b"new")})
        with patch.object(reader, "git", return_value=expected), patch.object(reader, "urlopen") as request:
            response = request.return_value.__enter__.return_value
            response.geturl.return_value = reader.LIVE + "?rev=abc"
            response.read.side_effect = [reader.marker({}), expected + b"x", expected]
            self.assertFalse(reader.live("abc"))
            self.assertFalse(reader.live("abc"))
            self.assertTrue(reader.live("abc"))

    def test_refuses_unexpected_push_url(self):
        git("remote", "set-url", "--push", "origin", "https://example.org/wrong")
        with patch.object(reader, "git", side_effect=lambda *a: b"code" if a[0] == "ls-tree" else git(*a)), \
                patch.object(reader, "project") as project, self.assertRaisesRegex(ValueError, "unexpected checkout"):
            reader.publish(self.state)
        project.assert_not_called()
