#!/bin/bash
set -euo pipefail
umask 077
export GIT_TERMINAL_PROMPT=0
root=$(cd -- "$(dirname -- "$0")/.." && pwd)
repo=RyderFreeman4Logos/epistemic-radar
checkout="${XDG_STATE_HOME:-$HOME/.local/state}/epistemic-radar/publish"
cfg="${XDG_CONFIG_HOME:-$HOME/.config}/telegram-archive-bot"
mkdir -p -- "$(dirname -- "$checkout")"
exec 9>"$checkout.lock"
flock -n 9 || exit 0
test "$(gh repo view "$repo" --json visibility,defaultBranchRef --jq '[.visibility, .defaultBranchRef.name] | join("/")')" = PRIVATE/main
if [ ! -d "$checkout/.git" ]; then
  git clone --single-branch --branch main "https://github.com/$repo.git" "$checkout"
fi
cd -- "$checkout"
test "$(git remote get-url origin)" = "https://github.com/$repo.git"
test "$(git branch --show-current)" = main
git pull --rebase --autostash
sync_failed=0
if python3 "$root/tools/sync_corpus.py" --bot "$HOME/.local/bin/telegram-archive-bot" \
    --config "$cfg/config.toml" --watch-keys "$cfg/radar-watch-keys.txt" --output "$checkout"; then
  git add -- catalog.json
  if [ -d corpus ]; then
    git add -- corpus
  fi
else
  printf '%s\n' "DA09 refresh failed; retaining the last successfully published catalog" >&2
  sync_failed=1
fi
replay_dir=$(mktemp -d "$(dirname -- "$checkout")/replay.XXXXXXXX")
trap 'rm -rf -- "$replay_dir"' EXIT
if (cd -- "$root" && timeout 120s python3 -m tools.replay_timeline \
    --archive "${XDG_STATE_HOME:-$HOME/.local/state}/telegram-archive-bot/archive.sqlite" \
    --watch-keys "$cfg/radar-watch-keys.txt" --output "$replay_dir"); then
  mkdir -p -- range-observations
  cp -- "$replay_dir/"* range-observations/
  git add -- range-observations
else
  printf '%s\n' "Timeline observation refresh failed; retaining the last successful index" >&2
  sync_failed=1
fi
if ! git diff --cached --quiet; then
  git diff --cached --check
  git commit -m "Sync scoped DA09 links and coverage"
fi
if [ "$(git rev-parse HEAD)" != "$(git rev-parse origin/main)" ]; then
  git push origin HEAD:refs/heads/main
fi
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$(git rev-parse HEAD)"
exit "$sync_failed"
