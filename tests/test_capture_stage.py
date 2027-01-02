"""Exercise capture publication against local Git trees without touching a real checkout."""

import os
import unittest
from contextlib import chdir
from hashlib import md5
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools.manual_captures import unpack_capture
from tools.publish_captures import git, manifest, render, stage, tree


class CaptureStageTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory())).resolve()
        self.enterContext(patch.dict(os.environ, {
            "PATH": os.environ["PATH"], "HOME": str(self.root), "TMPDIR": str(self.root),
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_ALLOW_PROTOCOL": "",
        }, clear=True))
        repo = self.root / "repository"
        repo.mkdir(mode=0o700)
        self.enterContext(chdir(repo))
        git("init", "--quiet", "--initial-branch=main", "--object-format=sha1")
        Path("timeline.md").write_bytes(b"existing timeline")
        git("add", "timeline.md")
        self.base = git("write-tree").decode().strip()
        self.items = self.root / "items"
        (self.root / "origins").mkdir(mode=0o700)

    def submit(self, title):
        url = "https://example.org/" + title
        key = md5(url.encode()).hexdigest()
        (self.items / key).mkdir(parents=True)
        (self.items / key / "article.md").write_text(f"# {title}\n\nSynthetic article\n")
        (self.root / "origins" / key).write_text(url + "\n")
        return key

    def publish_tree(self, base, keys, *, repair=False):
        previous = tree(base)
        records = manifest(previous)
        with TemporaryDirectory(dir=self.root) as directory:
            scratch = Path(directory)
            changes, accepted, failed = render(self.items, keys, records, previous, scratch, repair=repair)
            self.assertEqual(failed, {})
            self.assertCountEqual(accepted, keys)
            result = stage(scratch, base, previous, changes)
        self.assertEqual(manifest(tree(result)), records)
        return result, changes

    def test_staging_keeps_unrelated_index_and_working_tree_out_of_publication(self):
        Path("timeline.md").write_bytes(b"staged timeline")
        Path("draft.txt").write_bytes(b"private draft")
        git("add", "timeline.md", "draft.txt")
        Path("timeline.md").write_bytes(b"unstaged timeline")
        local_index = git("ls-files", "--stage", "-z")

        result, _ = self.publish_tree(self.base, [self.submit("First")])

        self.assertEqual(git("show", result + ":timeline.md"), b"existing timeline")
        self.assertEqual(git("ls-tree", result, "--", "draft.txt"), b"")
        self.assertEqual(git("ls-files", "--stage", "-z"), local_index)
        self.assertEqual(Path("timeline.md").read_bytes(), b"unstaged timeline")
        self.assertEqual(Path("draft.txt").read_bytes(), b"private draft")
        self.assertFalse(Path("captures").exists())

    def test_site_index_retains_old_article_and_replay_is_a_noop(self):
        first = self.submit("First")
        initial, _ = self.publish_tree(self.base, [first])
        original = manifest(tree(initial))[first]
        second = self.submit("Second")
        updated, changes = self.publish_tree(initial, [second])

        site = "captures/example.org/README.md"
        self.assertIn(site, changes)
        self.assertNotIn(original["path"], changes)
        self.assertEqual(tree(updated)[original["path"]], tree(initial)[original["path"]])
        records = manifest(tree(updated))
        self.assertEqual(set(records), {first, second})
        self.assertEqual(records[first], original)
        index = git("show", updated + ":" + site).decode()
        for record in records.values():
            self.assertEqual(index.count(f"({Path(record['path']).name})"), 1)

        replay, changes = self.publish_tree(updated, [second, first])
        self.assertEqual(changes, {})
        self.assertEqual(replay, updated)

    def test_manifest_rejects_index_pointing_to_absent_article(self):
        key = self.submit("First")
        result, _ = self.publish_tree(self.base, [key])
        previous = tree(result)
        del previous[manifest(previous)[key]["path"]]
        with self.assertRaises(ValueError):
            manifest(previous)

    def test_explicit_missing_summary_preserves_url_and_body_on_native_replay(self):
        key = self.submit("First")
        base, _ = self.publish_tree(self.base, [key])
        original = manifest(tree(base))[key]
        path = original["path"]
        article = (self.items / key / "article.md").read_bytes()
        folder = self.root / "summary-repairs" / key
        folder.parent.mkdir(mode=0o700)
        folder.mkdir(mode=0o700)
        (folder / "Better-title.md").write_bytes(article)
        summary = b"# Summary\n\nRecovered.\n\nSource: https://example.org/First\n"
        (folder / "summary.md").write_bytes(summary)
        self.assertEqual(self.publish_tree(base, [key]), (base, {}))
        updated, changes = self.publish_tree(base, [key], repair=True)
        self.assertEqual(set(changes), {path, "captures/example.org/README.md",
                                       f"captures/lookup-{key[:2]}.tsv"})
        saved = manifest(tree(updated))[key]
        self.assertEqual(saved["path"], path)
        self.assertEqual(saved["main"], "Better-title.md")
        self.assertEqual(dict(unpack_capture(saved, lambda name: git("show", updated + ":" + name))),
                         {"Better-title.md": article, "summary.md": summary})
        self.assertIn(b"[Better-title]", git("show", updated + ":captures/example.org/README.md"))
        self.assertEqual(self.publish_tree(updated, [key], repair=True), (updated, {}))
        folder.rename(self.root / "offline")
        self.assertEqual(self.publish_tree(updated, [key]), (updated, {}))
        (self.items / key / "article.md").write_text("Changed")
        changes, accepted, failures = render(self.items, [key], manifest(tree(updated)), tree(updated), self.root)
        self.assertEqual((changes, accepted, list(failures)), ({}, [], [key]))

    def test_repair_rejects_unpublished_or_unverified_sources(self):
        key = self.submit("Test")
        base, _ = self.publish_tree(self.base, [key])
        folder = self.root / "summary-repairs" / key
        folder.parent.mkdir(mode=0o700)
        folder.mkdir(mode=0o700)
        (folder / "New.md").write_bytes(b"changed")
        (folder / "summary.md").write_bytes(b"# Summary\n\nExample.\n\nSource: https://example.org/Test\n")
        def reject(ref):
            changes, accepted, failed = render(self.items, [key], manifest(tree(ref)), tree(ref),
                                               self.root, repair=True)
            self.assertEqual((changes, accepted, list(failed)), ({}, [], [key]))
        reject(base)
        (folder / "New.md").write_bytes((self.items / key / "article.md").read_bytes())
        reject(self.base)
        (folder / "summary.md").write_bytes(b"# Summary\n\nText.\n\nSource: https://example.org/other\n")
        reject(base)
