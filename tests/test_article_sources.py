"""Offline fixtures for linked article discovery and retrieval."""

import gzip
import hashlib
import json
import unittest
from importlib.util import find_spec
from unittest.mock import patch

from tools import article_fetch as fetch
from tools import article_links as links

URL = "https://pages.synthetic/seed"
TITLE = "The Brass Orchard"
LEAD = "At the mint moon greenhouse, a clockwork sparrow planted one brass seed in each glass jar."
BODY = "On the eighth day blue leaves sprouted. " * 8


def post(**fields):
    return (links.POST + json.dumps(fields) + links.END + "\n").encode()


class DiscoveryTests(unittest.TestCase):
    def test_canonical(self):
        tagged = "https://PAGES.synthetic:443/seed?UTM_medium=test&id=a%2Bb&fbclid=ref&id=2#top"
        self.assertEqual(links.canonical(tagged), URL + "?id=a%2Bb&id=2")
        self.assertNotEqual(links.canonical(URL + "?id=1"), links.canonical(URL + "?id=2"))
        self.assertEqual(links.canonical(URL + "?author=lamp"), URL + "?author=lamp")
        for suffix in ("?id=1&%41PI%5FKey=test", "?access_token=", "?Signature=test", "?authorization=id", "?session_id=0",
                       "/%75nsubscribe", ".PNG"):
            with self.subTest(suffix=suffix):
                self.assertIsNone(links.canonical(URL + suffix))

    def test_nested_references_belong_to_their_own_posts(self):
        raw = URL + "?utm_campaign=moon"
        data = b"ordinary text https://ignored.synthetic/post\n" + post(
            post_id="1", links=[raw],
            quote_post={"post_id": "2", "article": {"links": [URL + "/quote"]},
                        "reply_post": {"post_id": "3", "links": [URL + "/reply"]}})
        self.assertCountEqual(links.references(data, 1), [
            (URL, "1", raw), (URL + "/quote", "2", URL + "/quote"), (URL + "/reply", "3", URL + "/reply")])
        with self.assertRaisesRegex(ValueError, "post count"):
            list(links.references(data, 2))

    @patch.object(links, "git_head", return_value="a" * 40)
    @patch.object(links, "read_file")
    def test_incremental_discovery_and_atomic_hash_failure(self, read, head):
        db = links.connect(":memory:")
        self.addCleanup(db.close)
        day, unknown = "2030-01-02.md", "undated-reposts.md"
        files = {day: post(post_id="1", links=[URL, URL + "#dup"]), unknown: b""}

        def entry(name):
            return {"path": name, "sha256": hashlib.sha256(files[name]).hexdigest(),
                    "rows": int(bool(files[name]))}

        catalog = {"schema": links.SCHEMA, "days": [entry(day)], "undated_reposts": entry(unknown)}

        def snapshot(checkout, ref, path, *, raw=False):
            self.assertEqual(ref, head.return_value)
            if not raw:
                self.assertEqual(path, "posts/catalog.json")
                return catalog
            return files[path.removeprefix("posts/")]

        read.side_effect = snapshot
        self.assertEqual(links.discover(db, "fixture"), (head.return_value, 2))
        self.assertEqual(db.execute("SELECT post,url FROM refs").fetchall(), [("1", URL)])
        read.reset_mock()
        self.assertEqual(links.discover(db, "fixture")[1], 0)
        read.assert_called_once_with("fixture", head.return_value, "posts/catalog.json")

        files[day] = post(post_id="2", links=[URL + "/new"])
        catalog["days"] = [entry(day)]
        catalog["undated_reposts"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            links.discover(db, "fixture")
        self.assertEqual(db.execute("SELECT post,url FROM refs").fetchall(), [("1", URL)])
        self.assertEqual(db.execute("SELECT url FROM pages").fetchall(), [(URL,)])

        catalog["undated_reposts"] = entry(unknown)
        self.assertEqual(links.discover(db, "fixture")[1], 1)
        self.assertEqual(db.execute("SELECT post,url FROM refs").fetchall(), [("2", URL + "/new")])
        catalog["days"] = []
        links.discover(db, "fixture")
        self.assertEqual(db.execute("SELECT path FROM days").fetchall(), [(unknown,)])
        self.assertEqual(db.execute("SELECT * FROM refs").fetchall(), [])


PUBLIC = (2, 1, 6, "", ("11.22.33.44", 443))
PRIVATE = (2, 1, 6, "", ("10.0.0.1", 443))


class DownloadTests(unittest.TestCase):
    @patch("socket.getaddrinfo", return_value=[PUBLIC, PRIVATE])
    def test_mixed_dns_answers_are_refused(self, dns):
        with self.assertRaisesRegex(fetch.Refused, "destination"):
            fetch.address("pages.synthetic", 443)

    @unittest.skipUnless(find_spec("urllib3"), "article environment required")
    @patch("urllib3.HTTPSConnectionPool")
    @patch("socket.getaddrinfo", side_effect=[[PUBLIC], [PRIVATE]])
    def test_redirect_rechecks_dns_before_connecting(self, dns, pool):
        response = pool.return_value.urlopen.return_value.__enter__.return_value
        response.status = 302
        response.headers = {"Location": "/next"}
        with self.assertRaisesRegex(fetch.Refused, "destination"):
            fetch.download(URL)
        pool.assert_called_once_with(PUBLIC[4][0], assert_hostname="pages.synthetic", server_hostname="pages.synthetic")
        self.assertEqual(dns.call_count, 2)
        self.assertFalse(pool.return_value.urlopen.call_args.kwargs["redirect"])

    @unittest.skipUnless(find_spec("urllib3"), "article environment required")
    @patch("urllib3.HTTPSConnectionPool")
    @patch("socket.getaddrinfo", return_value=[PUBLIC])
    @patch.object(fetch, "LIMIT", 128)
    def test_inflated_content_is_bounded(self, dns, pool):
        response = pool.return_value.urlopen.return_value.__enter__.return_value
        response.status = 200
        response.headers = {"Content-Type": "text/plain", "Content-Encoding": "gzip"}
        response.read.return_value = gzip.compress(b"x" * 129)
        with self.assertRaisesRegex(fetch.Refused, "size"):
            fetch.download(URL)
        response.read.return_value = bytes.fromhex("1f8b080000000000000007")
        with self.assertRaisesRegex(fetch.Refused, "encoding"):
            fetch.download(URL)


class ExtractionTests(unittest.TestCase):
    def test_plain_text_and_shells(self):
        text = f"{TITLE}\n{LEAD}\n{BODY}"
        self.assertEqual(fetch.extract(URL, "text/plain", text.encode()), (TITLE, LEAD, text.strip()))
        for shell in ("Loading", "Sign in to continue\n" + BODY, "Please enable JavaScript\n" + BODY):
            with self.subTest(shell=shell[:20]), self.assertRaisesRegex(fetch.Refused, "partial"):
                fetch.extract(URL, "text/plain", shell.encode())

    @unittest.skipUnless(find_spec("trafilatura"), "article environment required")
    def test_html_and_empty_shell(self):
        html = (f"<html><head><title>{TITLE}</title></head><body><article><h1>{TITLE}</h1>"
                f"<p>{LEAD}</p><p>{BODY}</p></article></body></html>")
        title, summary, text = fetch.extract(URL, "text/html", html.encode())
        self.assertEqual((title, summary), (TITLE, LEAD))
        self.assertIn(BODY.strip(), text)
        description = "The fictional greenhouse opens its doors to residents for an afternoon of demonstrations."
        described = html.encode().replace(b"</head>", f'<meta name="description" content="{description}"></head>'.encode())
        self.assertEqual(fetch.extract(URL, "text/html", described)[1], description)
        with self.assertRaises(fetch.Refused):
            fetch.extract(URL, "text/html", b"<html><body><div id='root'></div></body></html>")

    def test_filename_is_path_safe_and_url_specific(self):
        suffix = hashlib.sha256(URL.encode()).hexdigest()[:16]
        self.assertEqual(fetch.filename("../月/Ａ__Ｂ", URL), f"pages.synthetic/月-A-B--{suffix}.md")
        self.assertEqual(fetch.filename("...", URL), f"pages.synthetic/article--{suffix}.md")
        self.assertNotEqual(fetch.filename(TITLE, URL), fetch.filename(TITLE, URL + "?id=2"))
        self.assertLessEqual(len(fetch.filename("月" * 120, URL).split("/")[-1].encode()), 255)

    def test_plain_single_line_has_bounded_work(self):
        self.assertLessEqual(len(fetch.plain("[" * 500000)), 8000)

    @patch.object(fetch, "LIMIT", 128)
    @patch("tools.article_fetch.subprocess.run")
    def test_pdf_output_is_capped_before_decoding(self, run):
        def write(args, **kw):
            self.assertIn("--fsize=129", args)
            kw["stdout"].write(b"x" * 129)
        run.side_effect = write
        with self.assertRaisesRegex(fetch.Refused, "size"):
            fetch.extract(URL, "application/pdf", b"%PDF-fixture")
