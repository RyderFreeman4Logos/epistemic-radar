#!/bin/bash
set -euo pipefail
umask 077
export GIT_TERMINAL_PROMPT=0 GH_HOST=github.com
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
state="${XDG_STATE_HOME:-$HOME/.local/state}/epistemic-radar"
repo=RyderFreeman4Logos/epistemic-radar
url="https://github.com/$repo.git"
cd "$state/publish"
exec 8>>"$state/youtube.lock"
flock -n 8 || exit 0
test "$(git remote get-url --all origin)" = "$url"
test "$(git remote get-url --push --all origin)" = "$url"

snapshot() {
  git fetch --quiet --no-write-fetch-head --no-tags origin refs/heads/main:refs/radar/youtube
  git rev-parse refs/radar/youtube
}

scratch=$(mktemp -d "$state/youtube.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
mkdir "$scratch/youtube"
start=$(snapshot)
git show "$start:youtube/channels.json" > "$scratch/youtube/channels.json"
cmp "$root/youtube/channels.json" "$scratch/youtube/channels.json"
git ls-tree -r --name-only "$start" -- youtube > "$scratch/paths"
while read -r path; do
  if [[ "$path" =~ ^youtube/UC[-_a-zA-Z0-9]{22}\.md$ ]]; then
    git cat-file blob "$start:$path" > "$scratch/$path"
  fi
done < "$scratch/paths"

day=$(TZ=America/Los_Angeles date +%F)
options=()
if [[ ! -f "$state/youtube-full" || $(< "$state/youtube-full") != "$day" ]]; then
  options+=(--full)
fi
(cd "$root" && python3 -B -m tools.youtube_community "$scratch/youtube" "${options[@]}")

# Use a private index, leaving the timeline publisher's checkout untouched.
export GIT_INDEX_FILE="$scratch/index" GIT_WORK_TREE="$scratch"
paths=()
for path in "$scratch"/youtube/UC*.md; do
  [[ "${path##*/}" =~ ^UC[-_a-zA-Z0-9]{22}\.md$ && -s "$path" ]]
  paths+=("youtube/${path##*/}")
done
git read-tree "$start"
git add -- "${paths[@]}"
if ! git diff --cached --quiet "$start" -- youtube; then
  target=$(gh repo view "$repo" --json nameWithOwner,visibility,defaultBranchRef \
    --jq '[.nameWithOwner,.visibility,.defaultBranchRef.name] | join("/")')
  test "$target" = "$repo/PUBLIC/main"
  exec 9>>"$state/publish.lock"
  flock -w 840 9
  base=$(snapshot)
  git diff --quiet "$start" "$base" -- youtube
  git read-tree "$base"
  git add -- "${paths[@]}"
  tree=$(git write-tree)
  git diff --quiet --no-renames "$base" "$tree" -- . ':(exclude)youtube/UC*.md'
  git diff --check "$base" "$tree"
  commit=$(git commit-tree "$tree" -p "$base" -m "Update YouTube community posts")
  git push --quiet --no-follow-tags origin "$commit:refs/heads/main"
  test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$commit"
  echo "Published $commit"
fi
if (( ${#options[@]} )); then printf '%s\n' "$day" > "$state/youtube-full"; fi
