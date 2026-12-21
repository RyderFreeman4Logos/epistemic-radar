"""Collect linked documents separately from the rolling publisher. Log counts only."""

import argparse
import logging
import os
import re
import signal
import time
from collections import Counter, defaultdict
from pathlib import Path
from subprocess import SubprocessError
from tempfile import NamedTemporaryFile

from .article_fetch import Refused, download, extract, filename
from .article_links import canonical, connect, discover
from .post_markdown import single_line
from .sync_corpus import digest


def store(db, folder, url, title, summary, text, podcast=None):
    name = filename(title, url)
    dest = folder / name
    if folder.is_symlink() or dest.parent.is_symlink() or dest.is_symlink():
        raise ValueError("unsafe archive destination")
    dest.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    # Keep untrusted text inert, including embedded images and HTML.
    body = "\n".join("> " + single_line(line) if line.strip() else ">" for line in text.splitlines())
    data = f"# {single_line(title)}\n\n<{url}>\n\n{body}\n".encode()
    with NamedTemporaryFile(dir=dest.parent, suffix=".tmp") as f:
        f.write(data)
        f.flush()
        try:
            os.link(f.name, dest)
        except FileExistsError:
            if dest.read_bytes() != data:
                raise Refused("archive-conflict")
    with db:
        db.execute("""UPDATE pages SET status='saved',filename=?,title=?,summary=?,sha=?,podcast=?
                      WHERE url=?""", (name, title, summary, digest(data), podcast, url))


def schedule(db, now):
    # One request per site per batch. Include both recent discoveries and older retries.
    return db.execute("""
        WITH candidates AS (
          SELECT p.url, p.host, p.attempts, max(CASE WHEN day GLOB '2*' THEN day END) AS recent,
                 count(DISTINCT post) AS mentions, p.due
          FROM pages p JOIN refs USING(url) LEFT JOIN cooldown USING(host)
          WHERE p.status != 'saved' AND p.due<=? AND coalesce(until,0)<=?
          GROUP BY p.url
        ), ranked AS (
          SELECT *, row_number() OVER (
             PARTITION BY host ORDER BY attempts, mentions DESC, recent DESC, url) AS place
          FROM candidates
        )
        SELECT url, attempts FROM ranked WHERE place=1
        ORDER BY mentions DESC, recent DESC, due, url LIMIT 48
    """, (now, now)).fetchall()


def expired(*_):
    raise TimeoutError


def capture(db, folder):
    from lxml.etree import LxmlError
    from urllib3.exceptions import HTTPError

    signal.signal(signal.SIGALRM, expired)
    stop = time.monotonic() + 100
    counts = Counter()
    for url, attempts in schedule(db, time.time()):
        if time.monotonic() >= stop:
            break
        # A killed parser must not pin the next run to the same first URL.
        with db:
            db.execute("UPDATE pages SET status='fetching',due=? WHERE url=?", (int(time.time()) + 900, url))
        visited = []

        def reserve(host, visited=visited):
            if host in visited:
                visited.append(host)
                return
            now = int(time.time())
            row = db.execute("SELECT until FROM cooldown WHERE host=?", (host,)).fetchone()
            if row and row[0] > now:
                raise Refused("cooldown", row[0] - now)
            with db:
                db.execute("INSERT OR REPLACE INTO cooldown VALUES(?,?)", (host, now + 60))
            visited.append(host)

        try:
            signal.alarm(30)
            result = extract(*download(url, reserve))
        except (OSError, ValueError, SubprocessError, HTTPError, LxmlError, EOFError, OverflowError) as exc:
            status = exc.reason if isinstance(exc, Refused) else type(exc).__name__
            delay = exc.delay if isinstance(exc, Refused) else 0
        else:
            signal.alarm(0)
            try:
                store(db, folder, url, *result)
            except Refused as exc:
                status, delay = exc.reason, 86400
            else:
                counts["saved"] += 1
                continue
        finally:
            signal.alarm(0)
        counts[status] += 1
        now = int(time.time())
        delay = max(min(7 * 86400, delay), {"http-429": 3600, "http-403": 86400}.get(status, 0))
        retry = max(delay, min(86400 * 7, 900 * 4 ** min(attempts, 5)))
        with db:
            db.execute("UPDATE pages SET attempts=attempts+1, due=?,status=? WHERE url=?",
                       (now + retry, status, url))
            if delay and visited and status.startswith("http-"):
                db.execute("UPDATE cooldown SET until=max(until,?) WHERE host=?", (now + delay, visited[-1]))
    return counts


def pending(db, folder, manifest):
    """Emit only verified, machine-owned archive paths that have not been committed."""
    with manifest.open("wb") as target:
        for url, title, name, sha in db.execute(
            "SELECT url,title,filename,sha FROM pages WHERE status='saved' AND committed=0"
        ):
            path = folder / name
            if (filename(title, url) != name or path.parent.is_symlink() or path.is_symlink()
                    or digest(path.read_bytes()) != sha):
                raise ValueError("unverified archive entry")
            target.write(f"{folder.name}/{name}\0".encode())


def render(db, output):
    """Render only metadata derived from the current references. Never read the private tree."""
    sites = defaultdict(list)
    for url, host, name, title, summary, sha, podcast in db.execute("""
        SELECT url,host,filename,title,summary,sha,podcast FROM pages
        WHERE status='saved' AND EXISTS (SELECT 1 FROM refs WHERE refs.url=pages.url)
        ORDER BY host,title,url"""):
        if canonical(url) != url or not name.startswith(host + "/") or filename(title, url) != name:
            raise ValueError("invalid article path")
        refs = db.execute("SELECT DISTINCT post FROM refs WHERE url=? ORDER BY post", (url,))
        sources = " · ".join(f"[{key}](https://x.com/i/status/{key})" for key, in refs)
        label = single_line(title)
        card = [f"# {label}", "", f"<{url}>", "", "摘要 · 网站简介或正文摘录", "", f"> {single_line(summary)}",
                "", f"提及这篇文章的推文 · {sources}", ""]
        if podcast:
            if not re.fullmatch("[a-f0-9]{64}", podcast):
                raise ValueError("invalid podcast reference")
            card += [f"[英文全文](../../podcasts/{podcast}/en.md) · [中文全文](../../podcasts/{podcast}/zh.md)", ""]
        card += [f"归档文件 SHA-256 `{sha}`", ""]
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(card))
        sites[host].append(f"- [{label}]({path.name})")
    output.mkdir(parents=True, exist_ok=True)
    size = sum(map(len, sites.values()))
    index = ["# 推文提到的文章", "", f"已提取 {size} 篇，按网站归类。每篇附摘要和提及它的推文。摘录可能不完整，外部文字仅供查证。", ""]
    for host, entries in sites.items():
        (output / host / "README.md").write_text(f"# {host}\n\n" + "\n".join(entries) + "\n")
        index.append(f"- [{host}]({host}/README.md) · {len(entries)}")
    (output / "README.md").write_text("\n".join(index) + "\n")
    return size


def main():
    logging.disable(logging.CRITICAL)
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("checkout", "database", "archive", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--snapshot")
    args = parser.parse_args()
    db = connect(args.database)
    ref, changed = discover(db, args.checkout, args.snapshot)
    results = capture(db, args.archive)
    pending(db, args.archive, args.output.parent / "manifest")
    saved = render(db, args.output)
    total, = db.execute("SELECT count(DISTINCT url) FROM refs").fetchone()
    print(f"snapshot={ref} changed={changed} saved={saved}/{total} batch={dict(results)}")


if __name__ == "__main__":
    main()
