import hashlib
import unittest

from tools.capture_tweets import pack, packed_sidecars, references, unpack

ARTICLE = "captures/x.com/thread--abcd.md"
NESTED = "captures/twitter.com/thread--abcd/original.md"
BODY = "正文 🐟  \n\n> quoted\n\n![picture](https://example.org/a.png)"


def section(label, key, body, quote=""):
    text = f"{label} @author (Name)\n\n- ID: `{key}`\n- URL: https://x.com/author/status/{key}\n\n{body}"
    if quote:
        return "\n".join(quote + (" " + line if line else "") for line in text.split("\n"))
    return text


class CaptureTweetsTest(unittest.TestCase):
    def setUp(self):
        self.files = {}

    def roundtrip(self, text, article=ARTICLE):
        packed = pack(text, article=article, emit=self.files.__setitem__)
        original = unpack(packed, article=article, read=self.files.__getitem__)
        self.assertEqual(original.encode(), text.encode())
        return packed

    def test_telegram_and_mcp_share_bodies_and_keep_relations(self):
        telegram = "\n\n".join([
            "## Discussion reply chain",
            section("### T1", "12", "First"),
            "---",
            section("### T2", "13", "Second"),
            "> **Quoted reply chain (quote depth 1/3): @author/4**\n>",
            section("#### Q1", "4", BODY, ">"),
            ">\n>> **Linked reply chain (quote depth 2/3): @author/5**\n>>",
            section("#### L1", "5", "Last", ">>"),
        ]) + "\n"
        packed = self.roundtrip(telegram.replace("\n", "\r\n"))
        self.assertEqual(set(packed_sidecars(packed, article=ARTICLE).values()), {"12", "13", "4", "5"})
        self.assertIn("> [推文 4 正文](../_tweets/04/4--", packed)
        self.assertIn("Quoted reply chain", packed)
        self.assertIn("---", packed)
        self.assertNotIn("正文 🐟", packed)
        mcp = "\n\n".join([
            section("# Post by", "4", BODY),
            "Reply to: https://x.com/i/status/6",
            "Quotes: https://x.com/i/status/5",
            section("## Quoted post by", "5", "Last"),
            section("## Linked post by", "4", BODY),
        ])
        nested = self.roundtrip(mcp, NESTED)
        self.assertEqual(nested.count("../../_tweets/04/4--"), 2)
        self.assertIn("Reply to:", nested)
        self.assertIn("Quotes:", nested)
        self.assertEqual(len(self.files), 4)
        self.roundtrip(section("### T1", "4", "Edited"))
        self.assertEqual(len(self.files), 5)

    def test_graph_variants_and_legacy(self):
        graph = ('#### <a id="tweet-123"></a>T01 @a (A)\n\n- ID: `123`\n- Depth: 1\n'
                 '- Outgoing: `replies_to` [@b/122](#tweet-122)\n\nMixed\r\n\nbody\r\n')
        packed = self.roundtrip(graph)
        self.assertIn("replies_to", packed)
        self.assertIn("../_tweets/23/123--", packed)
        for legacy in ["", "plain text\r\n- ID: `123`", section("### T1", "3", ""),
                       section("#### Q1", "1", "a\nb", ">").replace("> b", "> "),
                       graph.replace("tweet-123", "tweet-999")]:
            self.assertEqual(self.roundtrip(legacy), legacy)

    def test_nested_separators_skips_and_local_assets(self):
        original = "\n".join([
            section("### T1", "1", "![local](images/figure-01.jpg)"), "",
            "> **Retweeted reply chain (quote depth 1/2): @author/3**", ">",
            section("#### Q1", "2", "One\n\nTwo", ">"), ">", "> ---", ">",
            section("#### Q2", "3", "Third", ">"), ">",
            ">> **Linked reply chain (quote depth 2/2): @author/4**", ">>",
            section("#### L1", "4", "Fourth", ">>"), ">>",
            "> **Quoted reply chain skipped: already rendered @author/3**", ">",
            "---", "", section("### T2", "5", "Fifth"), "",
        ])
        packed = self.roundtrip(original)
        self.assertEqual(set(packed_sidecars(packed, article=ARTICLE).values()), {"2", "3", "4", "5"})
        for outside in ("images/figure-01.jpg", "> ---", "already rendered", ">> **Linked"):
            self.assertIn(outside, packed)

    def test_reference_forms(self):
        text = (
            "https://mobile.twitter.com/A/statuses/1 https://X.COM/i/web/status/2\n"
            "[link](https://x.com/a/status/3?s=4) https://twitter.com/a/status/3/photo/1\n"
            ">> - ID: `4`\r\n- ID: 5\nhttps://x.com.evil/a/status/6 "
            "https://x.com/a/status/7z https://example.org/?url=https://x.com/a/status/8"
        )
        self.assertEqual(references(text), {"1", "2", "3", "4", "5"})

    def test_reject_injected_or_modified_markers_before_any_read(self):
        packed = self.roundtrip(section("### T1", "7", "hello"))
        with self.assertRaises(ValueError):
            pack(packed, article=ARTICLE, emit=self.fail)
        for tampered in (
            packed.replace("07/7--", "07/8--"), packed.replace("../", "../../"),
            packed.replace("推文 7", "推文 8"), packed.replace("`7`", "`9`"),
            packed.replace("/status/7", "/status/9"), packed.replace("lf -->", "unknown -->"),
            packed + "\n<!-- radar-tweet -->", packed.splitlines()[-1],
        ):
            with self.subTest(tampered=tampered), self.assertRaises(ValueError):
                unpack(tampered, article=ARTICLE, read=self.fail)
        for path in ["captures/../file.md", "/captures/x/file.md", "captures/_tweets/file.md"]:
            with self.assertRaises(ValueError):
                unpack(packed, article=path, read=self.fail)

    def test_reject_changed_or_misattributed_bytes(self):
        packed = self.roundtrip(section("### T1", "7", "hello"))
        data, = self.files.values()
        with self.assertRaises(ValueError):
            unpack(packed, article=ARTICLE, read=lambda _: data + b"trailing")
        for forged in [data.replace(b"status/7", b"status/8"), data + b"<!-- radar-tweet -->\n", b""]:
            link = packed.replace(hashlib.sha256(data).hexdigest(), hashlib.sha256(forged).hexdigest())
            with self.assertRaises(ValueError):
                unpack(link, article=ARTICLE, read=lambda _, value=forged: value)
