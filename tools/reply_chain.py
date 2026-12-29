"""Read replies and quotations from the local compact Markdown archive."""

import argparse
import json
import re
from collections import defaultdict
from datetime import UTC, date, datetime
from heapq import heapify, heappop, heappush
from pathlib import Path
from zoneinfo import ZoneInfo

from . import freshness, post_markdown as md
from .context_graph import DEFAULT_DEPTH, MAX_DEPTH, has_body, targets, validate_depth, walk
from .sync_corpus import POST, TIMEZONE, digest


def load(directory):
    """Load and flatten the entire verified archive, including inline posts."""
    return _load(directory, None)[0]


def _load(directory, day):
    raw = (directory / "catalog.json").read_bytes()
    catalog = json.loads(raw)
    locations = {}
    rows = {}
    roots = None
    for entry in [*catalog["days"], catalog["undated_reposts"]]:
        name = entry["path"]
        if Path(name).name != name or not name.endswith(".md"):
            raise ValueError("unexpected Markdown path")
        data = (directory / name).read_bytes()
        if digest(data) != entry["sha256"]:
            raise ValueError("archive changed or failed checksum")
        pending = md.read_rows(data)
        if len(pending) != entry["rows"]:
            raise ValueError("incorrect row count")
        if day and entry.get("date") == day:
            roots = [row["post_id"] for row in pending]
        headings = md.post_locations(data, pending, legacy="lookup" not in catalog)
        while pending:
            row = pending.pop()
            identity = row["post_id"]
            if identity in rows:
                raise ValueError(f"duplicate post body for {identity}")
            line = headings.get(identity)
            locations[identity] = (entry.get("date"), f"posts/{name}#L{line}" if line else None)
            rows[identity] = row
            for key in ("quote_post", "reply_post"):
                if key in row:
                    pending.append(row.pop(key))
    if day and roots is None:
        raise ValueError(f"no archive entry for {day}")
    return rows, roots, locations, raw


def thread(rows, url):
    """Legacy API for a single linear reply chain without quotes."""
    match = POST.fullmatch(url)
    if not match:
        raise ValueError("provide an X or Twitter status URL")
    seen = set()
    result = []
    while match:
        identity = match[1]
        if identity in seen:
            raise ValueError("reply cycle")
        seen.add(identity)
        row = rows.get(identity)
        if not row:
            return list(reversed(result)), identity
        result.append(row)
        if "reply_to" not in row:
            break
        match = POST.fullmatch(row["reply_to"])
        if not match:
            raise ValueError("invalid parent link")
    return list(reversed(result)), None


def _components(parents, children):
    """Find strongly connected components without recursion on large days."""
    seen = set()
    finished = []
    for root in parents:
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if done:
                finished.append(node)
            elif node not in seen:
                seen.add(node)
                stack.append((node, True))
                stack.extend((parent, False) for parent in parents[node])
    component = {}
    for root in reversed(finished):
        stack = [root]
        while stack:
            node = stack.pop()
            if node not in component:
                component[node] = root
                stack.extend(children[node])
    return component


def _order(rows, ids, edges):
    parents = {pid: set() for pid in ids}
    children = defaultdict(set)
    for edge in edges:
        if edge["status"] == "available":
            source, target = edge["source"], edge["target"]
            parents[source].add(target)
            children[target].add(source)
    component = _components(parents, children)
    for edge in edges:
        source, target = edge["source"], edge["target"]
        if edge["status"] == "available" and component[source] == component[target]:
            # Drop only the ordering constraint. Both posts and the edge remain visible.
            edge["cycle"] = True
            parents[source].discard(target)
            children[target].discard(source)

    def priority(pid):
        stamp = rows[pid].get("posted_at")
        time = (
            datetime.fromisoformat(stamp) if stamp else datetime.max.replace(tzinfo=UTC)
        )
        if time.tzinfo is None:
            raise ValueError(f"post {pid} has no time zone")
        return time, int(pid), pid

    # Choose the earliest available post each time, including newly ready replies.
    ready = [priority(pid) for pid in ids if not parents[pid]]
    heapify(ready)
    while ready:
        pid = heappop(ready)[-1]
        yield pid
        for child in children[pid]:
            parents[child].remove(pid)
            if not parents[child]:
                heappush(ready, priority(child))


def author_discussion(rows, roots):
    """Find the original speakers' later contributions through either edge type."""
    children = defaultdict(set)
    for pid, row in rows.items():
        for _, parent in targets(row):
            children[parent].add(pid)
    by_author = defaultdict(set)
    for pid in roots:
        if pid in rows:
            actor = rows[pid]["author"].get("id")
            if not actor:
                raise ValueError(f"cannot identify the author of {pid}")
            by_author[actor].add(pid)
    selected = set(roots)
    for actor, seen in by_author.items():
        stack = list(seen)
        while stack:
            for child in children[stack.pop()] - seen:
                seen.add(child)
                stack.append(child)
                if rows[child]["author"].get("id") == actor:
                    selected.add(child)
    return list(dict.fromkeys(roots)) + sorted(selected.difference(roots), key=int)


def conversation(rows, roots, depth=DEFAULT_DEPTH):
    """Build a flat, ordered view. Roots are post IDs, not URLs."""
    roots = list(dict.fromkeys(roots))
    distances, edges = walk(rows, roots, depth=depth)
    missing = [pid for pid in roots if pid not in distances or not has_body(rows[pid])]
    for pid in distances:
        row = rows[pid]
        for key in ("post_url", "reply_to", "quotes"):
            if key != "post_url" and key not in row:
                continue
            match = POST.fullmatch(row[key])
            if not match or (key == "post_url" and match[1] != pid):
                raise ValueError(f"invalid {key} for {pid}")
    posts = [rows[pid] for pid in _order(rows, distances, edges)]
    truncated = any(e["status"] == "limit" for e in edges)
    incomplete = bool(missing) or any(
        e["status"] == "missing" or e.get("cycle") for e in edges
    )
    return {
        "schema": "radar-reply-chain-v1",
        "roots": roots,
        "depth": depth,
        "missing_roots": missing,
        "complete": not (truncated or incomplete),
        "truncated": truncated,
        "has_gaps": incomplete,
        "posts": posts,
        "distances": distances,
        "edges": edges,
    }


def _attach_evidence(view, rows, locations, directory, catalog):
    clocks = freshness.read_snapshot(directory, json.loads(catalog))
    view["snapshot"] = {
        "posts_commit": freshness.revision(catalog, directory),
        "catalog_sha256": digest(catalog),
        "timezone": TIMEZONE,
        "as_of_day": clocks.get("as_of_day"),
    }
    sources = {}
    actors = set()
    keys = [*view["roots"], *view["distances"]]
    keys.extend(e["target"] for e in view["edges"] if e["status"] == "missing")
    for pid in dict.fromkeys(keys):
        row = rows.get(pid, {})
        actor = row.get("author", {}).get("id")
        if isinstance(actor, str) and re.fullmatch(r"[0-9]{1,30}", actor):
            actors.add(actor)
        else:
            actor = None
        posted = row.get("posted_at")
        day = datetime.fromisoformat(posted).astimezone(ZoneInfo(TIMEZONE)).date().isoformat() if posted else None
        archive_day, location = locations.get(pid, (None, None))
        window = clocks["days"].get(day, {}).get("authors", {}).get(actor, {})
        sources[pid] = {
            "url": f"https://x.com/i/status/{pid}", "location": location,
            "archive_day": archive_day, "posted_day": day,
            "author_id": actor, "window_complete": window.get("complete"),
        }
    view["sources"] = sources
    view["authors"] = freshness.latest_by_author(clocks, sorted(actors), int(datetime.now(UTC).timestamp()))


def _clock_text(clock):
    stamp = clock.get("utc", "未知")
    return stamp + ("（超过 6 小时）" if clock["state"] == "stale" else "")


def _markdown_name(row):
    author = row["author"]
    handle = author.get("handle")
    name = author.get("name") or handle or "未署名作者"
    if handle:
        name = f"{name}（@{handle}）" if name != handle else f"@{handle}"
    return md.single_line(name)


def _speaker_key(row):
    author = row.get("author") or {}
    if identity := author.get("id"):
        return "id", str(identity)
    if handle := author.get("handle"):
        return "handle", handle.casefold()
    # A shared display name alone does not establish that two accounts are the same.
    return "post", row["post_id"]


def _audio_names(posts):
    """Assign unique spoken names in reading order, never editing the archived profiles."""
    profiles = {}
    keys = {}
    for row in posts:
        key = keys[row["post_id"]] = _speaker_key(row)
        author = row.get("author") or {}
        name, handle = profiles.get(key, ("", ""))
        candidate = _speech(author.get("name"))
        if not name and any(c.isalpha() for c in candidate):
            name = candidate
        profiles[key] = name, handle or _speech(author.get("handle"))

    owners = defaultdict(set)
    for key, (name, _) in profiles.items():
        owners[name.casefold()].add(key)
    labels = {}
    introductions = {}
    stems = "甲乙丙丁戊己庚辛壬癸"
    for key, (name, handle) in profiles.items():
        ambiguous = len(owners[name.casefold()]) > 1
        simple = re.fullmatch(r"[\u3400-\u9fff]{1,8}|[A-Za-z][a-z]{1,7}", name)
        if (
            simple
            and not ambiguous
            and not name.startswith("发言人")
            and name != "自己"
        ):
            labels[key] = name
            continue
        i = len(introductions)
        label = f"发言人{stems[i]}" if i < len(stems) else f"第{i + 1}位发言人"
        labels[key] = label
        if name:
            description = f"署名“{name}”"
            if ambiguous and handle:
                description += f"、账号为“{handle}”"
        elif handle and any(c.isalpha() for c in handle):
            description = f"账号为“{handle}”"
        else:
            description = "没有可朗读署名"
        introductions[label] = f"这位{description}的作者，下面称为{label}。"
    return {pid: labels[key] for pid, key in keys.items()}, introductions


def _relation(edge, speakers, numbers, audio):
    target = edge["target"]
    verb = "回复了" if edge["kind"] == "reply_to" else "引用了"
    if edge["status"] == "available":
        name = speakers[target]
        # Every spoken name identifies one speaker in this reading.
        if audio and name == speakers[edge["source"]]:
            name = "自己"
        number = numbers[target]
        label = f"{name}在第{number}条说的话" if audio else f"第 {number} 条 · {name}"
    elif edge["status"] == "limit":
        label = "一条超出本次阅读深度的推文" if audio else "达到深度上限，未展开"
    else:
        label = "一条本地缺失的推文" if audio else "本地缺失"
    if not audio:
        label = f"[{label}](<https://x.com/i/status/{target}>)"
    return verb + label


def _markdown_body(row):
    lines = []

    def quote(text):
        if text:
            lines.extend([*(f"> {md.literal(line)}" for line in text.splitlines()), ""])

    quote(row.get("text"))
    card = row.get("link_card", {})
    if title := card.get("title"):
        lines.extend([f"**链接预览 · {md.single_line(title)}**", ""])
    quote(card.get("description"))
    md.links_section("链接", row.get("links"), lines)
    md.media_section("媒体", row.get("media", ()), lines)
    if article := row.get("article"):
        lines.extend(
            [f"**文章 · {md.single_line(article.get('title', '无标题'))}**", ""]
        )
        if article.get("preview_text") and not article.get("text"):
            lines.extend(["仅有预览，正文未取得。", ""])
        quote(article.get("text") or article.get("preview_text"))
        md.links_section("文章链接", article.get("links"), lines)
        md.media_section("文章媒体", article.get("media", ()), lines)
    return lines or ["（没有可读正文）"]


SPOKEN_URL = re.compile(
    r"(?:https?://|www\.)[^\s<>，。！？、；：）】」』”’]+", re.IGNORECASE
)
MARKDOWN_LINK = re.compile(r"!?\[([^\]\n]*)\]\(<?https?://[^\s)]*\)", re.IGNORECASE)


def _speech(text):
    text = MARKDOWN_LINK.sub(r"\1", text or "")
    text = SPOKEN_URL.sub("", text).replace("<>", "")
    text = re.sub(r"(?<!\w)@(?=\w)", "", text)
    return " ".join(text.split())


def _audio_body(row):
    parts = []
    if text := _speech(row.get("text")):
        parts.append(f"“{text}”")
    card = row.get("link_card", {})
    preview = "。".join(
        filter(None, (_speech(card.get(key)) for key in ("title", "description")))
    )
    if preview:
        parts.append(f"链接预览写道，“{preview}”")
    article = row.get("article", {})
    if title := _speech(article.get("title")):
        parts.append(f"附文标题是《{title}》。")
    if text := _speech(article.get("text")):
        parts.append(f"附文写道，“{text}”")
    elif not article.get("text") and article.get("preview_text"):
        parts.append("附文仅有预览，正文未取得。")
        if text := _speech(article["preview_text"]):
            parts.append(f"预览写道，“{text}”")
    attachments = {}
    for item in (row, article):
        for media in item.get("media", ()):
            key = media.get("url") or media.get("thumbnail_url")
            alt = _speech(media.get("alt_text"))
            if key not in attachments or alt:
                video = media.get("type") in ("video", "gif", "animated_gif")
                attachments[key] = ("视频" if video else "图片", alt)
    for kind, alt in attachments.values():
        parts.append(
            f"{kind}说明写道，“{alt}”" if alt else f"另附{kind}，没有文字说明。"
        )
    return parts or ["这条没有可朗读的文字。"]


def render(view, *, audio=False):
    """Render the same ordered posts and edge statuses for readers or listeners."""
    posts = view["posts"]
    numbers = {row["post_id"]: i for i, row in enumerate(posts, 1)}
    if audio:
        speakers, introductions = _audio_names(posts)
    else:
        speakers = {row["post_id"]: _markdown_name(row) for row in posts}
    grouped = defaultdict(list)
    for edge in view["edges"]:
        grouped[edge["source"]].append(edge)
    roots = set(view["roots"])
    lines = [] if audio else ["# 回复与引用", ""]
    if not audio and "snapshot" in view:
        snapshot = view["snapshot"]
        version = snapshot["posts_commit"] or "SHA-256 " + snapshot["catalog_sha256"]
        lines.extend([f"归档快照 `{version}` · 按洛杉矶日期归档，时间以 UTC 显示。", ""])
        for actor, clocks in view["authors"].items():
            lines.append(f"- 账号 `{actor}` · 最近首页 {_clock_text(clocks['last_head'])}"
                         f" · 最新已归档发帖 {_clock_text(clocks['latest_post'])}")
        if any(s["author_id"] is None for s in view["sources"].values()):
            lines.append("- 未核实作者的帖子，账号采集时间未知。")
        lines.append("")
    missing = view["missing_roots"]
    if audio and missing:
        lines.append(f"本地缺少{len(missing)}条指定推文的正文。")
    elif missing:
        lines.extend(
            f"指定帖缺少正文 · <https://x.com/i/status/{pid}>" for pid in missing
        )
        lines.append("")
    if not posts and not view["missing_roots"]:
        lines.append("这一天没有收录推文。")
    for row in posts:
        pid = row["post_id"]
        number, speaker = numbers[pid], speakers[pid]
        edges = grouped[pid]
        relations = "，还".join(_relation(e, speakers, numbers, audio) for e in edges)
        cycle = any(e.get("cycle") for e in edges)
        if audio:
            # A cycle can refer to a speaker before their first numbered turn.
            for name in [
                speaker,
                *(speakers[e["target"]] for e in edges if e["status"] == "available"),
            ]:
                if introduction := introductions.pop(name, None):
                    lines.append(introduction)
            selected = (
                "也就是你指定的这条，"
                if len(roots) == 1 and pid in roots and number > 1
                else ""
            )
            intro = f"第{number}条，{selected}{speaker}"
            body = _audio_body(row)
            if not relations and body[0].startswith("“"):
                lines.append(intro + "说，" + body.pop(0))
            else:
                lines.append(intro + (relations or "发了一条推文") + "。")
            if cycle:
                lines.append("这里的关系形成了循环，先后顺序存疑。")
            lines.extend(body)
        else:
            url = f"https://x.com/i/status/{pid}"
            when = row.get("posted_at") or "时间未知"
            marker = " · 指定帖" if pid in roots else ""
            lines.extend(
                [f"## 第 {number} 条 · [{speaker}](<{url}>) · {when}{marker}", ""]
            )
            if source := view.get("sources", {}).get(pid):
                account = source["author_id"] or "未知"
                location = source["location"] or "无独立标题"
                lines.extend([f"账号 `{account}` · `{location}`", ""])
            if relations:
                lines.extend([f"{speaker}{relations}。", ""])
            if cycle:
                lines.extend(["关系形成循环，先后顺序存疑。", ""])
            lines.extend(_markdown_body(row))
        if lines[-1]:
            lines.append("")
    return "\n".join(lines).strip()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="*", help="X or Twitter status link")
    parser.add_argument(
        "--date", help="use all top-level posts on this archive day (YYYY-MM-DD)"
    )
    parser.add_argument(
        "--author-discussion", action="store_true",
        help="include later replies and quotes by the author of each linked post",
    )
    parser.add_argument("--posts", type=Path, default=Path("posts"))
    parser.add_argument(
        "--depth",
        type=int,
        default=DEFAULT_DEPTH,
        help=f"reply and quote hops from any root (0–{MAX_DEPTH}, default {DEFAULT_DEPTH})",
    )
    parser.add_argument(
        "--format", choices=("markdown", "audio", "json"), default="markdown"
    )
    args = parser.parse_intermixed_args(argv)
    if args.author_discussion and args.date is not None:
        parser.error("--author-discussion requires status URLs")
    if bool(args.url) == (args.date is not None):
        parser.error("provide one or more status URLs or --date YYYY-MM-DD")
    try:
        validate_depth(args.depth)
        if (
            args.date is not None
            and date.fromisoformat(args.date).isoformat() != args.date
        ):
            raise ValueError("--date must be YYYY-MM-DD")
        roots = []
        for url in args.url:
            if not (match := POST.fullmatch(url)):
                raise ValueError("provide an X or Twitter status URL")
            roots.append(match[1])
        rows, day_roots, locations, catalog = _load(args.posts, args.date)
        if args.author_discussion:
            roots = author_discussion(rows, roots)
        view = conversation(rows, day_roots if args.date else roots, args.depth)
        if args.format != "audio":
            _attach_evidence(view, rows, locations, args.posts, catalog)
        if args.format == "json":
            print(json.dumps(view, ensure_ascii=False, allow_nan=False, indent=2))
        else:
            print(render(view, audio=args.format == "audio"))
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        AttributeError,
    ) as error:
        parser.error(str(error))
    return int(view["has_gaps"])


if __name__ == "__main__":
    raise SystemExit(main())
