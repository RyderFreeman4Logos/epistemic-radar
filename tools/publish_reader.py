"""Project verified public captures from Git into a dedicated static Pages branch."""

import argparse
import fcntl
import json
import os
import re
import subprocess
import tempfile
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

from .manual_captures import KEY, unpack_capture
from .publish_captures import REPO, URL, blob, git, manifest, tree

ASSETS = ("index.html", "reader.js", "reader.css")
BRANCH = "refs/heads/gh-pages"
BUILD = "reader-build.txt"
LIVE = f"https://ryderfreeman4logos.github.io/epistemic-radar/{BUILD}"


def site_files(ref, *paths):
    files = {}
    for entry in git("ls-tree", "-rz", ref, "--", *paths).split(b"\0"):
        if entry:
            header, name = entry.split(b"\t", 1)
            if not header.startswith(b"100644 blob "):
                raise ValueError("unexpected site file type")
            files[name.decode()] = header.split()[-1].decode()
    return files


def marker(files):
    digest = sha256()
    for name, oid in sorted(files.items()):
        if name != BUILD:
            digest.update(f"{oid} {name}\0".encode())
    return f"epistemic-radar-reader-v1 {digest.hexdigest()}\n".encode()


def build(ref, destination):
    captures = tree(ref)
    records = manifest(captures)
    assets = site_files(ref, "tools/reader")
    files = {}
    shards = defaultdict(list)
    destination.mkdir()

    def emit(name, data):
        path = destination / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
        files[name] = blob(data)

    # One process, bounded memory, no checkout filters or working-tree inputs.
    with subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as batch:
        def read(name):
            oid = captures[name] if name.startswith("captures/") else assets[name]
            batch.stdin.write(oid.encode() + b"\n")
            batch.stdin.flush()
            actual, kind, size = batch.stdout.readline().split()
            data = batch.stdout.read(int(size))
            if actual.decode() != oid or kind != b"blob" or batch.stdout.read(1) != b"\n" or blob(data) != oid:
                raise ValueError("invalid archive object")
            return data

        for name in ASSETS:
            emit(name, read("tools/reader/" + name))
        for key, record in sorted(records.items()):
            path = record["path"]
            if not (record["bodies"] or re.match(r"captures/(?:(?:www|mobile|m)\.)?(?:x|twitter)\.com/", path)):
                continue
            main = dict(unpack_capture(record, read))[record["main"]]
            emit(f"threads/{key}.md", main)
            shards[key[:2]].append(f"{key}\t{path}\t{sha256(main).hexdigest()}\n".encode())
    if batch.returncode or not shards:
        raise ValueError("failed to build reader")
    for prefix, lines in shards.items():
        emit(f"captures/lookup-{prefix}.tsv", b"".join(lines))
    emit("catalog.tsv", b"".join(line for lines in shards.values() for line in lines))
    emit(".nojekyll", b"")
    emit(BUILD, marker(files))
    return files


def write_tree(site, files):
    paths = b"".join(os.fsencode(site / name) + b"\n" for name in files)
    hashed = git("hash-object", "-w", "--no-filters", "--stdin-paths", data=paths).decode().splitlines()
    if hashed != list(files.values()):
        raise ValueError("site bytes changed")
    env = dict(os.environ, GIT_INDEX_FILE=str(site.parent / "index"))
    entries = b"".join(f"100644 {oid}\t{name}\0".encode() for name, oid in files.items())
    git("update-index", "-z", "--index-info", env=env, data=entries)
    result = git("write-tree", env=env).decode().strip()
    if site_files(result) != files:
        raise ValueError("unexpected site tree")
    return result


def remote_head():
    rows = git("ls-remote", "--refs", "origin", BRANCH).splitlines()
    return rows[0].split()[0].decode() if rows else None


def project(manual):
    target = subprocess.check_output([
        "gh", "repo", "view", REPO, "--json", "nameWithOwner,visibility,defaultBranchRef",
        "--jq", '[.nameWithOwner,.visibility,.defaultBranchRef.name] | join("/")',
    ]).decode().strip()
    if target != REPO + "/PUBLIC/main":
        raise ValueError("unexpected remote")
    previous = remote_head()
    refs = ["refs/heads/main:refs/radar/reader-main"]
    if previous:
        refs.append(BRANCH + ":refs/radar/reader-pages")
    git("fetch", "--quiet", "--no-write-fetch-head", "--no-tags", "--refmap=", "origin", *refs)
    source = git("rev-parse", "refs/radar/reader-main").decode().strip()
    with tempfile.TemporaryDirectory(dir=manual) as scratch:
        site = Path(scratch) / "site"
        files = build(source, site)
        if previous:
            old = site_files(previous)
            if old.get(BUILD) != blob(marker(old)):
                raise ValueError("refusing to overwrite an unrelated gh-pages branch")
            if any(files.get(name) != oid for name, oid in old.items() if name.startswith("threads/")):
                raise ValueError("existing reader thread changed or missing")
            if old == files:
                return previous
        candidate = write_tree(site, files)
    parent = ["-p", previous] if previous else []
    commit = git("commit-tree", candidate, *parent, "-m", f"Publish Radar reader from {source}").decode().strip()
    git("push", "--quiet", "--no-follow-tags", "origin", f"{commit}:{BRANCH}")
    return commit


def live(commit):
    expected = git("cat-file", "blob", f"{commit}:{BUILD}")
    url = LIVE + "?rev=" + commit
    try:
        with urlopen(url, timeout=20) as response:
            return response.geturl() == url and response.read(len(expected) + 1) == expected
    except HTTPError as error:
        if error.code != 404:
            raise
        return False


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        stream.write(data)
    os.replace(stream.name, path)


def mark_ready(manual, commit):
    ready = manual / "pages-ready"
    ready.mkdir(mode=0o700, exist_ok=True)
    if ready.is_symlink() or ready.stat().st_uid != os.getuid() or ready.stat().st_mode & 0o077:
        raise ValueError("unsafe ready directory")
    for line in git("cat-file", "blob", f"{commit}:catalog.tsv").decode().split("\n"):
        if not line:
            continue
        key, _, digest = line.split("\t")
        if not KEY.fullmatch(key) or not re.fullmatch("[a-f0-9]{64}", digest):
            raise ValueError("invalid reader entry")
        path = ready / key
        data = (digest + "\n").encode()
        if path.is_symlink() or not path.exists() or path.read_bytes() != data or path.stat().st_mode & 0o777 != 0o600:
            atomic(path, data)


def publish(state):
    manual = state / "manual"
    if not manual.is_dir() or manual.is_symlink() or manual.stat().st_uid != os.getuid() or manual.stat().st_mode & 0o077:
        raise ValueError("unsafe working directory")
    with (manual / "reader.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        receipts = manual / "receipts.jsonl"
        code = git("ls-tree", "-rz", "HEAD", "--", "tools/reader", "tools/publish_reader.py",
                   "tools/publish_captures.py", "tools/manual_captures.py", "tools/capture_tweets.py")
        trigger = [sha256(code).hexdigest(), receipts.stat().st_mtime_ns if receipts.exists() else None]
        receipt = manual / "reader.json"
        status = json.loads(receipt.read_bytes()) if receipt.exists() else {}
        changed = status.get("trigger") != trigger
        if not changed and status["ready"]:
            return
        checkout = state / "publish"
        os.chdir(checkout)
        if (Path.cwd() != checkout or not (checkout / ".git").is_dir()
                or git("remote", "get-url", "--all", "origin").decode().splitlines() != [URL]
                or git("remote", "get-url", "--push", "--all", "origin").decode().splitlines() != [URL]):
            raise ValueError("unexpected checkout")
        if changed:
            status = {"trigger": trigger, "commit": project(manual), "ready": False}
            atomic(receipt, json.dumps(status).encode())
        commit = status["commit"]
        if remote_head() != commit:
            raise ValueError("reader branch changed before readback")
        if live(commit):
            mark_ready(manual, commit)
            status["ready"] = True
            atomic(receipt, json.dumps(status).encode())
        print(json.dumps(status))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, help="build locally into a new directory, without publication")
    parser.add_argument("--ref", help="local Git revision for --build (default HEAD)")
    args = parser.parse_args()
    os.umask(0o077)
    os.environ.update(GIT_TERMINAL_PROMPT="0", GH_HOST="github.com", GIT_NO_REPLACE_OBJECTS="1")
    if args.build:
        source = git("rev-parse", "--verify", "--end-of-options", (args.ref or "HEAD") + "^{tree}").decode().strip()
        files = build(source, args.build)
        print(json.dumps({"files": len(files), "threads": sum(n.startswith("threads/") for n in files)}))
    elif args.ref:
        parser.error("--ref requires --build")
    else:
        home = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local/state"))
        publish(home / "epistemic-radar")


if __name__ == "__main__":
    main()
