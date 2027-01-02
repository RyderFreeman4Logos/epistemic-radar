#!/bin/bash
set -euo pipefail
umask 077
export GIT_TERMINAL_PROMPT=0 GH_HOST=github.com
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
repo=RyderFreeman4Logos/epistemic-radar
state="${XDG_STATE_HOME:-$HOME/.local/state}/epistemic-radar"
checkout="$state/podcasts-publish"
url="https://github.com/$repo.git"

test "$(realpath -e -- "$checkout")" = "$checkout"
cd -- "$checkout"
test -d .git
test ! -L .git
test "$(git rev-parse --show-toplevel)" = "$checkout"
test "$(git branch --show-current)" = main
test "$(git remote get-url --all origin)" = "$url"
test "$(git remote get-url --push --all origin)" = "$url"
test ! -L "$checkout.lock"
exec 8>>"$checkout.lock"
flock -n 8 || exit 0

sync_main() {
  git fetch --quiet --no-tags origin refs/heads/main
  git merge-base --is-ancestor HEAD FETCH_HEAD
  git merge --quiet --ff-only --no-overwrite-ignore FETCH_HEAD
}

check_output() {
  if [[ -e podcasts || -L podcasts ]]; then
    local bad
    bad=$(find podcasts -regextype posix-extended ! \( \
      -type d -regex 'podcasts(/[0-9a-f]{64})?' -o \
      -type f -links 1 -regex 'podcasts/(README\.md|[0-9a-f]{64}/(translation\.)?(en|zh)\.md)' \) -print -quit)
    test -z "$bad" || { echo 'Unexpected podcast path or link' >&2; exit 1; }
  fi
  if [[ -e podcast-files || -L podcast-files ]]; then
    local bad
    bad=$(find podcast-files -regextype posix-extended ! \
      \( -type d -regex 'podcast-files(/[a-z-]+)?' -o \
         -type f -links 1 -regex 'podcast-files/(([a-z-]+/)?README\.md|[a-z-]+/[a-f0-9]{64}\.(md|srt))' \) -print -quit)
    test -z "$bad" || { echo 'Unexpected podcast delivery path or link' >&2; exit 1; }
  fi
}

git diff --cached --quiet
sync_main
check_output
# Generate in isolation. Failed pushes must never seed a later release.
scratch=$(mktemp -d "$state/podcasts.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
manifest="$scratch/manifest"
mkdir "$scratch/history" "$scratch/export"
git ls-files -z -- podcasts podcast-files | git checkout-index --prefix="$scratch/history/" -z --stdin
(cd -- "$root" && python3 -B -m tools.sync_podcasts --output "$scratch/export/podcasts" \
  --history "$scratch/history/podcasts" --manifest "$manifest")
base=$(git rev-parse HEAD)
tree=$(
export GIT_INDEX_FILE="$scratch/index" GIT_WORK_TREE="$scratch/export"
git read-tree "$base"
python3 -I - "$manifest" <<'PYTHON'
import hashlib
from pathlib import Path
import re
import subprocess
import sys

expected = {}
allowed = rb"(podcasts/(?:README\.md|[0-9a-f]{64}/(?:translation\.)?(?:en|zh)\.md)|podcast-files/(?:README\.md|(?:originals|translations|subtitles-(?:en|zh)|audio-(?:source|original|translated|swapped|dubbed))/README\.md|(?:originals|translations)/[0-9a-f]{64}\.md|subtitles-(?:en|zh)/[0-9a-f]{64}\.srt))"
for line in Path(sys.argv[1]).read_bytes().splitlines():
    match = re.fullmatch(rb"([0-9a-f]{64})  " + allowed, line)
    if not match or match[2] in expected:
        sys.exit("Invalid podcast manifest")
    expected[match[2]] = match[1]
if b"podcasts/README.md" not in expected:
    sys.exit("Missing podcast index")
subprocess.run(["git", "add", "--pathspec-from-file=-"], input=b"\n".join(expected), check=True)
tree = subprocess.check_output(["git", "write-tree"]).strip()
paths = subprocess.check_output(["git", "diff", "--no-renames", "--name-only", "-z", "HEAD", tree])
for path in paths.split(b"\0")[:-1]:
    if path not in expected:
        sys.exit("Unexpected staged file")
    blob = subprocess.check_output(["git", "cat-file", "blob", tree + b":" + path])
    if hashlib.sha256(blob).hexdigest().encode() != expected[path]:
        sys.exit("Staged podcast differs from generated content")
print(tree.decode())
PYTHON
)
if [[ "$tree" = "$(git rev-parse 'HEAD^{tree}')" ]]; then exit 0; fi
# Rebase only over unrelated timeline publications, never over changed transcripts.
test ! -L "$state/publish.lock"
exec 9>>"$state/publish.lock"
# The timeline replay holds this lock for up to 30 minutes. Keep verified work.
if ! flock -n 9; then
  echo "Podcast files verified. Waiting for the Radar publisher."
  flock -w 1920 9 || { echo "Radar publisher still busy. Retry next cycle." >&2; exit 1; }
fi
target=$(gh repo view "$repo" --json nameWithOwner,visibility,defaultBranchRef \
  --jq '[.nameWithOwner, .visibility, .defaultBranchRef.name] | join("/")')
test "$target" = "$repo/PUBLIC/main"
sync_main
check_output
git diff --quiet "$base" HEAD -- podcasts podcast-files
if [[ "$(git rev-parse HEAD)" != "$base" ]]; then
  tree=$(export GIT_INDEX_FILE="$scratch/index"
    git read-tree -m "$base" HEAD "$tree"
    git write-tree)
fi
message="Publish bilingual podcast transcripts"
if grep -q '  podcast-files/' "$manifest"; then message="Publish pod2notion transcripts, subtitles and audio links"; fi
commit=$(git commit-tree "$tree" -p HEAD -m "$message")
git push --no-follow-tags origin "$commit:refs/heads/main"
git merge --quiet --ff-only "$commit"
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$commit"
