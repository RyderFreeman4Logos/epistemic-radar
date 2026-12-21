"""Discover external articles in verified Radar post metadata, including inline context."""

import json
import re
import sqlite3
from urllib.parse import parse_qsl, unquote, urlsplit

from .post_markdown import END, POST, SCHEMA
from .replay_timeline import numeric_id, public_url
from .research import git_head, read_file
from .sync_corpus import digest

INTERNAL = ("x.com", "twitter.com", "twimg.com", "t.co", "fxtwitter.com", "vxtwitter.com")
TRACKING = {"fbclid", "gclid", "igshid", "mc_cid", "mc_eid", "ref_src", "ref_url", "srsltid"}
PRIVATE = re.compile(r"token|password|signature|api[-_]?key|secret|credential|auth(?!or(?:s|_id)?$)|^key$|^sig$|^session", re.IGNORECASE)


def canonical(url):
    """Drop marketing tags, never guess that two different content identifiers match."""
    if not public_url(url) or len(url.encode()) > 2048 or re.search(r'[<>"`]', url):
        return None
    p = urlsplit(url)
    host = p.hostname.lower()
    try:
        if p.port not in (None, 443 if p.scheme == "https" else 80):
            return None
    except ValueError:
        return None
    if any(host == domain or host.endswith("." + domain) for domain in INTERNAL):
        return None
    if not re.fullmatch(r"[a-z0-9.-]+", host) or len(host) > 253 or host.endswith("."):
        return None
    if p.path.startswith("//") or re.search(r"\.(?:jpe?g|gif|png|webp|svg|mp[34]|mov|zip|exe|webm|wav)$", p.path, re.IGNORECASE):
        return None
    if re.search(r"/(?:logout|unsubscribe|optout|verify-email)(?:/|$)", unquote(p.path), re.IGNORECASE):
        return None
    if any(PRIVATE.search(key) for key, _ in parse_qsl(p.query, keep_blank_values=True)):
        return None
    query = []
    for item in p.query.split("&"):
        name = unquote(item.partition("=")[0]).lower()
        if item and not name.startswith("utm_") and name not in TRACKING:
            query.append(item)
    path = p.path or "/"
    # LessWrong permalinks use a stable ID, with an optional human-readable slug.
    if host in {"www.lesswrong.com", "lesswrong.com"}:
        match = re.fullmatch(r"/posts/([a-zA-Z0-9]+)(?:/[^/]*)?/?", path)
        if match and not query:
            return "https://www.lesswrong.com/posts/" + match[1]
    return p._replace(netloc=host, path=path, query="&".join(query), fragment="").geturl()


def references(data, expected):
    count = 0
    for line in data.split(b"\n"):
        if not line.startswith(POST.encode()) or not line.endswith(END.encode()):
            continue
        count += 1
        pending = [json.loads(line[len(POST):-len(END)])]
        while pending:
            post = pending.pop()
            identity = post["post_id"]
            if not numeric_id(identity):
                raise ValueError("invalid post ID")
            pending.extend(post[k] for k in ("quote_post", "reply_post") if k in post)
            for raw in post.get("links", []) + post.get("article", {}).get("links", []):
                if url := canonical(raw):
                    yield url, identity, raw
    if count != expected:
        raise ValueError("unexpected post count")


def connect(path):
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS days(path TEXT PRIMARY KEY, sha TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS refs(day TEXT, post TEXT, url TEXT, original TEXT,
            PRIMARY KEY(day,post,url));
        CREATE INDEX IF NOT EXISTS by_url ON refs(url);
        CREATE TABLE IF NOT EXISTS pages(url TEXT PRIMARY KEY, host TEXT, attempts INTEGER DEFAULT 0,
            due INTEGER DEFAULT 0, status TEXT DEFAULT 'queued', filename TEXT, title TEXT,
            summary TEXT, sha TEXT, podcast TEXT, committed INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS cooldown(host TEXT PRIMARY KEY, until INTEGER);
    """)
    return db


def discover(db, checkout, ref=None):
    """Incrementally replace changed days in one transaction at a single Git commit."""
    ref = ref or git_head(checkout)
    catalog = read_file(checkout, ref, "posts/catalog.json")
    if catalog["schema"] != SCHEMA:
        raise ValueError("unexpected catalog schema")
    known = dict(db.execute("SELECT path,sha FROM days"))
    changed = 0
    with db:
        for entry in [*catalog["days"], catalog["undated_reposts"]]:
            name = entry["path"]
            if not re.fullmatch(r"(?:\d{4}-\d{2}-\d{2}|undated-reposts)\.md", name):
                raise ValueError("invalid post path")
            if known.pop(name, None) == entry["sha256"]:
                continue
            data = read_file(checkout, ref, "posts/" + name, raw=True)
            if digest(data) != entry["sha256"]:
                raise ValueError("post digest mismatch")
            db.execute("DELETE FROM refs WHERE day=?", (name,))
            for url, identity, original in references(data, entry["rows"]):
                db.execute("INSERT OR IGNORE INTO refs VALUES(?,?,?,?)", (name, identity, url, original))
                db.execute("INSERT OR IGNORE INTO pages(url,host) VALUES(?,?)", (url, urlsplit(url).hostname))
            db.execute("INSERT OR REPLACE INTO days VALUES(?,?)", (name, entry["sha256"]))
            changed += 1
        for name in known:
            db.execute("DELETE FROM refs WHERE day=?", (name,))
            db.execute("DELETE FROM days WHERE path=?", (name,))
    return ref, changed
