# Operations

The canonical writer is the existing `telegram-archive-bot.service` user unit.
Its SQLite database and CAS move and restore together. The publisher reads
successful timeline pages in a read-only SQLite transaction, verifies the
retained responses, and writes searchable post records to the public Git checkout.

## Collection

Use the same configuration as the existing service. Inspect status without
sending messages or modifying provider jobs.

```sh
bot="$HOME/.local/bin/telegram-archive-bot"
cfg="$HOME/.config/telegram-archive-bot/config.toml"
"$bot" --config "$cfg" recovery-status
"$bot" --config "$cfg" daily-status --limit 20
"$bot" --config "$cfg" daily-capture-status
"$bot" --config "$cfg" reader-status
"$bot" --config "$cfg" failure-report-status --limit 20
```

To pause and resume the single collector, use
`systemctl --user stop telegram-archive-bot.service` and
`systemctl --user start telegram-archive-bot.service`. Verify the service's
`MainPID` and its `service_started` journal event, then run the commands
above. The deployed RC5 process runs SQLite and retained-object checks in
its startup doctor. The publication lock can block status and export commands
until this finishes. On the December 6 restore, a separate full verification
of the restored store took about 108 minutes and checked 679,483 retained
objects. Check the live process and its I/O before retrying startup.

Read the producer's
[recovery procedure](https://github.com/RyderFreeman4Logos/telegram-archive-bot/blob/main/docs/recovery.md)
before opening a restored state or clearing a recovery hold. Only the set
of day plans for Los Angeles is backfilled. Use bounded inclusive ranges
starting 2026-11-27. Dry-run every range, then repeat the command without
`--dry-run` when ready. Local operator receipts can include watch identifiers.

## YouTube community posts

The watch list in [youtube/channels.json](../youtube/channels.json) maps public
channel IDs to display names. Each channel has one searchable Markdown file.
The first run follows the public Posts tab to the end. The publisher checks
every 30 minutes until it sees a page of known posts and scans all pages again
on the first successful run of each Los Angeles day. New and edited posts
are checked against their detail pages for identity and publication time.
Missing posts remain in the archive. Deleted or members-only posts that never
appeared publicly and comments are outside the coverage.

Install the units alongside the existing timeline publisher. They share
`publish.lock` during publication only. The journal reports the stopping
condition, distinct IDs seen, new IDs and archive size. A failed scan leaves
the previous public files in place.

```sh
install -m 600 systemd/epistemic-radar-youtube.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now epistemic-radar-youtube.timer
systemctl --user start epistemic-radar-youtube.service
journalctl --user -u epistemic-radar-youtube.service -n 12
```

## New X accounts

Before adding any new accounts, install a compatible collector CLI with
`daily-backfill --watch-key` at `~/.local/bin/telegram-archive-bot-backfill`.
Initialize once with the **existing** approved roster. Keep the resulting
private `radar-watch-joins.json` alongside both watch lists and back it up
with them. If the ledger goes missing, restore it from backup.

```sh
cfg="$HOME/.config/telegram-archive-bot"
python3 -m tools.watch_backfill --initialize --config "$cfg/config.toml" \
  --bot "$HOME/.local/bin/telegram-archive-bot-backfill" --watch-keys "$cfg/radar-watch-keys.txt"
```

Add each new account to the collector and an approved list as usual. The
five-minute retry service records the first Los Angeles date it sees the
enabled binding. It previews and queues that day and the preceding 21
calendar days for up to three accounts per run. The collector fetches
the author's posts and replies with the existing provider limits. Earlier
approved history stays available. Existing days, cursors and failures are
preserved. Recovery holds defer admission. Use `--dry-run` in place of
`--initialize` to count pending accounts without changing the ledger or queue.

## Backfill retries

`epistemic-radar-backfill-retry.timer` reserves quarter hours for recoverable
failures from November 27 through the current Los Angeles day after the collector
exhausts its own retry budget. Each run can requeue up to eight windows from
the approved watch list through the collector's `daily-retry` command. The
collector retains the cursor, attempts, and pages and remains the only
process that fetches timelines.

When both queues are busy, each batch starts with four slots for the current
Los Angeles day and four for earlier dates. Today's slots are shared between
empty Fx cursor repairs and other due retries. Each queue can use the other's
unused slots. For Fx, a window is stale if it has no verified homepage or its
latest one is over two hours old. Age starts when the matching attempt began.
Only a stored page 1 with HTTP 200 and a JSON null request cursor counts.

Repairs normally receive half of today's slots. Stale repairs go first, oldest
homepage first. When ordinary retries are waiting on stale windows, repairs
with recent homepages can lend slots down to one repair per batch.

Ordinary retries always keep the earliest due window. With two or more slots
they also include the earliest eligible window with no stored page whose last
Fx homepage request returned HTTP 500, if any. Remaining slots favor stale
windows that can checkpoint the homepage, then stale continuations. Within
each group missing homepages come first, followed by the oldest homepages,
with ties broken by eligibility. A replay of an overlap page cannot establish
a new homepage checkpoint. Ranking changes neither cooldowns nor cursors.

The journal fields `selected_today` and `selected_history` count selected
windows, including repairs. The results field records whether the collector
accepted them. A successful page fetch needs its own receipt.

For closed Fx dates with a verified post-close homepage, the timer checks
up to nine recent attempts before requeueing an exhausted HTTP 200 cursor
gap. A stalled response must have zero saved pages and a matching request
and scan cursor. The timer also verifies the retained response size and
SHA-256, an empty result list, and the same bottom cursor. Only small
responses up to 8 KiB qualify. It stops looking back when pages or scan
depth change. An intervening interruption or transient failure cannot prove
progress. A new failure still follows its own retry policy.

Two such responses for the same cursor delay the next probe for three days
from the latest failure. Three at the same depth delay it for seven days,
even if an overlap replay rotates the token. After that, at most one probe
can use a spare slot in a normal batch, oldest deadline first. A busy
evidence query or unreadable supporting blob defers the affected candidate
until the next check. Queries have a one-second lock wait and two-second
progress deadline. The journal reports verified holds, inconclusive checks
and selected probes separately. Nothing resets a closed cursor, removes
history or marks a gap complete. Current-day repairs and closed dates
missing a verified head keep their normal eligibility.

The timer runs every five minutes with `--adaptive`. The quarter-hour run
keeps the full mixed batch above. Between quarter hours, only overdue Fx
windows for today's stale feeds are considered. Each extra run prioritizes
direct homepage requests and verified repairs, then the oldest continuations.
It adds at most four windows, capped by eight pending operator retries and
60 ready producer windows. If the oldest ready work has waited 30 minutes
or the backlog or freshness check is unavailable, that run adds nothing.
For the original cadence, restore both the old timer and service files together.

The initial delay ranges from 30 minutes for transient transport and server
errors to six hours for timeline availability errors. The delay grows with
retries up to 24 hours. A later provider `Retry-After` or native due time takes
precedence. Eligible failures can be retried in later runs without a fixed
round limit. Access denials and unresolved coverage evidence remain visible
as gaps. A recovery hold pauses queueing.
For an open Fx window that exhausted its automatic retries on HTTP 500
with no positive Retry-After, count the attempts since the last verified
successful page checkpoint when computing the local delay. The checkpoint
must have a stored HTTP 200 tail page. Overlap alone, a partial failure and
an empty settlement do not qualify. Missing evidence retains the lifetime
attempt count. This adjustment never changes the original attempt numbers.

For closed dates, the retry service requires an existing post-close attempt.
The collector schedules the first post-close pass and validates its coverage.

If `telegram-archive-bot-fx-repair` is installed beside the producer binary,
the same timer can recover open-day Fx windows stuck on an empty page that
repeats the request cursor. The maintenance command validates the retained
response and cooldown before resetting the cursor to the homepage. It shares
the existing retry batch and leaves the collector running.

Check the schedule with
`systemctl --user status epistemic-radar-backfill-retry.timer` and read the
latest queue counts with
`journalctl --user -u epistemic-radar-backfill-retry.service`.

## GitHub updates

`tools/publish-corpus.sh` verifies that the destination is `PUBLIC/main` and publishes
one Markdown file per date under `posts/`, plus a date index, a small JSON catalog, and undated reposts.
The publisher checkout is `~/.local/state/epistemic-radar/publish`. Raw responses,
retry state and DA09 working snapshots stay with the producer.

Install `systemd/epistemic-radar-corpus.timer` in the user systemd directory.
It waits two minutes after each publish run finishes before starting the next
one. Each run commits changed archive files and pushes unpublished commits.
Install `systemd/epistemic-radar-corpus.service.d/replay-timeout.conf` alongside
the service in its matching drop-in directory. This allows a 30-minute replay
within a 35-minute systemd start timeout. The SQLite reader checks the WAL
after 240 seconds. It can continue up to 480 seconds while the WAL remains
under 128 MiB. A missing or unreadable WAL ends the extension. The cold
scan verifies retained blobs after closing the read transaction.
The publisher replaces only changed files. After verifying the remote commit,
it asks Git to pack loose objects in the private local checkout when the
count reaches 512. Git drops redundant loose copies on a later maintenance
pass. The task runs under the same publication lock.

On resume, the collector can see new posts on the last page of a previous
scan. The publisher also reads these Fx responses from the saved overlap
digest of a finished attempt or its first page. It verifies their bytes and
merges duplicate posts by ID. Only the original page checkpoints contribute
to homepage coverage and complete-window counts.

The publisher keeps a private, compressed replay checkpoint next to its
checkout at `~/.local/state/epistemic-radar/publish.replay.gz`. It rechecks
the size and SHA-256 of every input page, parses new pages and rebuilds the
Markdown from the combined records. A damaged checkpoint, removed input,
new local date or parser change triggers a full replay. The checkpoint is
optional and limited to 192 MiB of uncompressed JSON. If a date drops out of
the current catalog, the publisher removes the corresponding tracked date
file from the new revision. Earlier versions remain available in Git.

The publish scope combines `radar-watch-keys.txt` with the optional
`radar-extra-watch-keys.txt` under `~/.config/telegram-archive-bot/`. A line
in the supplemental list can add an ISO start date after its watch key, such
as `x-example 2026-09-11`. Both publication and backfill retries honor the
earlier of the explicit date and the three-week lookback for new accounts.
Existing supplemental keys without dates keep the usual November 27
publication and December 7 retry defaults.
Both files use mode 0600. Check the current unit with
`systemctl --user status epistemic-radar-corpus.timer` and
`journalctl --user -u epistemic-radar-corpus.service`.

Exports are prepared in a temporary directory. If the export fails, the
publisher keeps the previously committed files. Earlier DA09 reports remain
readable at their pinned Git commits. Historical DA09 data remains in Git
history after the switch to `posts/`.

## Freshness

`posts/freshness.json` is a deterministic snapshot. Its digest is in
`posts/catalog.json`. The date is local to Los Angeles. Timestamps are Unix
seconds in UTC. The home page and the latest dated post answer different
questions. A new reply to an old post, a quoted ancestor or a repost with no
known repost time cannot advance the referenced author's dated-post clock.

```sh
python3 -m tools.freshness --online
python3 -m tools.freshness --date 2026-12-13 --account 37547071
```

Run from a clean, updated checkout. The default day is today, even when
the newest file is older. The optional online check reads the GitHub status
on the last commit that changed `posts/`. A missing receipt, unavailable API
or absent day is unknown. A remote check older than one hour and a homepage
older than six hours are flagged independently. These are reader warnings,
not retry deadlines. A quiet account's latest post may be old even with a
recent check. Historical ages are relative to the time the command runs.

For link queries, `tools.reply_chain` uses the same catalog
digests and reports the latest public clocks across dates for each known
author. A dated pin can advance the post clock without updating any head.
The archive day points to the containing file. An inline reply may have
been posted on another day. Chain completeness only covers explicit links.

Compact exports write `posts/lookup-00.tsv` through `posts/lookup-99.tsv`.
Use the last two digits of the post ID (zero-pad a single digit). Each row
maps the exact string ID to a Markdown file and one-based heading line,
relative to `posts/`. Check SHA-256 against `catalog.json` → `lookup` →
the two-digit suffix. Keep all reads on one commit as line numbers change.
The index includes inline context and undated reposts. Never count its rows
as new activity.

- `basis` identifies the rule used at export. `live_heads` counts windows
  with an in-day homepage. `postclose_heads` requires the attempt to start
  at or after that day's UTC end. Both require an HTTP 200 Fx page one with
  an explicit null request cursor. They can overlap. Never add the two counts.
- `expected` counts approved watch keys whose start date has arrived.
  `windows` counts matching registered windows. A shortfall is unknown scope.
  `verified_heads` uses the rule for the day. `complete_windows` additionally
  requires a verified post-close head and a complete producer window.
- `authors` uses numeric IDs already present as authors of public dated
  posts in this snapshot. Silent or unknown identities stay in the aggregate.
  A missing entry cannot establish that an account had no posts.
  `last_head` is the start time of the latest successful homepage attempt
  for that window. `qualifying_head` is null when no check meets the day's rule.
  Multiple bindings for one author share the latest successful timestamps.
  The author is complete only if every observed window is complete.
  `latest_post` is the latest dated post by this author in the exported day.
  A partial window with no posts is still partial.

The publisher confirms the remote ref before writing its local private
`publication.json` and a [GitHub commit status](https://docs.github.com/en/rest/commits/statuses)
named `radar/publication`. A changed timeline gets a new receipt. Unchanged runs
update the local record and refresh the public receipt at most once per
15 minutes on the same commit. No heartbeat commit is needed. The description
reports export completion, the last confirmed push of that revision (or
`unknown`), and the remote verification. A quiet run cannot invent a new push.
The publisher needs permission to write commit statuses. If that write fails,
the verified archive is retained and the next run retries the status.

When the archive falls behind, check `gh api user --jq .login` as the service
user and verify access to the expected repositories. The article job checks
both the public index and the private document store. Authentication failure
can prevent either job from starting a replay even while collection continues.
Restore the existing account, then let the timers run. Compare the private
receipt and `git ls-remote origin refs/heads/main` before claiming recovery.
Never reset the collector or its cursors to repair a publication failure.

## Reply and quote context

The compact publisher matches watched authors by approved, bound numeric ID
and start date, even before their own first successful page. A verified peer
page can supply a public reply. A repost of that reply keeps the original
author's date and the known reposter, with an unknown repost time. The body
has one location per ID, including shared ancestors. Only real page-one
evidence updates homepage coverage.

The compact publisher uses `--reply-store` in the private sibling directory
`~/.local/state/epistemic-radar/replies/`. Keep this directory with the
collector archive when backing it up. Keep it outside the Git checkout.
The resolver reads verified timeline pages, then the latest exact Fx status
observations via indexed, read-only SQLite queries. It checks every retained
digest, byte count, status ID and public author. A corrupt retained blob
stops publication. Each run allows 4,096 local lookups or 12 seconds of SQLite
lookup time, whichever comes first. Network waits have a separate budget. Misses become eligible again after six hours. Check
`references.json` for successful digest and size pairs, deferred lookups,
author conflicts, and the next allowed public request. A linked preview may
already have text while missing its own ancestors. Conversely, a public
status can name a parent before its body is available. If a later response
omits the relationship, the index retains the earlier blob reference by
digest. Each replay verifies and merges both observations into one post.
When SQLite reports contention the resolver yields for this run. Exhausting
the lookup budget alone still allows requests for already checked misses.

The production publisher enables `--fetch-context` within its existing lock.
Manual replay stays offline by default. The public resolver uses only numeric
linked IDs, sends no credentials and follows no redirects. It skips queued,
collecting, retrying and blocked producer jobs. The limit per run is six
single-status requests in a 32 second window, at least four seconds apart.
Retry-After, service cooldowns and individual backoff persist between runs.
No alternate endpoint is tried after refusal. Newly recovered public status
responses are kept under `ancestors/<sha256>` in the private reply store.
They can only be included along reachable edges, even for a watched author.
The resolver revisits a branch if a later quote supplies a missing node or
edge. It also checks local observations for posts that serve as both a root
and an ancestor. Empty watched replies and newly exposed missing parents
can use the remaining slots in the same batch. Every slot checks producer
ownership and cooldowns. Unfinished paths keep their IDs for future exports.
A due local lookup deferred by the time or count limit stays due. No public
request is made for that ID until the local check runs. Repeated public
responses with no body back off from six hours to seven days, with local
checks still eligible every six hours. Counter changes alone do not create
another retained snapshot. New text, media and linked context are compared
across the full embedded quote before reusing an observation.
No extra daemon runs, and the resolver never writes to the timeline database.

A top-level post with an identified X Article preview can also use these
lookups. The post, public author and article IDs must match. Retained article
bodies take precedence over a new request. A verified preview without a body
can use the shared preview slot and waits six hours after another preview.
Body recovery preserves the original post and never counts as page coverage.

The automatic publisher follows replies and quotes through 64 hops. A local
replay or reader defaults to 20 hops. Set `RADAR_CONTEXT_DEPTH` for the publisher or pass
`--context-depth` to replay. Values 0 through 64 are valid. Depth zero keeps
the roots and their links. The local reader uses `--depth` independently.

Explicitly recovered public Fx status responses go in `pins/<sha256>.json`
under this directory, with the digest computed over the exact response bytes.
Verify the requested ID and public author before placing the file atomically.
A new manual pin that contradicts an already verified speaker for that
same ID stops export. Resolve the conflict before admitting the pin.
A new automatic lookup conflicting with an existing pin is quarantined
without discarding a prior matching observation or recording a denial.
The exporter checks the digest, public flag, author scope and local date. Only
a watched author with a verified timeline identity can contribute a dated
row. An off-list status is only available along a linked edge. The disposable
replay checkpoint excludes these inputs. Changes to the approved actor set
or start dates invalidate that checkpoint. The original responses, cursors
and previous Git revisions remain intact.

Use the [conversation reader](reply-chain.md) to inspect a URL or archive day.
A missing ancestor or cycle returns 1. A voluntary depth cutoff alone returns
0 and marks the relevant edges. Invalid metadata or checksums return 2.
