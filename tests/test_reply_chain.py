import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import reply_chain as chain
from tools.post_markdown import render_day
from tools.sync_corpus import digest

DAY = "2026-12-14"
PREVIOUS = "2026-12-13"


def url(pid):
    return f"https://x.com/i/status/{pid}"


def post(pid, name, text, *, parent=None, quote=None, **fields):
    row = {
        "post_id": str(pid),
        "post_url": url(pid),
        "author": {"name": name, "handle": f"user{pid}"},
        "text": text,
        "posted_at": f"{DAY}T12:00:{int(pid) % 60:02d}+00:00",
        **fields,
    }
    if parent:
        row["reply_to"] = url(parent)
    if quote:
        row["quotes"] = url(quote)
    return row


class ReplyChainTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.posts = Path(temp.name)

    def store(self, today, yesterday=()):
        def entry(day, rows):
            data = render_day(day, rows)
            path = self.posts / f"{day}.md"
            path.write_bytes(data)
            return {"path": path.name, "sha256": digest(data), "rows": len(rows)}

        catalog = {
            "days": [
                {"date": PREVIOUS, **entry(PREVIOUS, yesterday)},
                {"date": DAY, **entry(DAY, today)},
            ],
            "undated_reposts": entry("undated-reposts", []),
        }
        (self.posts / "catalog.json").write_text(json.dumps(catalog))

    def cli(self, *args, code=0):
        output = io.StringIO()
        with redirect_stdout(output):
            result = chain.main(["--posts", str(self.posts), *args])
        self.assertEqual(result, code)
        return output.getvalue()

    def invalid(self, *args):
        error = io.StringIO()
        with redirect_stderr(error), self.assertRaises(SystemExit) as stop:
            self.cli(*args)
        self.assertEqual(stop.exception.code, 2)
        self.assertIn("error:", error.getvalue())
        self.assertNotIn("Traceback", error.getvalue())

    def test_author_discussion_crosses_quotes_and_only_keeps_participating_branches(self):
        author = {"id": "42", "handle": "speaker"}
        self.store([
            post(2, "B", "question", quote=1),
            post(3, "C", "follow up", parent=2),
            post(4, "A", "answer", parent=3, author={"id": "42", "handle": "renamed"}),
            post(5, "A", "other answer", quote=2, author=author),
            post(6, "A", "unrelated", author=author),
            post(7, "A", "same handle", parent=1, author={"id": "9", "handle": "speaker"}),
            post(8, "B", "no answer", parent=4),
        ], [post(1, "A", "start", author=author)])
        self.assertEqual(len(json.loads(self.cli(url(1), "--format", "json"))["posts"]), 1)
        view = json.loads(self.cli(url(1), url(4), "--author-discussion", "--format", "json"))
        self.assertEqual(view["roots"], ["1", "4", "5"])
        self.assertEqual([p["post_id"] for p in view["posts"]], ["1", "2", "3", "4", "5"])
        self.invalid("--author-discussion", "--date", DAY)
        self.invalid("--author-discussion", url(2))

    def test_mixed_nested_shared_context_in_reading_order(self):
        # A quote of a quote of a reply. The earliest speaker is also the last post's parent.
        first = post(
            1, "江夏", "一起去看日出？", posted_at=f"{PREVIOUS}T22:00:00+00:00"
        )
        second = post(2, "文清", "山顶见！", parent=1)
        third = post(3, "小周", "我带面包。", quote=2, quote_post=second)
        self.store(
            [post(4, "小叶", "我带热茶。", parent=1, quote=3, quote_post=third)],
            [first],
        )
        link = "https://twitter.com/leaf/status/4?s=46"
        view = json.loads(self.cli(link, "--format", "json"))
        self.assertEqual(view["schema"], "radar-reply-chain-v1")
        self.assertEqual(
            [row["post_id"] for row in view["posts"]], ["1", "2", "3", "4"]
        )
        self.assertEqual(view["distances"], {"1": 1, "2": 2, "3": 1, "4": 0})
        self.assertEqual(len(view["edges"]), 4)
        self.assertTrue(view["complete"])
        self.assertNotIn("quote_post", json.dumps(view))
        self.assertFalse(any(e.get("cycle") for e in view["edges"]))
        md = self.cli(link)
        self.assertEqual(md.count("一起去看日出？"), 1)
        self.assertIn("小叶（@user4）回复了[第 1 条 · 江夏", md)
        self.assertIn("还引用了[第 3 条 · 小周", md)
        self.assertIn(f"<{url(4)}>", md)
        audio = self.cli(link, "--format", "audio")
        self.assertIn("第1条，江夏说，", audio)
        self.assertIn("文清回复了江夏在第1条说的话", audio)
        self.assertIn("小周引用了文清在第2条说的话", audio)
        self.assertIn("小叶回复了江夏在第1条说的话，还引用了小周在第3条说的话", audio)
        self.assertEqual(audio.count("一起去看日出？"), 1)
        self.assertNotRegex(audio, r"https?|2026|@|user[0-9]")
        replies, missing = chain.thread(chain.load(self.posts), link)
        self.assertIsNone(missing)
        self.assertEqual([row["post_id"] for row in replies], ["1", "4"])

    def test_shared_links_have_distinct_edges_and_verified_author_clocks(self):
        first, second, parent, peer, quote, older = (
            "2137732563938824497", "2137736965613092993", "2137731453131890884",
            "2137727629046493273", "2134305189322441081", "2134301143689822592",
        )
        speaker = {"id": "42", "handle": "renamed"}
        self.store([
            post(first, "甲", "第一条", parent=parent, author=speaker),
            post(second, "甲", "第二条", parent=parent, author=speaker),
            post(parent, "甲", "共同上文", parent=peer, quote=quote, author=speaker,
                 reply_post=post(peer, "乙", "更早的回复", author={"id": "33"})),
            post("9", "甲", "无边的背景", author=speaker),
        ], [post(quote, "甲", "跨日引用", quote=older, author=speaker,
                 posted_at="2026-12-14T03:00:00Z"),
            post(older, "丙", "被引用的引用")])
        now = int(chain.datetime.now().timestamp())
        self.freshness({
            PREVIOUS: {"authors": {"42": {"last_head": now-25000}, "33": {"last_head": now-500}}},
            DAY: {"last_head": now-2, "authors": {
                "42": {"last_head": now-24000, "latest_post": now-60, "complete": False},
                "33": {"last_head": None, "latest_post": None}}},
        })
        links = [f"https://x.com/kaptonia/status/{first}?s=46",
                 f"https://x.com/another/status/{second}?a=abcd&s=46"]
        data = json.loads(self.cli(*links, "--format", "json"))
        self.assertEqual(data["roots"], [first, second])
        self.assertTrue(data["complete"])
        self.assertCountEqual(
            [(e["source"], e["kind"], e["target"]) for e in data["edges"] if e["source"] in (first, second)],
            [(first, "reply_to", parent), (second, "reply_to", parent)],
        )
        self.assertCountEqual([p["post_id"] for p in data["posts"]],
                              [first, second, parent, peer, quote, older])
        self.assertEqual(data["snapshot"]["catalog_sha256"], digest((self.posts/"catalog.json").read_bytes()))
        self.assertIsNone(data["snapshot"]["posts_commit"])
        self.assertEqual(data["sources"][second]["author_id"], "42")
        self.assertIs(data["sources"][first]["window_complete"], False)
        self.assertEqual(data["sources"][quote]["archive_day"], PREVIOUS)
        self.assertEqual(data["sources"][quote]["posted_day"], PREVIOUS)
        self.assertEqual(data["authors"]["42"]["last_head"]["state"], "stale")
        self.assertEqual(data["authors"]["42"]["latest_post"]["state"], "recent")
        self.assertEqual(data["authors"]["33"]["last_head"]["state"], "recent")
        for key, source in data["sources"].items():
            path, line = source["location"].split("#L")
            self.assertIn(url(key), (self.posts/path.removeprefix("posts/")).read_text().split("\n")[int(line)-1])
        text = self.cli(*links)
        self.assertIn("超过 6 小时", text)
        self.assertIn("跨日引用", text)
        self.assertEqual(text.count("共同上文"), 1)
        self.assertNotIn("无边的背景", text)
        self.assertNotIn("快照", self.cli(*links, "--format", "audio"))
        (self.posts/"freshness.json").write_text("{}")
        self.invalid(*links)

    def freshness(self, days):
        raw = json.dumps({"schema": "radar-freshness-v1", "as_of_day": DAY, "days": days}).encode()
        (self.posts/"freshness.json").write_bytes(raw)
        path = self.posts/"catalog.json"
        catalog = json.loads(path.read_bytes())
        catalog["freshness"] = {"path": "freshness.json", "sha256": digest(raw)}
        path.write_text(json.dumps(catalog))

    def test_missing_roots_do_not_inherit_a_handle_or_global_health(self):
        self.store([post(5, "人", "同名", author={"id": "12", "handle": "same"}),
                    post(7, "另一人", "未核实", author={"handle": "same"}, parent=8)])
        self.freshness({DAY: {"last_head": 1, "authors": {"12": {"latest_post": 1}}}})
        links = ["https://x.com/same/status/6?s=46", "https://x.com/same/status/7?s=46"]
        data = json.loads(self.cli(*links, "--format", "json", code=1))
        self.assertEqual(data["authors"], {})
        for key in ("6", "7", "8"):
            self.assertIsNone(data["sources"][key]["author_id"])
        self.assertIsNone(data["sources"]["6"]["location"])
        self.assertEqual(data["sources"]["8"]["url"], url(8))
        self.assertIn("未知", self.cli(*links, code=1))

    def test_legacy_inline_label_has_no_heading_location(self):
        self.store([post(2, "甲", "正文", quote=1, quote_post=post(1, "乙", "旧版引用"))])
        path = self.posts / f"{DAY}.md"
        lines = path.read_bytes().split(b"\n")
        label = next(i for i, line in enumerate(lines) if line.startswith(b"### "))
        lines[label] = b"**Quoted post**"
        raw = b"\n".join(lines)
        path.write_bytes(raw)
        catalog = json.loads((self.posts / "catalog.json").read_bytes())
        catalog["days"][1]["sha256"] = digest(raw)
        (self.posts / "catalog.json").write_text(json.dumps(catalog))
        view = json.loads(self.cli(url(2), "--format", "json"))
        self.assertTrue(view["complete"])
        self.assertIsNone(view["sources"]["1"]["location"])
        self.assertEqual(view["sources"]["2"]["location"], f"posts/{DAY}.md#L3")
        self.assertNotIn("None", self.cli(url(2)))
        self.assertIn("旧版引用", self.cli("--date", DAY, "--format", "audio"))
        catalog["lookup"] = {}
        (self.posts / "catalog.json").write_text(json.dumps(catalog))
        self.invalid(url(2))

    def test_sort_by_instant_with_unlocked_replies_and_same_second(self):
        self.store(
            [
                post(1, "甲", "最早", posted_at=f"{DAY}T18:00:00+08:00"),
                post(3, "乙", "第二", parent=1, posted_at=f"{DAY}T10:10:00Z"),
                post(2, "丙", "第三", posted_at=f"{DAY}T03:00:00-08:00"),
                post(4, "丁", "最后", parent=2, quote=3, posted_at=f"{DAY}T11:00:00Z"),
            ]
        )
        v = json.loads(self.cli(url(4), "--format", "json"))
        self.assertEqual([row["post_id"] for row in v["posts"]], ["1", "3", "2", "4"])

    def test_batch_date_selects_top_level_roots_and_deduplicates(self):
        shared = post(1, "甲", "同一条", posted_at=None)
        self.store(
            [
                post(2, "乙", "回复", parent=1, reply_post=shared),
                post(3, "丙", "引用", quote=1),
            ],
            [post(9, "丁", "无关")],
        )
        first = json.loads(self.cli("--date", DAY, "--format", "json"))
        second = json.loads(self.cli(url(2), "--format", "json", url(3), url(2)))
        self.assertEqual(first, second)
        self.assertEqual(first["roots"], ["2", "3"])
        self.assertEqual([row["post_id"] for row in first["posts"]], ["1", "2", "3"])
        self.assertIn("时间未知", self.cli("--date", DAY))
        self.store([])
        self.assertIn("没有收录推文", self.cli("--date", DAY))

    def test_default_twenty_mixed_hops_zero_and_shared_root_boundary(self):
        posts = [post(1, "甲", "起点")]
        for i in range(2, 23):
            key = "quote" if i % 2 else "parent"
            posts.append(post(i, f"作者{i}", f"发言{i}", **{key: i - 1}))
        self.store(posts)
        view = json.loads(self.cli(url(22), "--format", "json"))
        self.assertEqual(view["depth"], 20)
        self.assertEqual(len(view["posts"]), 21)
        self.assertTrue(view["truncated"])
        self.assertFalse(view["complete"])
        self.assertFalse(view["has_gaps"])
        self.assertEqual(view["edges"][-1]["status"], "limit")
        self.assertIn("达到深度上限", self.cli(url(22)))
        self.assertIn("超出本次阅读深度", self.cli(url(22), "--format", "audio"))
        self.assertNotIn("起点", self.cli(url(22)))
        self.assertIn("起点", self.cli(url(22), "--depth", "21"))
        zero = json.loads(self.cli(url(22), "--depth", "0", "--format", "json"))
        self.assertEqual(zero["distances"], {"22": 0})
        shared = json.loads(self.cli(url(22), url(1), "--format", "json"))
        self.assertTrue(shared["complete"])
        self.assertEqual(shared["distances"]["1"], 0)

    def test_missing_and_limit_are_different_even_together(self):
        self.store(
            [post(1, "甲", "引用", quote=8), post(2, "乙", "回答", parent=1, quote=9)]
        )
        args = [url(2), url(77), "--depth", "1"]
        view = json.loads(self.cli(*args, "--format", "json", code=1))
        self.assertEqual(view["missing_roots"], ["77"])
        self.assertFalse(view["complete"])
        self.assertTrue(view["truncated"])
        self.assertTrue(view["has_gaps"])
        statuses = {e["target"]: e["status"] for e in view["edges"]}
        self.assertEqual(statuses, {"1": "available", "8": "limit", "9": "missing"})
        md = self.cli(*args, code=1)
        self.assertIn("本地缺失", md)
        self.assertIn("达到深度上限", md)
        self.assertIn(url(77), md)
        self.assertIn("本地缺失", self.cli(*args, "--format", "audio", code=1))

    def test_cycle_keeps_external_dependencies_and_both_links_to_same_parent(self):
        self.store(
            [
                post(1, "甲", "甲文", parent=2),
                post(2, "乙", "乙文", quote=1),
                post(3, "丙", "丙文", parent=2, quote=2),
            ]
        )
        view = json.loads(self.cli(url(3), "--format", "json", code=1))
        self.assertEqual(
            {e["source"] for e in view["edges"] if e.get("cycle")}, {"1", "2"}
        )
        self.assertEqual(len(view["edges"]), 4)
        self.assertEqual([row["post_id"] for row in view["posts"]], ["1", "2", "3"])
        for fmt in ("markdown", "audio"):
            text = self.cli(url(3), "--format", fmt, code=1)
            self.assertEqual(text.count("甲文"), 1)
            self.assertEqual(text.count("乙文"), 1)
            self.assertIn("循环", text)

    def test_preview_only_article_is_identified_in_both_reading_formats(self):
        self.store([post(1, "小李", "原帖", article={"preview_text": "开头"})])
        for fmt in ("markdown", "audio"):
            output = self.cli(url(1), "--format", fmt)
            self.assertIn("仅有预览，正文未取得", output)
            self.assertIn("开头", output)
        article = {"preview_text": "https://example.org/preview"}
        self.assertIn("正文未取得", "".join(chain._audio_body({"article": article})))
        article["text"] = "https://example.org/body"
        self.assertNotIn("正文未取得", "".join(chain._audio_body({"article": article})))

    def test_article_image_accessibility_without_url_or_markup_in_audio(self):
        photo = "https://pbs.twimg.com/media/Light-1.jpg"
        self.store(
            [
                post(
                    1,
                    "小李",
                    "看[路线](https://example.org/route)和海报。 https://t.co/AbCd",
                    media=[{"url": photo}, {"url": photo, "alt_text": "蓝色海报"}],
                    article={
                        "title": "日出",
                        "text": "从东边看。",
                        "preview_text": "别重复我",
                        "media": [{"url": "https://example.org/1.png"}],
                        "links": ["https://example.org/info"],
                    },
                )
            ]
        )
        md = self.cli(url(1))
        self.assertIn("![蓝色海报]", md)
        self.assertIn(f"](<{photo}>)", md)
        self.assertIn("https://example.org/info", md)
        audio = self.cli(url(1), "--format", "audio")
        for text in ("看路线和海报", "蓝色海报", "没有文字说明", "日出", "从东边看"):
            self.assertIn(text, audio)
        self.assertEqual(audio.count("没有文字说明"), 1)
        self.assertNotRegex(audio, r"https?|example|t\.co|@|别重复我|!\[")
        self.assertIn("别重复我", self.cli(url(1), "--format", "json"))

    def test_missing_body_and_duplicate_names(self):
        self.store(
            [
                post(1, "同名", "发言"),
                post(2, "同名", "回答", parent=1),
                post(3, "丙", ""),
            ]
        )
        audio = self.cli(url(2), "--format", "audio")
        self.assertIn("署名“同名”、账号为“user1”的作者，下面称为发言人甲", audio)
        self.assertIn("署名“同名”、账号为“user2”的作者，下面称为发言人乙", audio)
        self.assertIn("发言人乙回复了发言人甲", audio)
        self.assertIn("指定帖缺少正文", self.cli(url(3), code=1))

    def test_audio_keeps_same_id_after_renaming_and_distinguishes_self_references(self):
        first = {"id": "11", "name": "Alice Smith", "handle": "old"}
        renamed = {"id": "11", "name": "another_name", "handle": "new"}
        self.store(
            [
                post(1, "", "日出之前。", author=first),
                post(2, "林夏", "我们去看日出。", parent=1),
                post(3, "", "我也去。", parent=2, quote=1, author=renamed),
                post(4, "", "说定了。", parent=3, quote=2, author=renamed),
            ]
        )
        view = json.loads(self.cli(url(4), "--format", "json"))
        before = json.dumps(view, ensure_ascii=False)
        md = chain.render(view)
        audio = chain.render(view, audio=True)
        self.assertEqual(audio.count("Alice Smith"), 1)
        self.assertEqual(audio.count("下面称为发言人甲"), 1)
        self.assertNotIn("another_name", audio)
        self.assertIn("林夏回复了发言人甲在第1条说的话", audio)
        self.assertIn(
            "发言人甲回复了林夏在第2条说的话，还引用了自己在第1条说的话", audio
        )
        self.assertIn(
            "发言人甲回复了自己在第3条说的话，还引用了林夏在第2条说的话", audio
        )
        self.assertEqual(audio, chain.render(view, audio=True))
        self.assertEqual(before, json.dumps(view, ensure_ascii=False))
        self.assertEqual(md, chain.render(view))
        self.assertIn("Alice Smith（@old）", md)
        self.assertIn("another_name（@new）", md)
        self.assertNotIn("发言人", md)

    def test_audio_same_name_distinct_ids_and_handle_fallback(self):
        self.store(
            [
                post(1, "", "甲文", author={"id": "11", "name": "同名"}),
                post(2, "", "乙文", parent=1, author={"id": "12", "name": "同名"}),
                post(3, "", "丙文", parent=2, author={"handle": "NoName"}),
                post(4, "", "丁文", parent=3, author={"handle": "noname"}),
            ]
        )
        audio = self.cli(url(4), "--format", "audio")
        self.assertIn("发言人乙回复了发言人甲在第1条说的话", audio)
        self.assertIn("账号为“NoName”的作者，下面称为发言人丙", audio)
        self.assertIn("发言人丙回复了自己在第3条说的话", audio)
        self.assertNotIn("noname", audio)

    def test_audio_unreadable_names_and_more_than_ten_speakers(self):
        self.store(
            [
                post(
                    i,
                    "",
                    "文字",
                    parent=i - 1,
                    author={"id": str(100000 + i), "name": "☀️⚡"},
                )
                for i in range(1, 12)
            ]
            + [
                post(12, "", "匿名", parent=11, author={}),
                post(13, "", "匿名", parent=12, author={}),
            ]
        )
        audio = self.cli(url(13), "--format", "audio")
        self.assertEqual(audio.count("没有可朗读署名"), 13)
        self.assertIn("第11位发言人回复了发言人癸", audio)
        self.assertIn("第13位发言人回复了第12位发言人", audio)
        self.assertNotRegex(audio, "☀|⚡|10000|自己")

    def test_audio_introduces_alias_before_cycle_first_refers_to_it(self):
        self.store(
            [post(1, "林夏", "甲文", parent=2), post(2, "Alexander", "乙文", quote=1)]
        )
        audio = self.cli(url(1), "--format", "audio", code=1)
        self.assertLess(audio.index("Alexander"), audio.index("林夏回复了发言人甲"))
        self.assertEqual(audio.count("Alexander"), 1)

    def test_large_batch_is_not_limited_by_python_recursion_depth(self):
        rows = {str(i): post(i, "甲", "发言", parent=i - 1) for i in range(1, 1301)}
        view = chain.conversation(rows, list(rows), depth=0)
        self.assertTrue(view["complete"])
        self.assertEqual([row["post_id"] for row in view["posts"]], list(rows))

    def test_invalid_input_and_archive_fail_without_partial_output(self):
        self.store([post(1, "甲", "测试", reply_to="bad-link")])
        for args in [
            (),
            ("foo",),
            (url(1), "--date", DAY),
            ("--date", "2026-01-01"),
            ("--date", "bogus"),
            (url(1), "--depth", "-1"),
            (url(1), "--depth", "65"),
            (url(1),),
        ]:
            with self.subTest(args=args):
                self.invalid(*args)
        (self.posts / f"{DAY}.md").write_bytes(b"tampered")
        self.invalid(url(1))


if __name__ == "__main__":
    unittest.main()
