from datetime import date
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from tools.freshness import heartbeat, report, revision, snapshot


class FreshnessTest(TestCase):
    def test_rollover_keeps_live_check_but_excludes_it_from_closed_coverage(self):
        day = "2026-12-23"
        start = date.fromisoformat(day)
        posts = {day: {"post": {"author": {"id": "25"}, "posted_at": "2026-12-23T12:00:00+00:00"}}}
        heads = [(day, "25", 100, None, None, False), (day, "213123", 100, 200, 200, True)]
        entries = [{"date": day, "coverage": {"windows": 2, "verified_heads": 1, "complete_windows": 1}}]
        data = snapshot(posts, heads, {"secret": start, "private": start}, date(2026, 12, 24), entries)
        info = data["days"][day]
        self.assertEqual((info["basis"], info["live_heads"], info["postclose_heads"]), ("post_close", 2, 1))
        self.assertEqual(info["authors"]["25"]["last_head"], 100)
        self.assertIsNone(info["authors"]["25"]["qualifying_head"])
        self.assertNotIn("213123", json.dumps(data))
        self.assertNotIn("secret", json.dumps(data))
        unknown = report(data, "2026-12-24", "25", 400, {})
        self.assertEqual(unknown["scope"], "unknown")
        self.assertEqual(report(data, day, "25", 400, {})["scope"], "registered")
        self.assertEqual(unknown["last_head"]["state"], "unknown")
        self.assertIsNone(unknown["complete"])

    def test_multiple_bindings_keep_latest_head_and_any_gap_in_either_order(self):
        day = "2026-12-23"
        posts = {day: {"post": {"author": {"id": "25"}, "posted_at": "2026-12-23T12:00:00+00:00"}}}
        heads = [(day, "25", 100, 300, 300, True), (day, "25", 200, None, None, False)]
        entries = [{"date": day, "coverage": {"windows": 2}}]
        for order in (heads, heads[::-1]):
            info = snapshot(posts, order, {}, date(2026, 12, 24), entries)["days"][day]
            row = info["authors"]["25"]
            self.assertEqual((row["last_head"], row["qualifying_head"], row["complete"]), (300, 300, False))
            self.assertEqual((info["live_heads"], info["postclose_heads"]), (2, 1))

    def test_peer_post_survives_missing_window_without_claiming_a_head(self):
        day = "2026-12-23"
        posts = {day: {"post": {"author": {"id": "25"}, "posted_at": "2026-12-23T12:00:00+00:00"}}}
        data = snapshot(posts, [], {}, date.fromisoformat(day), [{"date": day, "coverage": {"windows": 0}}])
        row = data["days"][day]["authors"]["25"]
        self.assertTrue(row["latest_post"])
        self.assertIsNone(row["last_head"])
        self.assertIsNone(row["complete"])

    def test_collection_can_advance_while_publisher_stalls_and_vice_versa(self):
        data = {"days": {"d": {"last_head": 30000, "expected": 176, "windows": 1, "authors": {"25": {"last_head": 100}}}}}
        stalled = report(data, "d", None, 30100, {"export": 800, "verified": 1000})
        self.assertEqual(stalled["scope"], "unknown")
        self.assertEqual(stalled["remote_check"]["state"], "stale")
        self.assertEqual(stalled["last_head"]["state"], "recent")
        quiet = report(data, "d", "25", 30100, {"export": 30000, "verified": 30001, "push": 900})
        self.assertEqual(quiet["last_head"]["state"], "stale")
        self.assertEqual(quiet["remote_check"]["state"], "recent")
        self.assertEqual(quiet["push"]["state"], "stale")
        self.assertEqual(quiet["latest_post"]["state"], "unknown")

    def test_custom_directory_cannot_pin_an_unrelated_posts_snapshot(self):
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()

            git("init", "-q")
            for folder in ("posts", "other"):
                (repo / folder).mkdir()
                (repo / folder / "catalog.json").write_text(folder)
            git("add", "posts", "other")
            git("-c", "user.name=test", "-c", "user.email=test@example.invalid",
                "commit", "--no-gpg-sign", "-qm", "fixture")
            self.assertEqual(revision(b"posts", repo / "posts"), git("rev-parse", "HEAD"))
            self.assertIsNone(revision(b"other", repo / "other"))

    @patch("subprocess.check_output")
    @patch("urllib.request.urlopen")
    def test_heartbeat_is_bound_to_timeline_revision(self, urlopen, git):
        git.side_effect = lambda cmd, **kwargs: "a" * 40 if cmd[1] == "log" else b"pinned"
        self.assertEqual(heartbeat(b"different"), {})
        urlopen.assert_not_called()
        item = {"state": "success", "context": "radar/publication",
                "description": "export=900 push=unknown verified=1000"}
        body = urlopen.return_value.__enter__.return_value.read
        body.return_value = json.dumps({"sha": "a" * 40, "statuses": [item]}).encode()
        self.assertEqual(heartbeat(b"pinned"), {"export": 900, "verified": 1000})
        body.return_value = json.dumps({"sha": "b" * 40, "statuses": [item]}).encode()
        self.assertEqual(heartbeat(b"pinned"), {})
        urlopen.side_effect = OSError()
        self.assertEqual(heartbeat(b"pinned"), {})
