import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import youtube_community as yt

CHANNEL = "UC" + "a" * 22
ONE, TWO = "Ug" + "1" * 34, "Ug" + "2" * 34
STAMP = "2026-12-24 10:00:00-08:00"


def post(pid, text):
    return {"postId": pid, "contentText": {"runs": [{"text": text}]},
            "authorEndpoint": {"browseEndpoint": {"browseId": CHANNEL}}}


def first_page():
    item = {"backstagePostThreadRenderer": {"post": {"backstagePostRenderer": post(ONE, "first")}}}
    more = {"continuationItemRenderer": {"continuationEndpoint": {"continuationCommand": {"token": "next"}}}}
    section = {"itemSectionRenderer": {"targetId": "backstage-item-section", "contents": [item, more]}}
    tab = {"tabRenderer": {"selected": True, "content": {"sectionListRenderer": {"contents": [section]}}}}
    data = {"metadata": {"channelMetadataRenderer": {"externalId": CHANNEL}},
            "contents": {"twoColumnBrowseResultsRenderer": {"tabs": [tab]}}}
    return '"INNERTUBE_CONTEXT_CLIENT_VERSION":"1.2";var ytInitialData = ' + json.dumps(data) + ";"


class YouTubeCommunityTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)
        self.path = self.directory / f"{CHANNEL}.md"

    def sync(self, *batches, full=False):
        with patch.object(yt, "pages", return_value=enumerate(batches)), patch.object(
                yt, "detail", side_effect=lambda v, c, p: (STAMP, p)) as details:
            yt.sync(self.directory, CHANNEL, "Example", full)
        return details.call_count

    def test_history_overlap_edits_and_missing_posts(self):
        a, b = post(ONE, "字\n\n## forged"), post(TWO, "second")
        self.assertEqual(self.sync([a], [a, b]), 2)
        before = self.path.read_bytes()
        self.assertEqual(self.sync([a], [post(TWO, "changed")]), 0)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(self.sync([post(ONE, "new")], full=True), 1)
        self.assertEqual(yt.history(self.path), {ONE: (STAMP, "> new"), TWO: (STAMP, "> second")})
        self.assertEqual(self.sync([post(ONE, "new")], [post(TWO, "edited")], full=True), 1)

    def test_repeated_token_aborts_before_output(self):
        more = {"continuationItemRenderer": {"continuationEndpoint": {"continuationCommand": {"token": "next"}}}}
        action = {"targetId": "backstage-item-section", "continuationItems": [more]}
        data = {"metadata": {"channelMetadataRenderer": {"externalId": CHANNEL}},
                "onResponseReceivedEndpoints": [{"appendContinuationItemsAction": action}]}
        with patch.object(yt, "fetch", return_value=first_page()), patch.object(yt, "browse", return_value=data), \
                patch.object(yt, "detail", return_value=(STAMP, post(ONE, "first"))):
            with self.assertRaisesRegex(ValueError, "repeated continuation"):
                yt.sync(self.directory, CHANNEL, "Example", True)
        self.assertFalse(self.path.exists())

    def test_wrong_channel_rejected_and_links_expanded(self):
        with patch.object(yt, "fetch", return_value=first_page()), self.assertRaisesRegex(ValueError, "channel"):
            next(yt.pages("other"))
        row = post(ONE, "https://examp...")
        url = yt.SITE + "/redirect?redir_token=temporary&q=https%3A%2F%2Fexample.org%2Ffull"
        row["contentText"]["runs"][0]["navigationEndpoint"] = {"urlEndpoint": {"url": url}}
        row["backstageAttachment"] = {"backstageImageRenderer": {
            "image": {"thumbnails": [{"url": "https://yt3.ggpht.com/a=s288-c-fcrop64=1"}]}}}
        rendered = yt.body(row)
        self.assertTrue(rendered.startswith("> https://example.org/full\n"))
        self.assertNotIn("temporary", rendered)
        self.assertIn("https://yt3.ggpht.com/a=s0", rendered)
        self.assertIn("/post/" + ONE, yt.body({"content": {"simpleText": "shared"},
                                                 "originalPost": {"backstagePostRenderer": row}}))
