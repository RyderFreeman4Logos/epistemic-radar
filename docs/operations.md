# Operations

The canonical writer is the existing `telegram-archive-bot.service` user unit.
Its SQLite database and CAS move and restore together. The Radar publisher reads scoped window status and the daily manifest IDs in
one read-only SQLite transaction. It uses the installed bot's `reader-export`
command to verify and publish archive evidence. It writes to a separate private Git checkout.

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
failures in the November 27–December 6 Los Angeles range after the collector
exhausts its own retry budget. Each run can requeue up to eight windows from
the approved watch list through the collector's `daily-retry` command. The
collector retains the cursor, attempts, and pages and remains the only
process that fetches timelines.

The initial delay ranges from 30 minutes for transient transport and server
errors to six hours for timeline availability errors. The delay grows with
retries up to 24 hours. A later provider `Retry-After` or native due time takes
precedence. Eligible failures can be retried in later runs without a fixed
round limit. Access denials and unresolved coverage evidence remain visible
as gaps. A recovery hold pauses queueing.

Check the schedule with
`systemctl --user status epistemic-radar-backfill-retry.timer` and read the
latest queue counts with
`journalctl --user -u epistemic-radar-backfill-retry.service`.

## GitHub updates

Radar caps each DA09 read at 200 million bytes. When the producer uses its
default reader limit, Radar sets that cap in a private temporary copy of the
configuration for the export command. An explicit producer limit still applies.

`tools/publish-corpus.sh` checks that the destination is private and uses a
separate checkout in `~/.local/state/epistemic-radar/publish`. It reads the
selected watch keys from the mode-0600 file
`~/.config/telegram-archive-bot/radar-watch-keys.txt`. Review changes to that
file before broadening remote scope. A live systemd publisher can be checked
with `systemctl --user status epistemic-radar-corpus.timer` and
`journalctl --user -u epistemic-radar-corpus.service`.

The producer's F16 semantic projector emits all eligible archive events for
its bound database, including data outside this archive's scope. Radar uses
only DA09 closures for the approved window and writes outside `archive-v1/`.
See [F16 projection](https://github.com/RyderFreeman4Logos/telegram-archive-bot/blob/main/docs/git-projection.md)
and [DA09 handoffs](https://github.com/RyderFreeman4Logos/telegram-archive-bot/blob/main/docs/reader-handoffs.md).
Report failed exports as gaps and keep the last readable head where possible.

Catalogs record the installed executable's version, SHA-256 and last catalog
change. A no-change run leaves the Git catalog intact. The recovery audit tied
binary SHA-256
`013ed04c3022c61ac65358209a5988c2e4d4585ce9971c254624cec49b524119`
to producer source commit `a171678088ebc3a46bb1e0d08a35bef854167f28`.
Its DA09 publication key, record ID and portable root-body SHA-256
are distinct fields. Keep all three when citing one snapshot.
Production manifests also record the SHA-256 of the original portable export
bytes. This records the local input without retaining a second copy of it.
