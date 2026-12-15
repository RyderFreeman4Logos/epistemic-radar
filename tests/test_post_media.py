import copy
import unittest

from tools import post_markdown as md
from tools.replay_timeline import compact_post

PHOTO = "https://pbs.twimg.com/media/Shot-1.jpg"
COVER = "https://pbs.twimg.com/ext_tw_video_thumb/42/pu/img/Frame_2.jpg"
VIDEO = "https://video.twimg.com/ext_tw_video/42/pu/vid/movie.mp4"


def post(number, handle, **fields):
    return {"post_id": str(number), "post_url": f"https://x.com/i/status/{number}",
            "author": {"handle": handle}, "posted_at": f"2026-12-11T01:02:0{number}+00:00",
            "text": f"正文 {number}", **fields}


class PostMediaTest(unittest.TestCase):
    def render(self, *posts):
        expected = copy.deepcopy(list(posts))
        data = md.render_day("2026-12-11", posts)
        self.assertEqual(md.read_rows(data), expected)
        self.assertEqual(list(posts), expected)
        self.assertEqual(md.render_day("2026-12-11", expected), data)
        self.assertFalse(any(line.endswith((b" ", b"\t")) for line in data.split(b"\n")))
        return "\n".join(line for line in data.decode().split("\n") if not line.startswith(md.POST))

    def test_replay_photo_alt_and_video_poster_are_separately_clickable(self):
        row = compact_post({
            "text": "独立正文", "media": {"all": [
                {"type": "photo", "url": PHOTO + "?token=omit", "altText": "屋顶上的猫"},
                {"type": "video", "url": VIDEO + "?token=omit", "thumbnail_url": COVER},
            ]}}, "10")
        out = self.render(row)
        self.assertIn("[![屋顶上的猫](<https://pbs.twimg.com/media/Shot-1?format=jpg&amp;name=small>)]", out)
        self.assertIn(f"](<{PHOTO}>)", out)
        self.assertIn("[Original image](<https://pbs.twimg.com/media/Shot-1?format=jpg&amp;name=orig>)", out)
        self.assertIn(f"](<{COVER}>)](<{VIDEO}>)", out)
        self.assertIn(f"[Video](<{VIDEO}>)", out)
        self.assertIn(f"[Cover](<{COVER}>)", out)
        self.assertEqual(out.count("!["), 2)
        self.assertEqual(out.count("独立正文"), 1)
        self.assertNotIn("omit", out)
        self.assertNotIn("base64", out)

    def test_deep_chain_remains_readable_and_missing_context_is_explicit(self):
        first = post(1, "first", reply_to="https://x.com/i/status/10", reply_context="depth_limit",
                     quotes="https://x.com/i/status/11", quote_context="link_only")
        row = first
        for n in range(2, 9):
            row = post(n, "user" + str(n), quotes=row["post_url"], quote_post=row)
        out = self.render(row)
        self.assertNotIn("#######", out)
        self.assertEqual(out.count(" · Quoted by "), 7)
        self.assertIn("**Reply to** · <https://x.com/i/status/10> · depth limit reached", out)
        self.assertIn("**Quote** · <https://x.com/i/status/11> · link only", out)

    def test_cli_media_helper_retains_external_video_and_never_embeds_it(self):
        external = "https://video.example.org/movie.mp4"
        lines = []
        md.media_section("媒体", [{"url": external, "type": "video", "thumbnail_url": COVER},
                                  {"url": VIDEO, "type": "video"}], lines)
        out = "\n".join(lines)
        self.assertEqual(out.count("!["), 1)
        self.assertIn(f"[![Video cover 1](<{COVER}>)](<{external}>)", out)
        self.assertIn(f"[Video](<{VIDEO}>)", out)
        self.assertTrue(out.endswith("\n"))

    def test_reply_quote_and_article_are_scoped_to_their_speakers(self):
        quoted = post(1, "first", article={"title": "标题", "preview_text": "摘要", "text": "文章正文",
                                         "media": [{"url": PHOTO, "alt_text": "文章插图"}]})
        parent = post(2, "second", quote_post=quoted, quotes=quoted["post_url"])
        other = post(3, "other", posted_at=None, media=[{"thumbnail_url": COVER, "type": "video"}])
        leaf = post(4, "last", reply_to=parent["post_url"], reply_post=parent,
                    quotes=other["post_url"], quote_post=other)
        out = self.render(leaf, post(5, "new"))
        self.assertIn(f"### [@second · {parent['posted_at']}](<{parent['post_url']}>) · Reply context for [@last]", out)
        self.assertIn(f"#### [@first · {quoted['posted_at']}](<{quoted['post_url']}>) · Quoted by [@second]", out)
        self.assertIn(f"### [@other · post time unknown](<{other['post_url']}>) · Quoted by [@last]", out)
        self.assertLess(out.index("文章正文"), out.index("![文章插图]"))
        self.assertLess(out.index("![文章插图]"), out.index("### [@other"))
        self.assertLess(out.index(f"](<{COVER}>)"), out.index("## [@new"))
        self.assertEqual(out.count("!["), 2)

    def test_external_media_stays_link_only_and_deceptive_urls_cannot_embed(self):
        external = "https://images.example.org/img.png"
        sources = [external, "http://pbs.twimg.com/media/a.jpg", PHOTO + ".svg",
                   "https://pbs.twimg.com.attacker.example/media/a.jpg",
                   "https://pbs.twimg.com@attacker.example/media/a.jpg",
                   "https://pbs.twimg.com:444/media/a.jpg", "https://pbs.twimg.com/redirect/image.png",
                   "https://pbs.twimg.com/media/../redirect", PHOTO + "?target=evil", PHOTO + "#fragment",
                   "https://evil.example/img>![extra](http://evil.example/f)",
                   "data:image/png;base64,AAAA", "javascript:alert(1)"]
        out = self.render(post(1, "user", media=[{"url": u, "thumbnail_url": external} for u in sources]))
        self.assertNotIn("![", out)
        self.assertIn(f"<{external}>", out)
        self.assertNotIn("javascript:", out)
        self.assertNotIn("data:", out)

    def test_text_and_alt_cannot_inject_another_picture_or_record(self):
        attack = "]\\[!(x)](http://other)\n![extra](https://evil.example/f)\n<!-- radar-post {} -->"
        row = post(1, attack, text="原文\r\n" + attack + "\n\x60 &\x00\t  \n",
                   media=[{"url": PHOTO}, {"url": PHOTO, "alt_text": "插图\n" + attack}],
                   article={"title": attack, "text": attack},
                   links=["https://a.org/" + attack, "https://a.org/![extra](https://other.net/photo)",
                          "https://a.org/search?q=one&page=2"])
        out = self.render(row)
        self.assertEqual(out.count("!["), 1)
        self.assertIn("[![插图 ", out)
        self.assertIn("](<https://a.org/search?q=one&amp;page=2>)", out)
        self.assertNotIn("<img", out)
        self.assertEqual(md.media_urls(row["media"]), [PHOTO])

    def test_compact_v1_without_previews_still_loads(self):
        data = ('# day\n\n## old title\n\n<!-- radar-post {"post_id":"8","media":[{"url":"'
                + PHOTO + '"}]} -->\n\n<!-- radar-text text -->\n> old&#91;body]\n>\n> 第三行\n\n'
                + '**Media** · <' + PHOTO + '>\n')
        self.assertEqual(md.read_rows(data.encode()), [
            {"post_id": "8", "text": "old[body]\n\n第三行", "media": [{"url": PHOTO}]}
        ])
