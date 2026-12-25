#!/bin/bash
set -euo pipefail
umask 077
export GIT_TERMINAL_PROMPT=0 GH_HOST=github.com
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
repo=RyderFreeman4Logos/epistemic-radar
checkout="${XDG_STATE_HOME:-$HOME/.local/state}/epistemic-radar/publish"
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/telegram-archive-bot"
mkdir -p -- "$(dirname -- "$checkout")"
exec 9>"$checkout.lock"
flock -n 9 || exit 0
target=$(gh repo view "$repo" --json nameWithOwner,visibility,defaultBranchRef \
  --jq '[.nameWithOwner, .visibility, .defaultBranchRef.name] | join("/")') || {
  echo "Timeline preflight failed before export. Check GitHub authentication and connectivity."
  exit 1
}
test "$target" = "$repo/PUBLIC/main"
if [ ! -d "$checkout/.git" ]; then
  git clone --single-branch --branch main "https://github.com/$repo.git" "$checkout"
fi
cd -- "$checkout"
test "$(git remote get-url --all origin)" = "https://github.com/$repo.git"
test "$(git remote get-url --push --all origin)" = "https://github.com/$repo.git"
test "$(git branch --show-current)" = main
git pull --rebase --autostash
replay_dir=$(mktemp -d "$(dirname -- "$checkout")/replay.XXXXXXXX")
trap 'rm -rf -- "$replay_dir"' EXIT
cat -- "$cfg/radar-watch-keys.txt" > "$replay_dir/keys"
if [ -f "$cfg/radar-extra-watch-keys.txt" ]; then
  cat -- "$cfg/radar-extra-watch-keys.txt" >> "$replay_dir/keys"
fi
(cd -- "$root" && timeout 1800s python3 -m tools.replay_timeline --compact \
    --archive "${XDG_STATE_HOME:-$HOME/.local/state}/telegram-archive-bot/archive.sqlite" \
    --reply-store "$(dirname -- "$checkout")/replies" --fetch-context --context-depth "${RADAR_CONTEXT_DEPTH:-20}" \
    --checkpoint-dir "$(dirname -- "$checkout")" \
    --watch-keys "$replay_dir/keys" --output "$replay_dir/posts")
exported=$(date +%s)
mkdir -p -- posts
# A failed commit may leave a new day in the index that never reached HEAD.
# Rebuild the publisher's index from this replay, keeping local files intact.
if ! git diff --cached --quiet -- posts; then
  git restore --staged -- posts
fi
# A scoped history date can disappear when its last post becomes protected.
# Retire only date files that the last verified catalog owned.
if git cat-file -e HEAD:posts/catalog.json 2>/dev/null; then
  git show HEAD:posts/catalog.json > "$replay_dir/previous-catalog.json"
  python3 - "$replay_dir/previous-catalog.json" "$replay_dir/posts/catalog.json" <<'PYTHON'
import json
from pathlib import Path
import re
import subprocess
import sys

def dates(path):
    return {item["path"] for item in json.loads(path.read_bytes())["days"]
            if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}\.md", item["path"])}

stale = dates(Path(sys.argv[1])) - dates(Path(sys.argv[2]))
if stale:
    # This checkout is publisher-owned. A previous attempt may have staged
    # or replaced a generated date file before failing to commit.
    subprocess.run(["git", "rm", "-fq", "--ignore-unmatch", "--",
                    *("posts/" + name for name in sorted(stale))], check=True)
PYTHON
fi
generated=()
for file in "$replay_dir/posts/"*; do
  target="posts/${file##*/}"
  generated+=("$target")
  if ! cmp -s -- "$file" "$target"; then
    mv -T -- "$file" "$target"
  fi
done
git rm -q --ignore-unmatch -- 'posts/*.jsonl'
git add -- "${generated[@]}"
git rm -qr --ignore-unmatch -- catalog.json corpus range-observations samples
if ! git diff --cached --quiet; then
  git diff --cached --check
  git commit -m "Publish searchable timeline archive"
fi
pushed=0
if [ "$(git rev-parse HEAD)" != "$(git rev-parse origin/main)" ]; then
  git push --no-follow-tags origin HEAD:refs/heads/main
  pushed=$(date +%s)
fi
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$(git rev-parse HEAD)"

# Anchor the heartbeat to the timeline even if article commits advance main.
python3 "$root/tools/publication_receipt.py" "$(dirname -- "$checkout")/publication.json" \
  "$(git log -1 --format=%H -- posts)" "$exported" "$pushed"

# Pack repeated Markdown revisions locally after remote verification.
git -c maintenance.loose-objects.auto=512 -c pack.threads=2 -c pack.windowMemory=128m \
  maintenance run --auto --task=loose-objects
