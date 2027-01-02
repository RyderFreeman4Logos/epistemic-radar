"""Collect only byte-verified final deliveries for the configured pod2notion group."""

import html
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from blake3 import blake3

from .podcast_receipts import _file, _originals, _title, part_variant
from .sync_podcasts import digest, settings

REPO = "RyderFreeman4Logos/epistemic-radar"
RELEASE = f"https://github.com/{REPO}/releases/download/"
CATEGORIES = {
    "originals": "原稿",
    "translations": "译稿",
    "subtitles-en": "英文字幕",
    "subtitles-zh": "中文字幕",
    "audio-source": "节目原声",
    "audio-original": "文档原文朗读",
    "audio-translated": "译文配音",
    "audio-swapped": "交换音色配音",
    "audio-dubbed": "AI 合成配音",
}


@dataclass(frozen=True)
class Delivery:
    category: str
    title: str
    part: str
    path: Path
    checksum: str

    def read(self):
        raw = _file(self.path).read_bytes()
        if not raw or blake3(raw).hexdigest() != self.checksum:
            raise ValueError("delivery changed since verification")
        return raw


def _parts(data):
    # The bot may split or transcode even an otherwise complete source.
    for manifest in (data / "telegram/audio").glob("*/files/manifest.json"):
        try:
            info = json.loads(_file(manifest).read_bytes())
            ext, hashes = info["ext"], info["hashes"]
            if (
                ext not in ("mp3", "m4a")
                or not isinstance(hashes, list)
                or len(hashes) > 512
            ):
                continue
            for i, checksum in enumerate(hashes):
                if isinstance(checksum, str) and re.fullmatch("[a-f0-9]{64}", checksum):
                    yield (
                        manifest.parent / f"part-{i:04d}.{ext}",
                        f"{i + 1}/{len(hashes)}",
                        checksum,
                    )
        except (OSError, ValueError, TypeError, KeyError):
            continue


def _stages(data, bot, path, job, originals):
    """Yield the worker's exact stage label, category and local candidates."""
    if job.get("verification_sibling"):
        # resume_edge_verification delivers only the approved Speech file. Never
        # open the private verification request, reports or candidate audio.
        if job.get("verify_edge") is not True:
            return
        request = Path(job["verification_request"]).relative_to(data / "episodes")
        match = re.fullmatch(
            r"([\w.-]+)/(r[1-9]\d*)/translations/(?:en|zh)/(t[1-9]\d*)/"
            r"edge-verified-v1-[a-f0-9]{64}/request\.json",
            request.as_posix(),
        )
        if not match or match[1] in {".", ".."}:
            return
        ep = data / "episodes" / match[1]
        yield (
            f"{ep.name} {match[2]}/{match[3]} Speech",
            "audio-translated",
            (ep / "delivery").glob("*.mp3"),
        )
        return
    if job.get("document") is not None:
        if path.stem in {".", ".."}:
            raise ValueError("invalid document job")
        docs = bot / "documents" / path.stem / "exports"
        for stage, category, pattern in (
            ("Transcript", "originals", "*.original.md"),
            ("Translation", "translations", "*.hymt*.md"),
            ("OriginalAudio", "audio-original", "*.mp3"),
            ("Speech", "audio-translated", "*.mp3"),
        ):
            yield "Document export " + stage, category, docs.glob(pattern)
        return
    if dub := job.get("dub"):
        episode, approval = dub["episode"], dub["approval"]
        if (
            not re.fullmatch(r"[\w.-]+", episode)
            or episode in {".", ".."}
            or not re.fullmatch("[a-f0-9]{64}", approval)
        ):
            raise ValueError("bad approval")
        ep = data / "episodes" / episode
        raw = _file(ep / "dubbing-delivery" / f"{approval}.json").read_bytes()
        share = json.loads(raw)
        if (
            blake3(raw).hexdigest() != approval
            or share["chat"] != job["chat"]
            or share["topic"] != job.get("topic")
            or share["episode"] != episode
            or not re.fullmatch("[a-f0-9]{64}", share["bundle"])
            or type(share["revision"]) is not int
            or Path(share["filename"]).name != share["filename"]
            or not share["filename"].endswith(".mp3")
        ):
            raise ValueError("invalid dubbing delivery")
        rev = f"r{share['revision']}"
        label = f"{episode} {rev}-{share['language'].lower()}-{approval} DubbedSpeech"
        yield (
            label,
            "audio-dubbed",
            [ep / rev / "dubbing" / share["bundle"] / share["filename"]],
        )
        return
    pin = job.get("swap")
    key = f"{pin['episode']}/r{pin['revision']}" if pin else job.get("grant_revision")
    if key:
        if not re.fullmatch(r"[\w.-]+/r[1-9]\d*", key) or key.split("/")[0] in {
            ".",
            "..",
        }:
            raise ValueError("bad revision")
        rev = data / "episodes" / key
        if pin:
            generation, language = pin["generation"], pin["language"]
            if (
                type(generation) is not int
                or generation < 1
                or language not in ("zh", "en")
            ):
                raise ValueError("bad swap pin")
            label = f"{rev.parent.name} {rev.name}/t{generation} Speech"
            yield (
                label,
                "audio-swapped",
                [
                    *(rev / "translations" / language / f"t{generation}").glob(
                        "swapped/*/*.mp3"
                    ),
                    *(rev.parent / "delivery").glob("swapped/*/*.mp3"),
                ],
            )
            return
        yield from _revision_stages(rev)
        return
    # Old jobs may have neither a revision pin nor a surviving transcript. A
    # candidate cannot be released without its episode-, revision- and byte-bound receipt.
    for receipt in job["sent"]:
        if original := originals.get(receipt["variant"]):
            yield from _revision_stages(original.parent)
            return
    for rev in (data / "episodes").glob("*/r*"):
        if re.fullmatch(r"r[1-9]\d*", rev.name) and rev.is_dir():
            yield from _revision_stages(rev)


def _revision_stages(rev):
    ep = rev.parent
    prefix = f"{ep.name} {rev.name}"
    yield (
        prefix + " Transcript",
        "originals",
        [rev / "transcript.original.md", *(ep / "delivery").glob("*.md")],
    )
    yield (
        prefix + " OriginalAudio",
        "audio-source",
        (p for p in (ep / "download").glob("*") if p.suffix in (".mp3", ".m4a")),
    )
    editions = [
        p for p in rev.glob("translations/*/t*") if re.fullmatch(r"t[1-9]\d*", p.name)
    ]
    for edition in editions:
        stage = f"{prefix}/{edition.name}"
        yield (
            stage + " Translation",
            "translations",
            [edition / "transcript.md", *(ep / "delivery").glob("*.md")],
        )
        yield (
            stage + " Speech",
            "audio-translated",
            [*edition.glob("audio-*/*.mp3"), *(ep / "delivery").glob("*.mp3")],
        )
        yield (
            stage + " Speech",
            "audio-swapped",
            [
                *edition.glob("swapped/*/*.mp3"),
                *(ep / "delivery").glob("swapped/*/*.mp3"),
            ],
        )
    for lang, label in (("en", "English"), ("zh", "Chinese")):
        yield (
            prefix + " " + label + "Subtitle",
            "subtitles-" + lang,
            [base / f"subtitles/{lang}.srt" for base in (rev, *editions)],
        )


def deliveries(data, bot, chat, published=()):
    if type(chat) is not int or chat >= 0 or bot.parent != data / "telegram/bots":
        raise ValueError("invalid group or bot")
    parts, originals = list(_parts(data)), None
    found, requested = {}, set()
    restored = (
        Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
        / "epistemic-radar/podcast-recovered"
    )
    for path in sorted((bot / "jobs").glob("*.json")):
        try:
            job = json.loads(_file(path).read_bytes())
            if (
                type(job["chat"]) is not int
                or job["chat"] != chat
                or job.get("asr_preview")
            ):
                continue
            # start_delivery clears delivered during resend. A saved file_id is issued only after upload.
            pending = {
                s["variant"]
                for s in job["sent"]
                if (
                    s["delivered"] is True
                    or (
                        s["delivered"] is False
                        and job.get("status") == "Done"
                        and s.get("file_id")
                    )
                )
                and re.fullmatch("[0-9a-f]{64}", s["variant"])
                and digest(s["variant"].encode()) not in published
            }
            requested.update(pending)
            pending.difference_update(found)
            if not pending:
                continue
            if originals is None and not any(
                job.get(k)
                for k in (
                    "document",
                    "grant_revision",
                    "swap",
                    "dub",
                    "verification_sibling",
                )
            ):
                originals = _originals(data)
            text_only = {
                s["variant"]
                for s in job["sent"]
                if str(s.get("filename", "")).lower().endswith((".md", ".srt"))
            }
            title = _title(job, b"")
            if re.search(
                r"://|(?:^|\s)--\w|[?&]\w+=|[A-Za-z0-9_-]{40,}|(?:^|\s)\S+/\S+/", title
            ):
                title = "未命名文稿"
            for label, category, paths in _stages(data, bot, path, job, originals):
                if not pending:
                    break
                edition = " · Swapped voices" if category == "audio-swapped" else ""
                if category.startswith("audio-"):
                    if pending <= text_only:
                        continue
                    for part_path, part, checksum in parts:
                        variant = part_variant(label, checksum, part, edition)
                        if variant in pending:
                            item = Delivery(category, title, part, part_path, checksum)
                            try:
                                item.read()
                            except (OSError, ValueError):
                                continue
                            found[variant] = item
                            pending.remove(variant)
                if category in ("originals", "translations"):
                    paths = [*paths, *(restored / f"{v}.md" for v in pending)]
                for candidate in paths:
                    if not pending:
                        break
                    try:
                        checksum = blake3(_file(candidate).read_bytes()).hexdigest()
                    except (OSError, ValueError):
                        continue
                    variant = part_variant(label, checksum, "1/1", edition)
                    if variant in pending:
                        found[variant] = Delivery(
                            category, title, "1/1", candidate, checksum
                        )
                        pending.remove(variant)
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            print("Skipped unverified podcast delivery", file=sys.stderr)
    print(
        "Verified",
        dict(Counter(f.category for f in found.values())),
        "unmatched",
        len(requested - found.keys()),
    )
    return {digest(key.encode()): f for key, f in found.items()}


def _gh(*args):
    return subprocess.check_output(
        ["gh", *args],
        env={**os.environ, "GH_HOST": "github.com"},
        timeout=1200,
        text=True,
    )


def _list(resource):
    pages = json.loads(
        _gh(
            "api",
            "--paginate",
            "--slurp",
            f"repos/{REPO}/releases{resource}?per_page=100",
        )
    )
    return [item for page in pages for item in page]


def upload(files, *, partial=False):
    """Idempotently upload exact staged audio and require GitHub's digest before linking."""
    if not files:
        return {}
    repo = json.loads(
        _gh("repo", "view", REPO, "--json", "nameWithOwner,visibility,defaultBranchRef")
    )
    if (
        repo["nameWithOwner"] != REPO
        or repo["visibility"] != "PUBLIC"
        or repo["defaultBranchRef"]["name"] != "main"
    ):
        raise ValueError("unexpected podcast destination")
    tags = sorted(
        r["tag_name"]
        for r in _list("")
        if re.fullmatch("podcast-audio-[0-9]{3}", r["tag_name"])
    )
    available = {}
    incomplete = set()
    invalid = set()
    count = 0

    def inspect(tag):
        release = json.loads(_gh("api", f"repos/{REPO}/releases/tags/{tag}"))
        if release["tag_name"] != tag or release["draft"]:
            raise ValueError("unpublished audio release")
        assets = _list(f"/{int(release['id'])}/assets")
        incomplete.clear()
        for asset in assets:
            name = asset["name"]
            if not re.fullmatch(r"[0-9a-f]{64}\.(mp3|m4a)", name):
                continue
            if asset["state"] != "uploaded":
                incomplete.add(name)
                continue
            if asset.get("digest") != "sha256:" + name.split(".")[0]:
                invalid.add(name)
                continue
            available[name] = RELEASE + tag + "/" + name
        return len(assets)

    links = {key: digest(item.read()) + item.path.suffix for key, item in files.items()}
    try:
        for tag in tags:
            count = inspect(tag)
        missing = {
            name: files[key]
            for key, name in links.items()
            if name not in available and name not in invalid
        }
        # An interrupted upload can reserve a name in the last release. Never clobber it.
        while missing:
            if not tags or count >= 990 or not incomplete.isdisjoint(missing):
                tag = f"podcast-audio-{1 + int(tags[-1][-3:]) if tags else 1:03d}"
                _gh(
                    "release",
                    "create",
                    tag,
                    "--repo",
                    REPO,
                    "--target",
                    "main",
                    "--latest=false",
                    "--title",
                    f"Pod2Notion · {tag[-3:]}",
                    "--notes",
                    f"分类目录 https://github.com/{REPO}/tree/main/podcast-files",
                )
                tags.append(tag)
                incomplete.clear()
                count = 0
            with tempfile.TemporaryDirectory() as tmp:
                batch = []
                for name in list(missing)[: min(8, 990 - count)]:
                    path = Path(tmp) / name
                    path.write_bytes(missing.pop(name).read())
                    batch.append(str(path))
                try:
                    _gh("release", "upload", tags[-1], *batch, "--repo", REPO)
                finally:
                    # gh can upload part of a batch before a network failure.
                    count = inspect(tags[-1])
                print(f"Verified {count} assets in {tags[-1]}", flush=True)
    except (OSError, ValueError, subprocess.SubprocessError):
        if not partial:
            raise
    verified = {
        key: available[name] for key, name in links.items() if name in available
    }
    print(f"Verified {len(verified)}/{len(files)} audio deliveries", flush=True)
    if len(verified) != len(files):
        if not partial:
            raise ValueError("missing or unverified release assets")
        print(
            "Audio publication pending, will retry after the next interval",
            file=sys.stderr,
        )
    return verified


def write_files(data, bot, chat, output, manifest, history):
    root = output.parent / "podcast-files"
    root.mkdir()
    rows = {kind: {} for kind in CATEGORIES}
    published = set()
    if history:
        for kind, entries in rows.items():
            prior = history.parent / "podcast-files" / kind / "README.md"
            if prior.is_file():
                for line in _file(prior).read_text().splitlines():
                    if line.startswith("- "):
                        match = re.search(r"<!-- ([0-9a-f]{64}) -->$", line)
                        if not match:
                            raise ValueError("unrecognized archived delivery")
                        entries[match[1]] = line
                        published.add(match[1])
    files = deliveries(data, bot, chat, published)
    audio = {k: v for k, v in files.items() if v.category.startswith("audio-")}
    try:
        links = upload(audio, partial=True)
    except (OSError, ValueError, subprocess.SubprocessError):
        print(
            "Audio publication pending, will retry after the next interval",
            file=sys.stderr,
        )
        links = {}
    # Reuse existing exact-byte transcripts, including pairs published this run.
    texts = {}
    if files:
        for tree in (history, output):
            if tree:
                for path in tree.glob("*/*.md"):
                    texts[digest(_file(path).read_bytes())] = (
                        "../../podcasts/" + path.relative_to(tree).as_posix()
                    )
    for key, item in files.items():
        if key in audio:
            if key not in links:
                continue
            link = links[key]
            sha = Path(link).stem
        else:
            raw = item.read()
            sha = digest(raw)
            link = texts.get(sha) if item.path.suffix == ".md" else None
            if not link:
                folder = root / item.category
                folder.mkdir(exist_ok=True)
                link = sha + item.path.suffix
                (folder / link).write_bytes(raw)
        label = re.sub(
            r"([\\\[\]*_`])", r"\\\1", html.escape(" ".join(item.title.split()))
        )
        number, total = item.part.split("/")
        # Keep the stored Markdown sortable without changing the delivery receipt.
        part = "" if total == "1" else f" · 第 {number.zfill(len(total))}/{total} 段"
        rows[item.category][key] = (
            f"- [{label}{part}]({link}) · `{sha[:12]}` <!-- {key} -->"
        )
    summary = [
        "# Pod2Notion 文件目录",
        "",
        "[中英对照文稿](../podcasts/README.md)",
        "",
        "文件按交付类型归档。音频链接直达 GitHub Releases。分段序号与 Telegram 一致。",
        "",
    ]
    for kind, entries in rows.items():
        if not entries:
            continue
        name = CATEGORIES[kind]
        summary.append(f"- [{name}]({kind}/README.md) · {len(entries)}")
        folder = root / kind
        folder.mkdir(exist_ok=True)
        lines = [
            f"# {name}",
            "",
            "[全部文件](../README.md)",
            "",
            *sorted(entries.values(), key=str.casefold),
        ]
        (folder / "README.md").write_text("\n".join(lines) + "\n")
    (root / "README.md").write_text("\n".join(summary) + "\n")
    with manifest.open("a") as stream:
        for path in sorted(root.rglob("*")):
            if path.is_file():
                print(
                    digest(_file(path).read_bytes()),
                    path.relative_to(root.parent),
                    sep="  ",
                    file=stream,
                )


if __name__ == "__main__":
    data, bot, cfg = settings()
    deliveries(data, bot, cfg["chat"])
