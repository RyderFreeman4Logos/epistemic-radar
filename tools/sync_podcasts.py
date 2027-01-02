"""Publish only byte-verified deliveries from one explicitly configured group."""

import argparse
import hashlib
import html
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from .podcast_receipts import pairs

HEADER = """# 节目与文档 · 中英文全文

按标题查找原文与译文，或在仓库根目录运行 `rg -i -F '关键词' podcasts/`。
同一对文稿只收录一次。若交付的两份文稿同语种，另附原有译稿，缺少的语种由 HYMT 补译。

"""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def supplement(source: bytes, target: str, cache: Path) -> bytes:
    """Fill the missing language once. Never send the existing pair through ASR or TTS."""
    cache.mkdir(parents=True, mode=0o700, exist_ok=True)
    saved = cache / f"{digest(source)}.{target}.md"
    if saved.is_symlink():
        raise ValueError("unsafe translation cache")
    if not saved.exists():
        with tempfile.TemporaryDirectory(dir=cache) as workspace:
            original = Path(workspace) / "source.md"
            translated = Path(workspace) / "translated.md"
            original.write_bytes(source)
            subprocess.run(
                [
                    "hymt",
                    "translate-doc",
                    "--yes",
                    "--no-stream",
                    "--concurrency",
                    "1",
                    "-l",
                    target,
                    "--output",
                    translated,
                    original,
                ],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True,
                timeout=3600,
            )
            if not translated.read_bytes().strip():
                raise ValueError("empty supplement")
            translated.replace(saved)
    return saved.read_bytes()


def write(
    output: Path, manifest: Path, entries, cache: Path, history: Path | None = None
) -> None:
    output.mkdir(parents=True, exist_ok=True)
    if output.is_symlink() or output.name != "podcasts":
        raise ValueError("expected a dedicated podcasts directory")
    index = output / "README.md"
    if index.is_symlink():
        raise ValueError("unsafe index")
    rows = {}
    if history and (history / "README.md").is_file():
        # Local retention may expire sooner than the public archive.
        for line in (history / "README.md").read_text().splitlines():
            match = re.search(r"\(([a-f0-9]{64})/en\.md\)", line)
            if match and line.startswith("- "):
                rows[match[1]] = line
    checks = {}
    pending = 0
    for title, direction, original, translation in entries:
        key = digest(hashlib.sha256(original).digest() + translation)
        source, target = direction.split("-")
        if (
            {source, target} - {"zh", "en"}
            or not original.strip()
            or not translation.strip()
        ):
            raise ValueError("invalid language or empty transcript")
        folder = output / key
        if folder.is_symlink():
            raise ValueError("unsafe podcast path")
        extra = ""
        files = {f"{source}.md": original}
        if source != target:
            files[f"{target}.md"] = translation
        else:
            other = "zh" if source == "en" else "en"
            name = f"translation.{target}.md"
            files[name] = translation
            extra = f" · [原有译稿]({key}/{name})"
            previous = history / key / f"{other}.md" if history else None
            try:
                files[f"{other}.md"] = (
                    previous.read_bytes()
                    if previous and previous.is_file()
                    else supplement(original, other, cache)
                )
            except (OSError, subprocess.SubprocessError, ValueError):
                pending += 1
                continue
        folder.mkdir(exist_ok=True)
        for name, data in files.items():
            path = folder / name
            if path.is_symlink() or not data.strip():
                raise ValueError("invalid transcript")
            if path.exists():
                if path.read_bytes() != data:
                    raise ValueError("archived transcript has been edited")
            else:
                with tempfile.NamedTemporaryFile(
                    dir=output.parent, delete=False
                ) as temp:
                    temp.write(data)
                os.replace(temp.name, path)
            checks[path] = digest(data)
        label = re.sub(r"([\\\[\]*_`])", r"\\\1", html.escape(" ".join(title.split())))
        en, zh = (
            ("英文原稿", "中文译稿") if source == "en" else ("英文译稿", "中文原稿")
        )
        rows[key] = f"- {label} · [{zh}]({key}/zh.md) · [{en}]({key}/en.md){extra}"
    body = (HEADER + "\n".join(sorted(rows.values(), key=str.casefold)) + "\n").encode()
    if not index.exists() or index.read_bytes() != body:
        index.write_bytes(body)
    checks[index] = digest(body)
    manifest.write_text(
        "".join(f"{sha}  {p.relative_to(output.parent)}\n" for p, sha in checks.items())
    )
    print(
        f"Indexed {len(rows)} pairs, verified {len(checks) - 1} files, pending supplements {pending}"
    )


def settings():
    home = Path.home()
    config = (
        Path(os.environ.get("XDG_CONFIG_HOME", home / ".config"))
        / "epistemic-radar/podcasts.toml"
    )
    if (
        config.is_symlink()
        or config.stat().st_mode & 0o077
        or config.stat().st_uid != os.getuid()
    ):
        sys.exit("Expected a private podcasts.toml owned by this account")
    cfg = tomllib.loads(config.read_text())
    if type(cfg["bot"]) is not int or cfg["bot"] <= 0:
        sys.exit("Expected an explicit Telegram bot")
    data = Path(os.environ.get("XDG_DATA_HOME", home / ".local/share")) / "pod2notion"
    bot = data / "telegram/bots" / str(cfg["bot"])
    if not (bot / "jobs").is_dir() or bot.resolve() != bot:
        sys.exit("Missing pod2notion job store")
    if type(cfg["chat"]) is not int or cfg["chat"] >= 0:
        sys.exit("Expected an explicit Telegram group")
    return data, bot, cfg


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--history",
        type=Path,
        help="Pristine Git snapshot of previously published transcripts",
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    data, bot, cfg = settings()
    cache = (
        Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
        / "epistemic-radar/podcast-translations"
    )
    write(
        args.output, args.manifest, pairs(data, bot, cfg["chat"]), cache, args.history
    )
    if cfg.get("publish_files") is True:
        from .podcast_files import write_files

        write_files(data, bot, cfg["chat"], args.output, args.manifest, args.history)


if __name__ == "__main__":
    main()
