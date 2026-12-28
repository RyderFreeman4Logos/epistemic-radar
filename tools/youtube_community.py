"""Archive public YouTube community posts, keyed by their stable post IDs."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import time
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from .post_markdown import links_section, literal, single_line, web_url


SITE = "https://www.youtube.com"
LA = ZoneInfo("America/Los_Angeles")
POST_ID = r"[-_a-zA-Z0-9]{20,64}"
HEADING = re.compile(rf"\[([^\]]+)\]\(https://www\.youtube\.com/post/({POST_ID})\)\n\n")
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"


def fetch(url, *, data=None, headers=None):
    req = Request(url, data=data, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urlopen(req, timeout=30) as response:
        raw = response.read(8_000_001)
    if len(raw) > 8_000_000:
        raise ValueError("oversized YouTube response")
    return raw.decode("utf-8")


def browse(version, **query):
    time.sleep(1.5)
    client = {"clientName": "WEB", "clientVersion": version, "hl": "en", "gl": "US"}
    body = json.dumps({"context": {"client": client}, **query}).encode()
    return json.loads(fetch(f"{SITE}/youtubei/v1/browse?prettyPrint=false", data=body, headers={
        "Content-Type": "application/json", "Origin": SITE,
        "X-Youtube-Client-Name": "1", "X-Youtube-Client-Version": version,
    }))


def check_channel(data, channel):
    if data["metadata"]["channelMetadataRenderer"]["externalId"] != channel:
        raise ValueError("unexpected channel")


def sections(data):
    tabs = data["contents"]["twoColumnBrowseResultsRenderer"]["tabs"]
    selected, = [x["tabRenderer"] for x in tabs if x.get("tabRenderer", {}).get("selected")]
    return [x["itemSectionRenderer"] for x in selected["content"]["sectionListRenderer"]["contents"]]


def unpack(item, channel):
    wrapper = item["backstagePostThreadRenderer"]["post"]
    if "sharedPostRenderer" in wrapper:
        post = wrapper["sharedPostRenderer"]
        author = post["endpoint"]
    else:
        post = wrapper["backstagePostRenderer"]
        author = post["authorEndpoint"]
    if (author["browseEndpoint"]["browseId"] != channel
            or not re.fullmatch(POST_ID, post["postId"])):
        raise ValueError("invalid community post identity")
    return post


def pages(channel):
    html = fetch(f"{SITE}/channel/{channel}/posts?hl=en&gl=US")
    data, _ = json.JSONDecoder().raw_decode(html.split("var ytInitialData = ", 1)[1].lstrip())
    check_channel(data, channel)
    version = re.search(r'"INNERTUBE_CONTEXT_CLIENT_VERSION":"([0-9.]+)"', html)[1]
    section, = [x for x in sections(data) if x.get("targetId") == "backstage-item-section"]
    items = section["contents"]
    seen = set()
    for _ in range(200):
        token = None
        if items and "continuationItemRenderer" in items[-1]:
            token = items[-1]["continuationItemRenderer"]["continuationEndpoint"]["continuationCommand"]["token"]
            if not token or token in seen:
                raise ValueError("empty or repeated continuation")
            seen.add(token)
            items = items[:-1]
        if not items and not seen:
            raise ValueError("empty Posts tab")
        yield version, [unpack(x, channel) for x in items]
        if token is None:
            return
        data = browse(version, continuation=token)
        check_channel(data, channel)
        action, = [x["appendContinuationItemsAction"] for x in data["onResponseReceivedEndpoints"]
                   if x.get("appendContinuationItemsAction", {}).get("targetId") == "backstage-item-section"]
        items = action["continuationItems"]
    raise ValueError("pagination limit reached before the end of the channel")


def detail(version, channel, post):
    pid = post["postId"]
    endpoint = post["publishedTimeText"]["runs"][0]["navigationEndpoint"]["browseEndpoint"]
    if endpoint["browseId"] != "FEpost_detail" or endpoint["canonicalBaseUrl"] != f"/post/{pid}":
        raise ValueError("wrong post detail endpoint")
    data = browse(version, browseId="FEpost_detail", params=endpoint["params"])
    check_channel(data, channel)
    info = data["microformat"]["microformatDataRenderer"]
    if info.get("unlisted") or info["postDetails"]["externalPostId"] != pid:
        raise ValueError("detail is not the requested public post")
    actual = unpack(sections(data)[0]["contents"][0], channel)
    if actual["postId"] != pid:
        raise ValueError("detail renderer mismatch")
    stamp = datetime.fromisoformat(info["publishDate"])
    if stamp.tzinfo is None:
        raise ValueError("missing publication time zone")
    return stamp.astimezone(LA).isoformat(" "), actual


def body(post):
    content = post["content"] if "originalPost" in post else post.get("contentText", {})
    parts, links = [], []
    for run in content.get("runs", []):
        value = run["text"]
        url = run.get("navigationEndpoint", {}).get("urlEndpoint", {}).get("url", "")
        if url.startswith(SITE + "/redirect?"):
            url = parse_qs(urlsplit(url).query).get("q", [""])[0]
        if web_url(url) and value != url:
            if value.endswith(("...", "…")):
                value = url
            else:
                links.append(url)
        parts.append(value)
    text = "".join(parts) or content.get("simpleText", "")
    lines = [f"> {literal(line)}" if line else ">" for line in text.split("\n")] if text else []
    if lines:
        lines.append("")
    links_section("正文链接", links, lines)
    if "originalPost" in post:
        source = post["originalPost"]["backstagePostRenderer"]["postId"]
        if not re.fullmatch(POST_ID, source):
            raise ValueError("bad shared post ID")
        links_section("转发原帖", [f"{SITE}/post/{source}"], lines)
    attachment = post.get("backstageAttachment", {})
    if "videoRenderer" in attachment:
        video = attachment["videoRenderer"]["videoId"]
        if not re.fullmatch(r"[-_a-zA-Z0-9]{11}", video):
            raise ValueError("bad video ID")
        links_section("视频", [f"{SITE}/watch?v={video}"], lines)
    elif attachment:
        images = attachment["postMultiImageRenderer"]["images"] if "postMultiImageRenderer" in attachment else [attachment]
        urls = []
        for image in images:
            thumb = image["backstageImageRenderer"]["image"]["thumbnails"][-1]["url"]
            base = thumb.split("=", 1)[0]
            if not re.fullmatch(r"https://yt3\.(?:ggpht|googleusercontent)\.com/[-_a-zA-Z0-9]+", base):
                raise ValueError("unknown image URL")
            urls.append(base + "=s0")
        links_section("图片", urls, lines)
    if not lines:
        raise ValueError("empty community post")
    return "\n".join(lines).rstrip("\n")


def history(path):
    records = {}
    if not path.exists():
        return records
    header, *blocks = path.read_text(encoding="utf-8").split("\n## ")
    for block in blocks:
        match = HEADING.match(block)
        if not match or match[2] in records or not block[match.end():].strip():
            raise ValueError("invalid archived post")
        records[match[2]] = (match[1], block[match.end():].rstrip("\n"))
    if not records or f"共 {len(records)} 条，" not in header:
        raise ValueError("invalid community archive")
    return records


def sync(directory, channel, title, full):
    if not re.fullmatch(r"UC[-_a-zA-Z0-9]{22}", channel):
        raise ValueError("invalid YouTube channel ID")
    path = directory / f"{channel}.md"
    records = history(path)
    initial = len(records)
    seen = set()
    end = "terminal"
    for number, (version, batch) in enumerate(pages(channel), 1):
        fresh = False
        for post in batch:
            pid = post["postId"]
            if pid in seen:
                continue
            seen.add(pid)
            if pid in records and body(post) == records[pid][1]:
                continue
            fresh = True
            stamp, actual = detail(version, channel, post)
            records[pid] = stamp, body(actual)
        if batch and not fresh and not full and initial:
            end = "overlap"
            break
    lines = [f"# [{single_line(title)}]({SITE}/channel/{channel}/posts) · YouTube 社区",
             "", f"共 {len(records)} 条，按洛杉矶发布时间倒序排列。点击时间查看原帖。", ""]
    for pid, (stamp, content) in sorted(records.items(), key=lambda x: datetime.fromisoformat(x[1][0]), reverse=True):
        lines.extend([f"## [{stamp}]({SITE}/post/{pid})", "", content, ""])
    output = "\n".join(lines)
    if not path.exists() or path.read_text(encoding="utf-8") != output:
        path.write_text(output, encoding="utf-8")
    print(f"{channel} pages={number} end={end} seen={len(seen)} added={len(records)-initial} total={len(records)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    channels = json.loads((args.directory / "channels.json").read_text(encoding="utf-8"))
    for channel, title in channels.items():
        sync(args.directory, channel, title, args.full)
