#!/bin/bash
set -euo pipefail
shopt -s inherit_errexit
umask 077
export GIT_TERMINAL_PROMPT=0 GH_HOST=github.com
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
state="${XDG_STATE_HOME:-$HOME/.local/state}/epistemic-radar"
db="$state/articles.sqlite"
checkout="$state/publish"
drafts="$HOME/rd/drafts"
python="$drafts/articles/.venv/bin/python"
exec 8>>"$state/articles.lock"
flock -n 8 || exit 0

verify() {
  local repo="RyderFreeman4Logos/$2" url="https://github.com/RyderFreeman4Logos/$2.git"
  test "$(git -C "$1" branch --show-current)" = main
  test "$(git -C "$1" remote get-url --all origin)" = "$url"
  test "$(git -C "$1" remote get-url --push --all origin)" = "$url"
  local target
  target=$(gh repo view "$repo" --json nameWithOwner,visibility,defaultBranchRef \
    --jq '[.nameWithOwner,.visibility,.defaultBranchRef.name] | join("/")') || {
    echo "Article preflight failed before indexing ($2). Check GitHub authentication and connectivity."
    exit 1
  }
  test "$target" = "$repo/$3/main"
}
verify "$checkout" epistemic-radar PUBLIC
verify "$drafts" drafts PRIVATE
# Do not touch FETCH_HEAD or the timeline publisher's checked-out branch.
snapshot() {
  git -C "$checkout" fetch --no-write-fetch-head --quiet --no-tags origin refs/heads/main:refs/radar/articles
  git -C "$checkout" rev-parse refs/radar/articles
}
start=$(snapshot)
if [[ ! -s "$db" ]] && git -C "$checkout" cat-file -e "$start:articles/README.md" 2>/dev/null; then
  echo 'Restore the article queue before publishing again.'
  exit 1
fi
scratch=$(mktemp -d "$state/articles.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
trap 'echo "article task failed at script line $LINENO"' ERR
cd "$root"
export TMPDIR="$scratch"
"$python" -B -m tools.capture_articles --snapshot "$start" --checkout "$checkout" --database "$db" \
  --archive "$drafts/radar-articles" --output "$scratch/articles"

# Leave unrelated changes and the regular Drafts push timer alone.
if [[ -s "$scratch/manifest" ]]; then
  cd "$drafts"
  git diff --cached --quiet -- radar-articles
  paths=(--pathspec-from-file="$scratch/manifest" --pathspec-file-nul)
  # A public hostname can end in .so. Only the hash-verified Markdown manifest is eligible.
  git add --force -N "${paths[@]}"
  if ! git diff --quiet -- radar-articles; then
    git commit --quiet --only -m "Archive articles referenced in Radar" "${paths[@]}"
  fi
  python3 -I - "$db" <<'PYTHON'
import hashlib
import sqlite3
import subprocess
import sys

db = sqlite3.connect(sys.argv[1])
with db:
    for name, sha in db.execute("SELECT filename,sha FROM pages WHERE status='saved' AND committed=0"):
        data = subprocess.check_output(["git","show","HEAD:radar-articles/" + name])
        if hashlib.sha256(data).hexdigest() != sha:
            sys.exit("Unexpected archived article digest")
    db.execute("UPDATE pages SET committed=1 WHERE status='saved'")
PYTHON
fi

# Build against the latest public tree without touching the live timeline checkout or its index.
test -s "$scratch/articles/README.md"
cd "$checkout"
exec 9>>"$state/publish.lock"
flock -w 840 9 || { echo "Timeline publisher busy. Retry next cycle."; exit 0; }
base=$(snapshot)
git diff --quiet "$start" "$base" -- articles
if ! git diff --quiet "$start" "$base" -- posts; then
  # Reconcile withdrawals and new mentions without another network batch.
  mv "$scratch/articles" "$scratch/old"
  (cd "$root"; "$python" -B - "$db" "$checkout" "$base" "$scratch/articles" <<'PYTHON'
import sys
from pathlib import Path
from tools.capture_articles import connect, discover, render

db = connect(sys.argv[1])
discover(db, Path(sys.argv[2]), sys.argv[3])
render(db, Path(sys.argv[4]))
PYTHON
  )
fi
tree=$(
  export GIT_INDEX_FILE="$scratch/index" GIT_WORK_TREE="$scratch"
  git read-tree "$base"
  git add --force -- articles
  git write-tree
)
git diff --no-renames --quiet "$base" "$tree" -- . ':(exclude)articles'
if [[ "$tree" = "$(git rev-parse "$base^{tree}")" ]]; then exit 0; fi
commit=$(git commit-tree "$tree" -p "$base" -m "Index articles linked from posts")
git push --quiet --no-follow-tags origin "$commit:refs/heads/main"
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$commit"
echo "Published $commit"
