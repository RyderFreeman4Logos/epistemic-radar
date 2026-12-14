"""Render and read the compact archive without storing tweet bodies twice."""

from html import escape, unescape
import json
import re


SCHEMA = "radar-posts-markdown-v1"
POST = "<!-- radar-post "
TEXT = "<!-- radar-text "
END = " -->"
LINE_END = re.compile(r"[ \t]+$")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\ud800-\udfff]")
NUMERIC = re.compile(r"&#([0-9]+);|&(?:amp|lt|gt);")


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


def links_section(label, urls, lines):
    if urls:
        lines.extend([f"**{label}** · " + " · ".join(f"<{literal(url)}>" for url in urls), ""])


def render_post(post, lines, path=""):
    row = post.copy()
    text_section(row, "text", path, lines)
    for key, label in (("reply_to", "Reply to"), ("thread_root", "Thread"), ("quotes", "Quote")):
        if key in row:
            links_section(label, [row[key]], lines)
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
    links_section("Media", media_urls(row.get("media", [])), lines)
    if "article" in row:
        article = row["article"].copy()
        title = single_line(article.get("title", "Article"))
        lines.extend([f"**Article** · {title}" if "title" in article else "**Article**", ""])
        text_section(article, "preview_text", path + "article.", lines)
        text_section(article, "text", path + "article.", lines)
        links_section("Article links", article.get("links"), lines)
        links_section("Article media", media_urls(article.get("media", [])), lines)
        row["article"] = article
    if "reply_post" in row:
        parent = row["reply_post"]
        author = single_line(author_label(parent["author"]))
        timestamp = parent["posted_at"] or "post time unknown"
        lines.extend([f"**Reply context** · {author} · {timestamp} · <{parent['post_url']}>", ""])
        row["reply_post"] = render_post(parent, lines, path + "reply_post.")
    if "quote_post" in row:
        quote = row["quote_post"]
        lines.extend([f"**Quoted post** · {single_line(author_label(quote['author']))}", ""])
        row["quote_post"] = render_post(quote, lines, path + "quote_post.")
    return row


def media_urls(media):
    return list(dict.fromkeys(item[key] for item in media for key in ("url", "thumbnail_url") if key in item))


def render_day(title, rows):
    lines = [f"# {title}", ""]
    for post in rows:
        author = single_line(author_label(post["author"]))
        timestamp = post["posted_at"] or "post time unknown"
        heading = f"## [{author} · {timestamp}](<{post['post_url']}>)"
        body = []
        row = render_post(post, body)
        metadata = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        metadata = metadata.replace("--", "\\u002d\\u002d")
        lines.extend([heading, "", f"{POST}{metadata}{END}", "", *body])
    return "\n".join(lines).encode("utf-8", errors="backslashreplace")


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
