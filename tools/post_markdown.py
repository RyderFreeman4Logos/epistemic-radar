"""Render and read the compact archive without storing tweet bodies twice."""

import json
import re
from html import escape, unescape
from urllib.parse import urlsplit

SCHEMA = "radar-posts-markdown-v1"
POST = "<!-- radar-post "
TEXT = "<!-- radar-text "
END = " -->"
POST_HEADING = re.compile(rb"^#{2,6} \[[^\]\n]*\]\(<https://x\.com/i/status/([0-9]{1,30})>\)", re.MULTILINE)
LINE_END = re.compile(r"[ \t]+$")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\ud800-\udfff]")
NUMERIC = re.compile(r"&#([0-9]+);|&(?:amp|lt|gt);")
WEB_URL = re.compile(r"https?://[^\s<>\\\x00-\x1f\x7f\ud800-\udfff]+", re.IGNORECASE)
CONTEXT_NOTES = {
    "archived": "archived separately",
    "inline_elsewhere": "shown elsewhere",
    "link_only": "link only",
    "depth_limit": "depth limit reached",
}
# Only the image CDN's known raster paths may cause a request on page load.
PBS_IMAGE = re.compile(
    r"(?P<path>https://pbs\.twimg\.com/(?P<kind>media|card_img|community_banner_img|"
    r"amplify_video_thumb|ext_tw_video_thumb|tweet_video_thumb)/(?:[\w-]+/)*[\w-]+)"
    r"(?:\.(?P<suffix>jpe?g|png|webp|gif))?"
    r"(?:\?format=(?P<format>jpe?g|png|webp|gif)(?:&name=(?:small|medium|large|orig|thumb))?)?",
    re.ASCII,
)


def literal(text):
    text = escape(text, quote=False).replace("[", "&#91;").replace("`", "&#96;")
    text = CONTROL.sub(lambda match: f"&#{ord(match[0])};", text)
    return LINE_END.sub(lambda match: "".join(f"&#{ord(c)};" for c in match[0]), text)


def original(text):
    return NUMERIC.sub(lambda match: chr(int(match[1])) if match[1] else unescape(match[0]), text)


def single_line(text):
    return literal(" ".join(text.split())).replace("]", "&#93;").replace("\\", "&#92;")


def author_label(profile):
    handle = profile.get("handle")
    return f"@{handle}" if handle else profile.get("name") or profile.get("id") or "Unknown author"


def text_section(row, key, path, lines):
    if isinstance(row.get(key), str):
        lines.extend([f"{TEXT}{path}{key}{END}", *(
            f"> {literal(line)}" if line else ">" for line in row.pop(key).split("\n")
        ), ""])


def web_url(url):
    if isinstance(url, str) and WEB_URL.fullmatch(url):
        try:
            parsed = urlsplit(url)
            if parsed.hostname and parsed.username is None:
                return url
        except ValueError:
            pass
    return None


def links_section(label, urls, lines, *, note=None):
    links = []
    for url in urls or ():
        if web_url(url):
            # Autolinks do not decode HTML entities. Use an explicit link if
            # the URL needs escaping (including query separators and brackets).
            escaped = literal(url)
            links.append(f"<{url}>" if url == escaped else f"[{single_line(url)}](<{escaped}>)")
    if links:
        if note:
            links.append(single_line(note))
        lines.extend([f"**{single_line(label)}** · " + " · ".join(links), ""])


def image_url(url, *, size):
    match = PBS_IMAGE.fullmatch(url or "")
    if not match:
        return None
    image_format = match["format"] or match["suffix"]
    if match["kind"] == "media" and image_format:
        return f"{match['path']}?format={image_format}&name={size}"
    return url


def media_section(label, media, lines):
    """Render attachments without fetching bytes or changing the archived URLs."""
    unique = {}
    for item in media or ():
        key = web_url(item.get("url")), web_url(item.get("thumbnail_url"))
        if not any(key):
            continue
        if key not in unique or (item.get("alt_text") and not unique[key].get("alt_text")):
            unique[key] = item
    if not unique:
        return
    lines.extend([f"**{single_line(label)}**", ""])
    for index, ((url, cover), item) in enumerate(unique.items(), 1):
        video = item.get("type") in ("video", "gif", "animated_gif")
        original_image = None if video else image_url(url, size="orig")
        preview = image_url(cover, size="small")
        if not preview and original_image:
            preview = image_url(url, size="small")
        alt = single_line(item.get("alt_text") or "")
        if preview:
            description = alt or f"{'Video cover' if video else 'Photo'} {index}"
            lines.extend([f"[![{description}](<{literal(preview)}>)](<{literal(url or cover)}>)", ""])
        links = []
        if url:
            title = "Video" if video else "Original image" if original_image else "Media"
            links.append(f"[{title}](<{literal(original_image or url)}>)")
        if cover and cover != url:
            links.append(f"[Cover](<{literal(cover)}>)")
        if alt and not preview:
            links.append(alt)
        lines.extend([" · ".join(links), ""])


def post_link(row, *, timestamp=True):
    label = single_line(author_label(row["author"]))
    if timestamp:
        label += " · " + single_line(row.get("posted_at") or "post time unknown")
    url = web_url(row["post_url"])
    return f"[{label}](<{literal(url)}>)" if url else label


def render_post(post, lines, path=""):
    row = post.copy()
    text_section(row, "text", path, lines)
    for key, label, context in (
        ("reply_to", "Reply to", "reply_context"),
        ("thread_root", "Thread", "thread_context"),
        ("quotes", "Quote", "quote_context"),
    ):
        if key in row:
            links_section(label, [row[key]], lines, note=CONTEXT_NOTES.get(row.get(context)))
    if reposters := row.get("reposted_by"):
        labels = ", ".join(single_line(author_label(actor)) for actor in reposters)
        lines.extend([f"**Reposted by** {labels} · repost time unknown", ""])
    if "link_card" in row:
        card = row["link_card"].copy()
        heading = single_line(card.get("title", "Link preview"))
        lines.extend([f"**{heading}**", ""])
        text_section(card, "description", path + "link_card.", lines)
        row["link_card"] = card
    links_section("Links", row.get("links"), lines)
    media_section("Media", row.get("media", []), lines)
    if "article" in row:
        article = row["article"].copy()
        title = single_line(article.get("title", "Article"))
        lines.extend([f"**Article** · {title}" if "title" in article else "**Article**", ""])
        if article.get("preview_text") and not article.get("text"):
            lines.extend(["**Preview only · full text unavailable**", ""])
        text_section(article, "preview_text", path + "article.", lines)
        text_section(article, "text", path + "article.", lines)
        links_section("Article links", article.get("links"), lines)
        media_section("Article media", article.get("media", []), lines)
        row["article"] = article
    for key, relation in (("reply_post", "Reply context for"), ("quote_post", "Quoted by")):
        if key in row:
            target = row[key]
            level = "#" * min(6, 3 + path.count("."))
            source = post_link(row, timestamp=False)
            lines.extend([f"{level} {post_link(target)} · {relation} {source}", ""])
            row[key] = render_post(target, lines, path + key + ".")
    return row


def media_urls(media):
    return list(dict.fromkeys(item[key] for item in media for key in ("url", "thumbnail_url") if key in item))


def render_day(title, rows):
    lines = [f"# {single_line(title)}", ""]
    for post in rows:
        heading = f"## {post_link(post)}"
        body = []
        row = render_post(post, body)
        metadata = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        metadata = metadata.replace("--", "\\u002d\\u002d")
        lines.extend([heading, "", f"{POST}{metadata}{END}", "", *body])
    return "\n".join(lines).encode("utf-8", errors="backslashreplace")


def rendered_ids(rows):
    for row in rows:
        yield row["post_id"]
        for key in ("reply_post", "quote_post"):
            if key in row:
                yield from rendered_ids([row[key]])


def post_locations(data: bytes, rows, *, legacy=False) -> dict[str, int]:
    """Map the first status link in each post heading to its GitHub source line."""
    locations = {}
    offset, line = 0, 1
    for match in POST_HEADING.finditer(data):
        identity = match[1].decode("ascii")
        if identity in locations:
            raise ValueError(f"duplicate post heading for {identity}")
        line += data.count(b"\n", offset, match.start())
        locations[identity] = line
        offset = match.end()
    # Early v1 exports used bold labels without ID links for inline context.
    if legacy and list(locations) == [row["post_id"] for row in rows]:
        return locations
    if list(locations) != list(rendered_ids(rows)):
        raise ValueError("post headings do not match rows")
    return locations


def read_rows(data):
    rows = []
    lines = iter(data.decode("utf-8").split("\n"))
    for line in lines:
        if line.startswith(POST) and line.endswith(END):
            rows.append(json.loads(line[len(POST):-len(END)]))
        elif line.startswith(TEXT) and line.endswith(END):
            fields = line[len(TEXT):-len(END)].split(".")
            row = rows[-1]
            for key in fields[:-1]:
                row = row[key]
            body = []
            for line in lines:
                if line == "":
                    break
                if line != ">" and not line.startswith("> "):
                    raise ValueError("invalid Markdown post body")
                body.append(original(line[2:]))
            row[fields[-1]] = "\n".join(body)
    return rows
