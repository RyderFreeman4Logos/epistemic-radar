"""Keep captured X discussion order and relations, sharing identical tweet bodies."""

import hashlib
import posixpath
import re

STATUS = re.compile(
    r"(?<![\w/:=?&.@-])https?://(?:(?:www|mobile|m)\.)?(?:x|twitter)\.com/"
    r"(?:\w{1,20}|i/web)/status(?:es)?/([0-9]{1,30})(?!\w)", re.ASCII | re.IGNORECASE,
)
ID = re.compile(r"- ID:[ \t]+(`?)([0-9]{1,30})\1[ \t]*")
HEADING = re.compile(
    r"(?:(>+) )?(?:#{3,4} (?:<a id=\"tweet-([0-9]+)\"></a>)?[TQL][0-9]+"
    r"|# Post by|## (?:Quoted|Linked|Retweeted) post by) @\w* \(.*\)"
)
RELATION = re.compile(
    r"(?:>+ )?(?:\*\*(?:(?:Quoted|Retweeted|Linked) reply chain |Additional context for )"
    r"|(?:Reply to|Quotes): https?://)"
)
LOCAL_LINK = re.compile(r"(?:\]\(|\b(?:src|href)=[\"'])(?!<?https?://)|^\[[^\n\]]+\]:", re.IGNORECASE | re.MULTILINE)
MARKER = "<!-- radar-tweet"
LINK = re.compile(r"\[推文 ([0-9]+) 正文\]\(([^)]+)\) <!-- radar-tweet (lf|crlf) -->")


def references(text: str) -> set[str]:
    """Include mentions and missing parents, even in older unstructured captures."""
    ids = set(STATUS.findall(text))
    for line in text.split("\n"):
        if match := ID.fullmatch(line.lstrip("> \t").removesuffix("\r")):
            ids.add(match[2])
    return ids


def _bodies(lines):
    for i, line in enumerate(lines):
        heading = HEADING.fullmatch(line.removesuffix("\r"))
        if not heading or i + 3 >= len(lines):
            continue
        quote = heading[1] or ""
        prefix = quote + " " if quote else ""
        if lines[i + 1].removesuffix("\r") != quote or not lines[i + 2].startswith(prefix):
            continue
        match = ID.fullmatch(lines[i + 2][len(prefix):].removesuffix("\r"))
        if not match or heading[2] not in (None, match[2]):
            continue
        start = i + 3
        url_label = prefix + "- URL: "
        metadata = (url_label, prefix + "- Depth: ", prefix + "- Incoming: ", prefix + "- Outgoing: ")
        while start < len(lines) and lines[start].startswith(metadata):
            if lines[start].startswith(url_label):
                status = STATUS.match(lines[start][len(url_label):])
                if status and status[1] != match[2]:
                    break
            start += 1
        if start == len(lines) or lines[start].removesuffix("\r") != quote:
            continue
        start += 1
        end = start
        while end < len(lines):
            current = lines[end].removesuffix("\r")
            if (HEADING.fullmatch(current) or RELATION.match(current)
                    or (current != quote and not current.startswith(prefix))
                    or (current == prefix + "---" and end + 2 < len(lines)
                        and HEADING.fullmatch(lines[end + 2].removesuffix("\r")))):
                break
            end += 1
        while end > start and lines[end - 1].removesuffix("\r") == quote:
            end -= 1
        if start < end:
            yield start, end, quote, match[2]


def _path(key, sha):
    return f"captures/_tweets/{key[-2:].zfill(2)}/{key}--{sha}.md"


def _directory(article):
    parts = article.split("/")
    if (len(parts) not in (3, 4) or parts[0] != "captures" or parts[1] == "_tweets"
            or not article.endswith(".md") or "\\" in article or "\0" in article
            or any(part in ("", ".", "..") for part in parts)):
        raise ValueError("invalid capture path")
    return posixpath.dirname(article)


def _title(key):
    return f"# [推文 {key}](https://x.com/i/status/{key})\n\n"


def pack(text: str, *, article: str, emit) -> str:
    directory = _directory(article)
    if MARKER in text:
        raise ValueError("reserved tweet marker in capture")
    lines = text.split("\n")
    emitted = set()
    result = []
    offset = 0
    for start, end, quote, key in _bodies(lines):
        prefix = quote + " " if quote else ""
        raw = lines[start:end]
        if quote:
            # The renderer writes bare quote marks on empty lines. Leave other encodings inline.
            if any(line.startswith(prefix) and not line[len(prefix):].rstrip("\r") for line in raw):
                continue
            raw = [line[len(prefix):] if line.startswith(prefix) else line[len(quote):] for line in raw]
        body = "\n".join(raw).removesuffix("\r")
        if LOCAL_LINK.search(body):
            continue
        mode = "lf"
        if "\r\n" in body and body.count("\r\n") == body.count("\n"):
            body = body.replace("\r\n", "\n")
            mode = "crlf"
        data = (_title(key) + body + "\n").encode()
        path = _path(key, hashlib.sha256(data).hexdigest())
        if path not in emitted:
            emit(path, data)
            emitted.add(path)
        relative = posixpath.relpath(path, directory)
        result.extend(lines[offset:start])
        result.append(f"{prefix}[推文 {key} 正文]({relative}) {MARKER} {mode} -->"
                      + ("\r" if lines[end - 1].endswith("\r") else ""))
        offset = end
    result.extend(lines[offset:])
    return "\n".join(result)


def _links(lines, article):
    directory = _directory(article)
    remaining = sum(line.count(MARKER) for line in lines)
    links = []
    for start, end, quote, key in _bodies(lines):
        line = lines[start].removesuffix("\r")
        if MARKER not in line:
            continue
        prefix = quote + " " if quote else ""
        link = LINK.fullmatch(line.removeprefix(prefix))
        if not link or link[1] != key or end != start + 1:
            raise ValueError("invalid tweet marker")
        match = re.search(r"--([0-9a-f]{64})\.md\Z", link[2])
        if not match or posixpath.relpath(_path(key, match[1]), directory) != link[2]:
            raise ValueError("invalid tweet path")
        links.append((start, quote, key, match[1], link[3]))
        remaining -= 1
    if remaining:
        raise ValueError("unexpected tweet marker")
    return links


def packed_sidecars(text: str, *, article: str) -> dict[str, str]:
    """Map validated repository paths to IDs. Only unpack verifies the bytes."""
    return {_path(key, sha): key for _, _, key, sha, _ in _links(text.split("\n"), article)}


def unpack(text: str, *, article: str, read) -> str:
    lines = text.split("\n")
    for start, quote, key, sha, mode in _links(lines, article):
        data = read(_path(key, sha))
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError("tweet digest mismatch")
        blob = data.decode()
        if not blob.startswith(_title(key)) or not blob.endswith("\n") or MARKER in blob:
            raise ValueError("invalid tweet body")
        body = blob[len(_title(key)):-1]
        if not body:
            raise ValueError("empty tweet body")
        if mode == "crlf":
            body = body.replace("\n", "\r\n")
        if quote:
            body = "\n".join(quote + (" " if line not in ("", "\r") else "") + line
                             for line in body.split("\n"))
        lines[start] = body + ("\r" if lines[start].endswith("\r") else "")
    return "\n".join(lines)
