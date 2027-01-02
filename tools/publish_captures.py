"""Append verified article bundles through the same lock as other Radar publishers."""

import argparse
import fcntl
import json
import os
import re
import subprocess
import tempfile
from collections import Counter
from hashlib import sha1, sha256
from pathlib import Path

from .manual_captures import (
    KEY,
    SEPARATOR,
    compile_capture,
    indexes,
    load_files,
    public_files,
    safe_name,
    unpack_capture,
)

REPO = "RyderFreeman4Logos/epistemic-radar"
URL = f"https://github.com/{REPO}.git"


def git(*args, data=None, env=None):
    return subprocess.check_output(["git", *args], input=data, env=env)


def tree(ref):
    result = {}
    for item in git("ls-tree", "-rz", ref, "--", "captures").split(b"\0"):
        if not item:
            continue
        header, raw = item.split(b"\t", 1)
        if not header.startswith(b"100644 blob "):
            raise ValueError("non-regular capture")
        result[raw.decode()] = header.split()[-1].decode()
    return result


def blob(raw):
    return sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def manifest(previous):
    oids = [oid for name, oid in previous.items() if re.fullmatch(r"captures/lookup-[0-9a-f]{2}\.tsv", name)]
    records = {}
    if not oids:
        if previous:
            raise ValueError("missing capture index")
        return records
    import io
    stream = io.BytesIO(git("cat-file", "--batch", data="".join(s+"\n" for s in oids).encode()))
    for oid in oids:
        actual, kind, size = stream.readline().split()
        data = stream.read(int(size))
        if actual.decode() != oid or kind != b"blob" or stream.read(1) != b"\n" or blob(data) != oid:
            raise ValueError("corrupt index")
        for line in data.decode().split("\n"):
            if not line:
                continue
            key, name, raw = line.split("\t", 2)
            record = json.loads(raw)
            if (key in records or not KEY.fullmatch(key) or record["path"] != name or name not in previous
                    or previous.get(f"captures/lookup-{key[:2]}.tsv") != oid):
                raise ValueError("invalid index entry")
            records[key] = record
    return records


def recover_summary(folder, origin, original, current, objects, previous, repair):
    """Only prepend a verified summary. Keep the public URL and packed body stable."""
    if (not origin or not current or original["main"] != "article.md" or original["summary"]
            or folder.parent.is_symlink()):
        raise ValueError("not a published URL missing its summary")
    path = original["path"]
    if repair:
        for directory in (folder.parent, folder):
            if (not directory.is_dir() or directory.is_symlink() or directory.stat().st_uid != os.getuid()
                    or directory.stat().st_mode & 0o077):
                raise ValueError("unsafe summary repair directory")
        proposed = load_files(folder)
        names = [n for n in proposed if n.endswith(".md") and n != "summary.md"]
        if len(names) != 1 or public_files(proposed) != proposed:
            raise ValueError("invalid summary repair")
        name = names[0]
        summary = proposed.get("summary.md", b"")
        if (not summary.startswith(b"# Summary\n\n") or not summary.split(b"\n")[2].strip()
                or b"\0" in summary or not re.fullmatch(
                    rb"# Summary\n\n[^\r\n]+\n\nSource: " + re.escape(origin.encode()) + rb"\n", summary)):
            raise ValueError("invalid summary or source")
        if (sha256(proposed[name]).hexdigest() != dict(original["files"])["article.md"]
                or not re.fullmatch(r"[\w-]+\.md", name)
                or name.casefold() in {"article.md", "article_zh.md", "agents.md", "claude.md", "gemini.md", "skill.md"}
                or name in dict(original["files"]) or len(summary) > 1024 * 1024):
            raise ValueError("invalid title, summary, source or article digest")
    else:
        # A later cache hit need not retain the private repair directory.
        name = current["main"]
        if not current.get("summary") or path not in previous:
            raise ValueError("missing prior summary")
        summary = git("cat-file", "blob", previous[path])[:current["summary"][0]]
    result = dict(original, main=name, recovered_from="article.md",
                  files=[[name if n == "article.md" else n, h] for n, h in original["files"]],
                  summary=[len(summary), sha256(summary).hexdigest()])
    if current != result:
        if not repair or current != original or previous.get(path) != blob(objects[path]):
            raise ValueError("conflicting summary repair")
    objects[path] = summary + SEPARATOR + objects[path]
    return result


def render(items, keys, records, previous, scratch, approved=None, *, repair=False):
    changes = {}
    accepted, failures = [], {}
    for key in sorted(keys):
        files = {}

        def emit(name, data, files=files):
            if not safe_name(name).startswith("captures/") or files.setdefault(name, data) != data:
                raise ValueError("ambiguous file")

        try:
            if not KEY.fullmatch(key):
                raise ValueError("invalid capture key")
            raw = load_files(items / key)
            origin = None
            if key in (approved or {}):
                if {n:sha256(d).hexdigest() for n,d in raw.items()} != approved[key]:
                    raise ValueError("historical source has changed")
            elif len(key) == 32:
                source = items.parent / "origins" / key
                if source.is_symlink() or not source.is_file():
                    raise ValueError("missing public request URL")
                origin = source.read_text().removesuffix("\n")
                if not origin or "\n" in origin:
                    raise ValueError("invalid public request URL")
            elif os.getenv("RADAR_CAPTURE_UPLOADS") != "1":
                raise ValueError("private document")
            record = compile_capture(key, items / key, emit, origin=origin)
            if dict(unpack_capture(record, files.__getitem__)) != public_files(raw):
                raise ValueError("round trip mismatch")
            old = records.get(key)
            replacing = None
            if repair or (old and old.get("recovered_from") == "article.md"):
                record = recover_summary(items.parent / "summary-repairs" / key, origin, record,
                                         old, files, previous, repair)
                if old != record:
                    replacing = record["path"]
                restored = dict(unpack_capture(record, files.__getitem__))
                restored.pop("summary.md")
                restored["article.md"] = restored.pop(record["main"])
                if restored != public_files(raw):
                    raise ValueError("repaired body changed")
            if old and old != record and not replacing:
                raise ValueError("conflicting existing capture")
            for name, data in files.items():
                existing = changes.get(name, previous.get(name))
                if existing is not None and existing != blob(data) and (name != replacing or name in changes):
                    raise ValueError("conflicting article path")
        except (ValueError, UnicodeError, OSError) as exc:
            failures[key] = str(exc) if type(exc) is ValueError else type(exc).__name__
            continue
        accepted.append(key)
        records[key] = record
        for name, data in files.items():
            if name == replacing or (name not in previous and name not in changes):
                path = scratch / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                changes[name] = blob(data)
    if changes:
        for name, lines in indexes(records):
            data = ("\n".join(lines) + "\n").encode()
            oid = blob(data)
            if previous.get(name) == oid:
                continue
            path = scratch / safe_name(name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            changes[name] = oid
    return changes, accepted, failures


def stage(scratch, base, previous, changes):
    if not changes:
        return git("rev-parse", base + "^{tree}").decode().strip()
    env = dict(os.environ, GIT_WORK_TREE=str(scratch), GIT_INDEX_FILE=str(scratch / "index"),
               GIT_LITERAL_PATHSPECS="1")
    git("read-tree", base, env=env)
    names = b"".join(name.encode() + b"\0" for name in changes)
    git("add", "-f", "--pathspec-from-file=-", "--pathspec-file-nul", data=names, env=env)
    result = git("write-tree", env=env).decode().strip()
    if tree(result) != previous | changes:
        raise ValueError("candidate does not match the verified manifest")
    git("diff", "--no-renames", "--quiet", base, result, "--", ".", ":(exclude)captures")
    return result


def snapshot():
    git("fetch", "--quiet", "--no-write-fetch-head", "--no-tags", "origin",
        "refs/heads/main:refs/radar/captures")
    return git("rev-parse", "refs/radar/captures").decode().strip()


def publish(state, dry_run, repairs=()):
    manual = state / "manual"
    for directory in (manual, manual / "pending", manual / "items"):
        if (not directory.is_dir() or directory.is_symlink() or directory.stat().st_uid != os.getuid()
                or directory.stat().st_mode & 0o077):
            raise ValueError("unsafe working directory")
    lock = (manual / "lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX if repairs else fcntl.LOCK_EX | fcntl.LOCK_NB)
    if any(not re.fullmatch(r"[0-9a-f]{32}", key) for key in repairs):
        raise ValueError("expected complete URL capture keys")
    markers = dict.fromkeys(repairs)
    for file in (() if repairs else (manual / "pending").iterdir()):
        if not KEY.fullmatch(file.name) or file.is_symlink() or file.read_bytes() != (file.name + "\n").encode():
            raise ValueError("invalid marker")
        markers[file.name] = file.stat().st_ino
    if not markers:
        return
    checkout = state / "publish"
    os.chdir(checkout)
    if (Path.cwd() != checkout or not (checkout / ".git").is_dir()
            or git("remote", "get-url", "--all", "origin").decode().splitlines() != [URL]
            or git("remote", "get-url", "--push", "--all", "origin").decode().splitlines() != [URL]):
        raise ValueError("unexpected checkout")
    start = snapshot()
    previous = tree(start)
    records = manifest(previous)
    with tempfile.TemporaryDirectory(dir=manual) as work:
        scratch = Path(work)
        legacy = manual / "approved.json"
        approved = json.loads(legacy.read_bytes()) if legacy.is_file() else {}
        changes, accepted, failed = render(manual / "items", markers, records, previous, scratch, approved, repair=bool(repairs))
        receipt = {
            "accepted": len(accepted), "failed": len(failed), "total": len(records),
            "changed": len(changes), "reasons": Counter(failed.values()), "base": start,
            "dry_run": dry_run,
        }
        if repairs and failed:
            raise SystemExit("No repairs published. Check the selected keys and prepared files.")
        if not repairs and not dry_run:
            (manual / "rejected.json").write_text(json.dumps(failed))
        if changes:
            candidate = stage(scratch, start, previous, changes)
            if not dry_run:
                target = subprocess.check_output([
                    "gh", "repo", "view", REPO, "--json", "nameWithOwner,visibility,defaultBranchRef",
                    "--jq", '[.nameWithOwner,.visibility,.defaultBranchRef.name] | join("/")',
                ]).decode().strip()
                if target != REPO + "/PUBLIC/main":
                    raise ValueError("unexpected remote")
                with (state / "publish.lock").open("a") as shared:
                    fcntl.flock(shared, fcntl.LOCK_EX)
                    base = snapshot()
                    if base != start:
                        if tree(base) != previous:
                            raise ValueError("captures changed during publication")
                        candidate = stage(scratch, base, previous, changes)
                    message = ("Recover missing article titles and summaries without changing source links"
                               if repairs else "Archive verified manual captures and index tweet context")
                    commit = git("commit-tree", candidate, "-p", base, "-m", message).decode().strip()
                    git("push", "--quiet", "--no-follow-tags", "origin", commit + ":refs/heads/main")
                    if git("ls-remote", "origin", "refs/heads/main").split()[0].decode() != commit:
                        raise ValueError("remote changed before readback")
                    receipt["commit"] = commit
        print(json.dumps(receipt, sort_keys=True))
        if not dry_run:
            with (manual / "receipts.jsonl").open("a") as stream:
                stream.write(json.dumps(receipt) + "\n")
            for key in (() if repairs else accepted):
                file = manual / "pending" / key
                if file.stat().st_ino == markers[key]:
                    file.unlink()
        if failed:
            raise SystemExit("Some captures were held for review")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--repair-summary", nargs="+", default=(), metavar="KEY",
                        help="only recover named copies prepared for these published URL keys")
    args = parser.parse_args()
    os.umask(0o077)
    os.environ.update(GIT_TERMINAL_PROMPT="0", GH_HOST="github.com")
    home = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
    publish(home / "epistemic-radar", args.dry_run, args.repair_summary)


if __name__ == "__main__":
    main()
