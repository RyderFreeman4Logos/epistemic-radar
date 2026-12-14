# Operations

The canonical writer is the existing `telegram-archive-bot.service` user unit.
Its SQLite database and CAS move and restore together. The publisher reads
successful timeline pages in a read-only SQLite transaction, verifies the
retained responses, and writes searchable post records to a private Git checkout.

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

## Backfill retries

`epistemic-radar-backfill-retry.timer` checks every 15 minutes for recoverable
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

For earlier dates, the timer checks for a verified post-close Fx first page
followed by three consecutive post-close HTTP 200 cursor cycles with zero
new pages on the last three attempts. It reserves one slot for the oldest
eligible window in this group. Other historical retries get the remaining
history slots. When more than four current-day retries are due, the timer
lends unused slots to today. Otherwise it can fill them with further
cycle retries. Each optional ranking query has a one-second lock wait and a
two-second SQLite progress deadline. On contention or interruption the timer
discards partial rankings for that queue and uses its normal retry order.
Eligibility and cooldown checks are always required.

The initial delay ranges from 30 minutes for transient transport and server
errors to six hours for timeline availability errors. The delay grows with
retries up to 24 hours. A later provider `Retry-After` or native due time takes
precedence. Eligible failures can be retried in later runs without a fixed
round limit. Access denials and unresolved coverage evidence remain visible
as gaps. A recovery hold pauses queueing.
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

`tools/publish-corpus.sh` verifies that the destination is private and publishes
one Markdown file per date under `posts/`, plus a date index, a small JSON catalog, and undated reposts.
The publisher checkout is `~/.local/state/epistemic-radar/publish`. Raw responses,
retry state and DA09 working snapshots stay with the producer.

Install `systemd/epistemic-radar-corpus.timer` in the user systemd directory.
It waits two minutes after each publish run finishes before starting the next
one. Each run commits changed archive files and pushes unpublished commits.
A cold replay has a 15-minute limit within the 20-minute systemd start timeout.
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
optional and limited to 128 MiB of uncompressed JSON. If a date drops out of
the current catalog, the publisher removes the corresponding tracked date
file from the new revision. Earlier versions remain available in Git.

The publish scope combines `radar-watch-keys.txt` with the optional
`radar-extra-watch-keys.txt` under `~/.config/telegram-archive-bot/`. A line
in the supplemental list can add an ISO start date after its watch key, such
as `x-example 2026-09-11`. Both publication and backfill retries honor that
account's explicit start date. A supplemental key without a date keeps the
usual November 27 publication and December 7 retry defaults.
Both files use mode 0600. Check the current unit with
`systemctl --user status epistemic-radar-corpus.timer` and
`journalctl --user -u epistemic-radar-corpus.service`.

Exports are prepared in a temporary directory. If the export fails, the
publisher keeps the previously committed files. Earlier DA09 reports remain
readable at their pinned Git commits. Historical DA09 data remains in Git
history after the switch to `posts/`.

## Offline reply context

The compact publisher uses `--reply-store` in the private sibling directory
`~/.local/state/epistemic-radar/replies/`. Keep this directory with the
collector archive when backing it up. Keep it outside the Git checkout.
The read-only resolver follows known parent edges, checks local Fx observation
IDs against the requested status and verifies the bytes against their CAS
digests. New lookups are bounded to 96 IDs or five seconds per run. Misses
are eligible again after six hours. The small `references.json` index retains
successful digest/size pairs across exports. A damaged referenced blob fails
the export before publication. No additional network poller is needed.

Explicitly recovered public Fx status responses go in `pins/<sha256>.json`
under this directory, with the digest computed over the exact response bytes.
Verify the requested ID and public author before placing the file atomically.
The exporter checks the digest, public flag, author scope and local date. Only
a watched author with a verified timeline identity can contribute a dated
row. An off-list status is only available along a linked edge. The disposable
replay checkpoint excludes these inputs. Changes to the approved actor set
or start dates invalidate that checkpoint. The original responses, cursors
and previous Git revisions remain intact.

Read a chain locally with `python3 -m tools.reply_chain URL --posts posts`.
A missing ancestor returns 1. Cycles, repeated bodies with the same ID,
invalid metadata and checksum failures are errors. Follow links beyond the
32-level Markdown embedding limit when another dated or quoted copy exists.
