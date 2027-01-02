"""Lossless public Markdown bundles for manually requested articles."""

import argparse
import json
import re
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

from . import capture_tweets as tweets
from .article_fetch import article_slug
from .article_links import PRIVATE
from .replay_timeline import public_url

KEY = re.compile(r"[0-9a-f]{32}(?:[0-9a-f]{32})?")
SOURCE = re.compile(r"(?im)^[ \t]*Source:[ \t]*(https?://\S+)[ \t\r]*$")
SECRET = re.compile(
    rb"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|"
    rb"\b(?:gh[pousr]_[a-zA-Z0-9]{35,}|github_pat_[a-zA-Z0-9_]{55,}|"
    rb"sk-(?:proj-)?[A-Za-z0-9_-]{40,}|[0-9]{8,12}:AA[A-Za-z0-9_-]{33})\b|"
    rb"https?://[^\s/?#@]{1,128}:[^\s/?#@]{1,128}@"
)
SEPARATOR = b"\n\n---\n\n"


def safe_name(name):
    parts = name.split("/")
    if (any(part in {"", ".", ".."} or part.casefold().startswith(".git") for part in parts)
            or "\\" in name or any(ord(c) < 32 or ord(c) == 127 for c in name)):
        raise ValueError("unsafe capture path")
    return name


def load_files(folder):
    """Do not walk symlinks or accept bot state, configs or unrelated files."""
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("unsafe capture root")
    files = {}
    for file in sorted(folder.rglob("*")):
        if file.is_symlink():
            raise ValueError("symlink in capture")
        if file.is_dir() or file.name == ".gitignore":
            continue
        if not file.is_file() or file.stat().st_nlink != 1 or file.stat().st_size > 90 * 1024**2:
            raise ValueError("invalid capture file")
        name = safe_name(file.relative_to(folder).as_posix())
        if file.suffix.lower() not in {
            ".md", ".markdown", ".txt", ".json", ".jpg", ".jpeg", ".gif", ".png",
            ".webp", ".pdf", ".docx", ".epub",
        }:
            raise ValueError("unexpected file type")
        raw = file.read_bytes()
        if raw.startswith(b"version https://git-lfs.github.com/spec/v1\n"):
            raise ValueError("unresolved LFS pointer")
        files[name] = raw
    return files


PARAMS = re.compile(r"([?&#])([a-zA-Z0-9._%+-]{1,80})=([^&\s<>#)\]]+)")


ASSIGNMENT = re.compile(
    rb"""(?i)(?:password|api_key|access_token|auth_token)[ \t]*=[ \t]*["']?[\w.+/=-]{16,}"""
    rb"""|(?i:\bAuthorization:[ \t]*Bearer[ \t]+[\w.+/=-]{12,})"""
)
PRIVATE_PAGE = re.compile(rb"https?://(?:chatgpt\.com/c/|mail\.google\.com/)[^\s<>\])]+", re.IGNORECASE)


def public_files(files):
    """Mask access credentials in the public copy only. Never rewrite the bot's source."""

    def redact(match):
        if PRIVATE.search(unquote(match[2])):
            return match[1] + match[2] + "=REDACTED"
        return match[0]

    def safe_token(match):
        # Hyphenated URL slugs occasionally start with 'sk-'.
        if (match[0].startswith(b"sk-") and match[0].count(b"-") >= 4
                and match[0].islower() and re.search(rb"https?://[^\s]+$", match.string[max(0,match.start()-512):match.start()])):
            return match[0]
        return b"REDACTED"

    result = {}
    for name, raw in files.items():
        if SECRET.search(name.encode()) or ASSIGNMENT.search(name.encode()) or b"PRIVATE KEY-----" in raw:
            raise ValueError("possible credential in attachment")
        if name.lower().endswith((".md", ".txt", ".json", ".markdown")):
            raw = PARAMS.sub(redact, SECRET.sub(safe_token, raw).decode()).encode()
            raw = ASSIGNMENT.sub(b"REDACTED", PRIVATE_PAGE.sub(b"REDACTED", raw))
        elif SECRET.search(raw):
            raise ValueError("possible credential in binary attachment")
        result[name] = raw
    return result


def public_origin(url):
    if not public_url(url) or len(url.encode()) > 8192:
        raise ValueError("private source")
    parsed = urlsplit(url)
    host = parsed.hostname.lower().rstrip(".")
    if ((host in {"chatgpt.com", "chat.openai.com"} and not parsed.path.startswith("/share/"))
            or host == "mail.google.com"
            or any(PRIVATE.search(k) and v != "REDACTED" for k,v in parse_qsl(parsed.query))):
        raise ValueError("private source")
    return url


def source_of(files, main):
    # Only used for the pinned historical import. New requests supply the actual URL.
    for name in dict.fromkeys(["summary.md", main, *files]):
        if name not in files or not name.endswith((".md", ".txt")):
            continue
        match = SOURCE.search(files[name].decode("utf-8", "replace"))
        if match and public_url(match[1]):
            return public_origin(match[1])
    return None


def primary(files):
    def rank(name):
        return (name == "summary.md", not name.endswith(".md"), "/" in name,
                name.endswith(("_zh.md", ".zh.md")), name)
    return min((n for n in files if n.endswith((".md", ".txt"))), key=rank)


def compile_capture(key, folder, emit, origin=None):
    if not KEY.fullmatch(key):
        raise ValueError("invalid key")
    files = public_files(load_files(folder))
    main = primary(files)
    source = public_origin(origin) if origin else source_of(files, main)
    site = urlsplit(source).hostname.encode("idna").decode("ascii") if source else "legacy"
    if site in {"twitter.com", "mobile.twitter.com", "www.twitter.com", "www.x.com"}:
        site = "x.com"
    title = Path(main).stem
    if title in {"article", "summary", "index", "README"}:
        title = next((line[2:].strip()[:120] for line in files[main][:2048].decode(
            errors="replace").splitlines() if line.startswith("# ")), "article")
    slug = article_slug(title)
    prefix = f"captures/{site}/{slug}--{key[:16]}"
    summary = files.pop("summary.md", None) if main != "summary.md" else None
    bundle = len(files) > 1
    path = prefix + ("/README.md" if bundle and "README.md" not in files
                     else "/" + main if bundle else ".md")
    mapping = []
    ids = tweets.references((summary or b"").decode())
    if source:
        ids.update(tweets.references(source))
    bodies = set()
    for name, data in files.items():
        target = path if name == main else f"{prefix}/{name}"
        raw = data
        if name.endswith((".md", ".txt")):
            text = raw.decode("utf-8")
            ids.update(tweets.references(text))
            if name == main and name.endswith(".md") and ids:
                packed = tweets.pack(text, article=target, emit=emit)
                bodies.update(tweets.packed_sidecars(packed, article=target))
                data = packed.encode()
        if name == main and summary is not None:
            data = summary + SEPARATOR + data
        emit(target, data)
        mapping.append([name, sha256(raw).hexdigest()])
    return {
        "path": path, "main": main, "files": mapping, "summary": [len(summary), sha256(summary).hexdigest()] if summary is not None else None,
        "ids": sorted(ids), "bodies": sorted(bodies),
    }


def unpack_capture(record, read):
    """Recover complete files from one committed capture, without a network request."""
    path = safe_name(record["path"])
    base = path.rsplit("/", 1)[0]
    if not path.startswith("captures/"):
        raise ValueError("outside archive")
    for name, expected in record["files"]:
        safe_name(name)
        if name == record["main"]:
            data = read(path)
            if record["summary"]:
                size, signature = record["summary"]
                if (sha256(data[:size]).hexdigest() != signature
                        or data[size:size + len(SEPARATOR)] != SEPARATOR):
                    raise ValueError("invalid summary boundary")
                yield "summary.md", data[:size]
                data = data[size + len(SEPARATOR):]
            if record["bodies"]:
                text = data.decode()
                if sorted(tweets.packed_sidecars(text, article=path)) != record["bodies"]:
                    raise ValueError("incorrect list of tweet bodies")
                data = tweets.unpack(text, article=path, read=read).encode()
        else:
            data = read(f"{base}/{name}")
        if sha256(data).hexdigest() != expected:
            raise ValueError("article reconstruction failed")
        yield name, data


def indexes(records):
    """One archive row per submission. A reference is not evidence of a saved body."""
    sites = defaultdict(list)
    lookup = defaultdict(list)
    refs = defaultdict(set)
    for key, record in sorted(records.items()):
        path = safe_name(record["path"])
        site, leaf = path.split("/", 2)[1:]
        title = leaf.split("/")[0].rsplit("--", 1)[0]
        if record.get("recovered_from") == "article.md":
            title = article_slug(Path(record["main"]).stem)
        sites[site].append(f"- [{title}]({leaf})")
        detail = json.dumps(record, ensure_ascii=False, separators=(",", ":"))
        lookup[key[:2]].append(f"{key}\t{path}\t{detail}")
        for identity in record["ids"]:
            refs[identity].add(("context", path))
        for sidecar in record["bodies"]:
            refs[Path(sidecar).name.split("--")[0]].add(("body", sidecar))
    index = ["# 手动抓取的文章", "", f"共 {len(records)} 份。按站点浏览，或[按推文 ID 查找上下文](../docs/manual-captures.md)。", ""]
    for host, lines in sorted(sites.items()):
        index.append(f"- [{host}]({host}/README.md) · {len(lines)}")
        yield f"captures/{host}/README.md", [f"# {host}", "", *sorted(lines)]
    yield "captures/README.md", index
    for shard, lines in lookup.items():
        yield f"captures/lookup-{shard}.tsv", lines
    by_id = defaultdict(list)
    for identity in sorted(refs):
        for kind, target in sorted(refs[identity]):
            by_id[identity[-2:].zfill(2)].append(f"{identity}\t{kind}\t{target}")
    for shard, lines in by_id.items():
        yield f"captures/tweets-{shard}.tsv", lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("find").add_argument("status")
    restore = commands.add_parser("restore")
    restore.add_argument("key")
    restore.add_argument("destination", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    if args.command == "find":
        match = tweets.STATUS.fullmatch(re.split(r"[?#]", args.status)[0].rstrip("/"))
        identity = match[1] if match else args.status
        if not re.fullmatch("[0-9]{1,30}", identity):
            parser.error("expected a numeric post ID or status URL")
        shard = identity[-2:].zfill(2)
        for file in [root / f"captures/tweets-{shard}.tsv", root / f"posts/lookup-{shard}.tsv"]:
            if file.is_file():
                for line in file.read_text().splitlines():
                    key, _, rest = line.partition("\t")
                    if key == identity:
                        print(rest if file.parent.name == "captures" else "timeline\tposts/" + rest)
        return
    if not KEY.fullmatch(args.key) and not re.fullmatch("[a-f0-9]{16}", args.key):
        parser.error("expected a capture key or its 16-character filename suffix")
    index = root / f"captures/lookup-{args.key[:2]}.tsv"
    rows = index.read_text().split("\n") if index.is_file() else []
    matches = [line.split("\t", 2)[2] for line in rows
               if line.startswith(args.key) and (len(args.key) == 16 or line.startswith(args.key + "\t"))]
    if len(matches) > 1:
        parser.error("ambiguous suffix, use the full key from the lookup index")
    if matches:
        raw = matches[0]

        def read(name):
            path = root / safe_name(name)
            if path.resolve() != path:
                raise ValueError("unsafe archive path")
            return path.read_bytes()

        files = dict(unpack_capture(json.loads(raw), read))
        args.destination.mkdir(mode=0o700)
        for name, data in files.items():
            dest = args.destination / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as stream:
                stream.write(data)
        return
    parser.error("capture not found")


if __name__ == "__main__":
    main()
