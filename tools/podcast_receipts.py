"""Read only the Markdown pairs confirmed by one pod2notion group."""

import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path

from blake3 import blake3


def _file(path):
    if not path.is_file() or path.resolve(strict=True) != path.absolute():
        raise ValueError("unsafe cache file")
    return path


def part_variant(label, digest, part="1/1", edition=""):
    # pod2notion binds both the delivery stage and the exact file bytes.
    return blake3(f"{label} ({part}){edition}\0{digest}".encode()).hexdigest()


def _variant(label, content):
    return part_variant(label, blake3(content).hexdigest())


def _originals(data):
    index = {}
    for path in data.glob("episodes/*/r*/transcript.original.md"):
        rev = path.parent
        if not re.fullmatch(r"r[1-9][0-9]*", rev.name):
            continue
        try:
            label = f"{rev.parent.name} {rev.name} Transcript"
            index[_variant(label, _file(path).read_bytes())] = path
        except (OSError, ValueError):
            continue
    return index


def _match(candidates, receipts):
    for path, label in candidates:
        try:
            raw = _file(path).read_bytes()
        except (OSError, ValueError):
            continue
        receipt = receipts.get(_variant(label, raw))
        if receipt and raw:
            return path, raw, receipt
    raise ValueError("no matching delivery")


def _source(rev):
    # ElevenLabs puts language_code first. Never parse the full word timelines.
    codes = {"zho": "zh", "cmn": "zh", "zh": "zh", "eng": "en", "en": "en"}
    languages = set()
    for path in rev.glob("part-*/asr.raw.json"):
        with _file(path).open("rb") as stream:
            match = re.match(
                rb'\s*\{\s*"language_code"\s*:\s*"([a-z]+)"\s*[,}]', stream.read(256)
            )
        if match:
            languages.add(codes.get(match[1].decode()))
    if languages:
        return languages.pop() if len(languages) == 1 else None
    try:
        plan = json.loads(_file(rev / "plan.json").read_bytes())
        return codes.get(plan["settings"]["language"])
    except (OSError, ValueError, KeyError, TypeError):
        return None


def _body_language(original):
    # Exclude the title and pod2notion's English provenance from the count.
    body = original.partition(b"\n## Full transcript")[2] or original
    if body.startswith(b"# "):
        body = body.partition(b"\n")[2]
    text = body.partition(b"\nEND OF TRANSCRIPT |")[0].decode(errors="replace")
    # shortcut: mixed scripts can be ambiguous, prefer upstream language metadata when available.
    han = sum(
        1
        for _ in re.finditer(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]", text)
    )
    latin = sum(1 for _ in re.finditer(r"[A-Za-z]", text))
    if han != latin:
        return "zh" if han > latin else "en"


def _title(job, original):
    name = (job.get("document") or {}).get("name")
    stem = Path(name).stem if isinstance(name, str) and "/" not in name else ""
    heading = (
        original.partition(b"\n")[0][2:].decode(errors="replace").strip()
        if original.startswith(b"# ")
        else ""
    )
    for title in (job.get("title"), stem, heading):
        if (
            isinstance(title, str)
            and title.strip()
            and not re.search(
                r"[\x00-\x1f\x7f\ud800-\udfff\\]|(?:^|\s)(?:~|\.\.?|[A-Za-z]:)?/\S",
                title,
            )
        ):
            return title
    return "未命名文稿"


def pairs(
    data: Path, bot_dir: Path, chat: int
) -> Iterator[tuple[str, str, bytes, bytes]]:
    """Yield title, language direction, original bytes and translation bytes."""
    if type(chat) is not int or chat >= 0 or bot_dir.parent != data / "telegram/bots":
        raise ValueError("expected a group and one bot directory")
    episodes = None
    seen = set()
    skipped = 0
    for path in sorted((bot_dir / "jobs").glob("*.json")):
        try:
            job = json.loads(_file(path).read_bytes())
            if type(job["chat"]) is not int or job["chat"] != chat:
                continue
            if job.get("swap") is not None or job.get("dub") is not None:
                continue
            if job.get("verification_sibling") or job.get("asr_preview"):
                continue
            sent = {
                s["variant"]: s
                for s in job["sent"]
                if s["delivered"] is True and s["filename"].endswith(".md")
            }
            key = frozenset(sent)
            if len(key) < 2 or key in seen:
                continue
            if len(key) != 2:
                raise ValueError("ambiguous deliveries")
            auto = False
            if job.get("document") is not None:
                if path.stem in {".", ".."}:
                    raise ValueError("invalid document job")
                exports = bot_dir / "documents" / path.stem / "exports"
                _, original, _ = _match(
                    (
                        (p, "Document export Transcript")
                        for p in exports.glob("*.original.md")
                    ),
                    sent,
                )
                _, translated, receipt = _match(
                    (
                        (p, "Document export Translation")
                        for p in exports.glob("*.hymt*.md")
                    ),
                    sent,
                )
                target = receipt["translation"].partition(".")[0]
                auto = (job["document"].get("options") or {}).get("to") == "auto"
                source = None
            else:
                if episodes is None:
                    episodes = _originals(data)
                # URL aliases can be absent. Bind both stages to the same episode and revision.
                original_path = next((episodes[v] for v in sent if v in episodes), None)
                if original_path is None:
                    raise ValueError("missing original")
                rev = original_path.parent
                prefix = f"{rev.parent.name} {rev.name}"
                _, original, _ = _match([(original_path, f"{prefix} Transcript")], sent)
                candidates = (
                    (p, f"{prefix}/{p.parent.name} Translation")
                    for p in rev.glob("translations/*/t*/transcript.md")
                    if re.fullmatch(r"t[1-9][0-9]*", p.parent.name)
                )
                result, translated, receipt = _match(candidates, sent)
                target = result.parent.parent.name
                if (
                    receipt.get("translation")
                    and receipt["translation"].partition(".")[0] != target
                ):
                    raise ValueError("inconsistent language")
                source = _source(rev)
            other = {"zh": "en", "en": "zh"}[target]
            if not source and not auto:
                source = _body_language(original)
            title = _title(job, original)
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            skipped += 1
            continue
        seen.add(key)
        yield title, f"{source or other}-{target}", original, translated
    if skipped:
        print(f"Skipped {skipped} unverified podcast job(s)", file=sys.stderr)
