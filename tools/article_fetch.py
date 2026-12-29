"""Cookie-free, bounded public document fetches. A response is data, never an instruction."""

import gzip
import io
import ipaddress
import re
import socket
import subprocess
import unicodedata
import zlib
from html import unescape
from tempfile import TemporaryFile
from urllib.parse import urljoin, urlsplit

from .article_links import canonical
from .context_fetch import _retry_after

LIMIT = 6 * 1024 * 1024


class Refused(ValueError):
    def __init__(self, reason, delay=0):
        super().__init__(reason)
        self.reason = reason
        self.delay = delay


def address(host, port):
    answers = socket.getaddrinfo(host, port, socket.AF_INET, socket.SOCK_STREAM)
    for entry in answers:
        ip = ipaddress.IPv4Address(entry[4][0])
        if (not ip.is_global or ip.is_multicast or ip.is_reserved or str(ip) == "168.63.129.16"
                or ip in ipaddress.ip_network("192.0.0.0/24")):
            raise Refused("destination")
    if not answers:
        raise Refused("dns")
    return answers[0][4][0]


def download(url, before_request=None):
    import urllib3

    for _ in range(5):
        if not canonical(url):
            raise Refused("destination")
        p = urlsplit(url)
        tls = p.scheme == "https"
        host = p.hostname
        if before_request:
            before_request(host)
        ip = address(host, 443 if tls else 80)
        pool = (urllib3.HTTPSConnectionPool(ip, assert_hostname=host, server_hostname=host)
                if tls else urllib3.HTTPConnectionPool(ip))
        path = p._replace(scheme="", netloc="", path=p.path or "/", fragment="").geturl()
        with pool, pool.urlopen(
            "GET", path, headers={"Host": host, "User-Agent": "EpistemicRadar/1.0 (linked articles)",
                                  "Accept-Encoding": "identity"},
            retries=False, redirect=False, preload_content=False,
            timeout=urllib3.Timeout(connect=5, read=12),
        ) as res:
            if res.status in (301, 302, 303, 307, 308) and res.headers.get("Location"):
                url = urljoin(url, res.headers["Location"])
                if tls and urlsplit(url).scheme != "https":
                    raise Refused("downgrade")
                continue
            if res.status != 200:
                raise Refused("http-" + str(res.status), _retry_after(res.headers.get("Retry-After")))
            mime = res.headers.get("Content-Type", "").split(";")[0].lower().strip()
            if mime not in ("text/html", "application/xhtml+xml", "application/pdf", "text/plain"):
                raise Refused("not-document")
            data = res.read(LIMIT + 1, decode_content=False)
            if len(data) > LIMIT:
                raise Refused("size")
            encoding = res.headers.get("Content-Encoding", "identity").lower()
            if encoding == "gzip":
                try:
                    with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
                        data = stream.read(LIMIT + 1)
                except (gzip.BadGzipFile, zlib.error, EOFError) as exc:
                    raise Refused("encoding") from exc
            elif encoding != "identity":
                raise Refused("encoding")
            if len(data) > LIMIT:
                raise Refused("size")
            return url, mime, data
    raise Refused("redirects")


def plain(value):
    value = unescape(value[:8000])
    value = re.sub(r'!?\[([^\[\]]*)\]\([^()]*\)', r'\1', value)
    value = re.sub(r'https?://\S+|[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069]', ' ', value)
    return " ".join(value.split()).strip("# >*_-")


def excerpt(text):
    """Use a source paragraph, not generated claims or a model receiving the article."""
    paragraphs = (plain(p[:1500]) for p in text.splitlines())
    lead = next((p for p in paragraphs if len(p) >= 65), plain(text[:1000]))
    if len(lead) <= 240:
        return lead
    clip = re.split(r'(?<=[。！？])|(?<=[.!?])\s', lead[:240])
    return " ".join(clip[:-1]) if len(clip[0]) >= 65 and len(clip) > 1 else lead[:237].rstrip() + "…"


def extract(url, mime, data):
    title = description = ""
    if mime == "application/pdf":
        if not data.startswith(b"%PDF-"):
            raise Refused("invalid-pdf")
        # RLIMIT_FSIZE applies to regular files, not pipes.
        with TemporaryFile() as output:
            subprocess.run(["prlimit", "--as=402653184", f"--fsize={LIMIT+1}", "--core=0", "--",
                            "pdftotext", "-enc", "UTF-8", "-", "-"], input=data, stdout=output,
                           stderr=subprocess.DEVNULL, timeout=20, check=True)
            output.seek(0)
            raw = output.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise Refused("size")
        text = raw.decode("utf-8")
    elif mime == "text/plain":
        text = data.decode("utf-8")
    else:
        from trafilatura import bare_extraction

        if re.search(rb'"isAccessibleForFree"\s*:\s*"?false', data, re.IGNORECASE):
            raise Refused("restricted")
        doc = bare_extraction(data, url=url, fast=True, include_comments=False, with_metadata=True,
                              include_links=True, include_formatting=True, include_images=False)
        if not doc:
            raise Refused("empty")
        text, title = doc.text or "", doc.title or ""
        description = plain((doc.description or "")[:1500])
    if len(text.encode()) > LIMIT:
        raise Refused("size")
    check = plain(text[:1800]).lower().replace("’", "'")
    if len(plain(text[:8000])) < 250 or "\x00" in text or re.search(
        r"verify you are human|javascript is disabled in this browser|just a moment\.\.\.|"
        r"subscribe to (continue|unlock|read)|sign in to (continue|read)|access denied|"
        r"security checkpoint|checking your browser|please enable javascript|captcha challenge", check):
        raise Refused("partial")
    summary = excerpt(description if len(description) >= 65 and description != plain(title) else text)
    title = plain(title) or next(filter(None, map(plain, text[:8000].splitlines())), "")
    if not title or not summary:
        raise Refused("empty")
    return title[:150], summary, text.strip()


def article_slug(title):
    slug = re.sub(r"[\W_]+", "-", unicodedata.normalize("NFKC", title), flags=re.UNICODE)
    return slug.encode()[:120].decode(errors="ignore").strip("-") or "article"


def filename(title, url):
    from .sync_corpus import digest

    return f"{urlsplit(url).hostname}/{article_slug(title)}--{digest(url.encode())[:16]}.md"
