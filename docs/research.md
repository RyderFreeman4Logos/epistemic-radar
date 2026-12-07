# Research with the archive

Use the [daily-research skill](../skills/daily-research/SKILL.md) or start from
[`catalog.json`](../catalog.json) in the private GitHub connector. Pin the
commit, date, manifest ID and producer root hash at the start of a discussion.
Use the same commit for follow-ups. Git history retains earlier snapshots.

On the publisher host, run these commands from the Radar checkout.

```sh
python3 tools/research.py --date yesterday overview
python3 tools/research.py --date yesterday --limit 8 search 'topic' --text
python3 tools/research.py --date yesterday --ref "$PIN" --limit 8 --offset 8 search 'topic' --text
python3 tools/research.py --date yesterday --ref "$PIN" inspect "$ACTIVITY_ID"
python3 tools/research.py --date yesterday --ref "$PIN" inspect "$ACTIVITY_ID" --revision "$REVISION_ID"
python3 tools/research.py --date yesterday episodes
python3 tools/research.py --date yesterday changes --since "$PREVIOUS_PIN"
```

The reader uses the publisher checkout and accepts an alternative with
`--checkout`. Use `--sample --date 2026-12-06` with the source checkout
to read the separate live trial. Search uses metadata by default. Search with
`--text` and inspect with `--revision` also use the local DA09 producer and
confirm its hashes against the selected Git snapshot. An inspect result
contains its exact source reference, body length and next offset.
Select a context revision in the same way as the focal revision.

Program links carry their triggering activity and revision. Examine the
linked source for duration, creator, schedule and whether it is an entire
episode. The archive labels the link as unverified. To see what pod2notion
already has, use its known local episode key.

```sh
pod2notion status "$EPISODE_ID"
pod2notion render "$EPISODE_ID" --stdout
pod2notion ingest "$URL" --asr-preview --no-notion
```

Preview a new paid run only for a user-selected episode. After approval,
follow the [pod2notion workflow](https://github.com/RyderFreeman4Logos/pod2notion/blob/main/skills/transcript-translate/SKILL.md)
for transcription or publication. Add the exact artifact reference to the
discussion notes on request.

## Private continuity on the publisher host

The local notes file is `~/.local/state/epistemic-radar/research-notes.md`.
Read it before reusing earlier preferences. Keep user statements, hypotheses,
previous evidence and decisions in their own sections. Edit or delete the
relevant entry when the user asks. Review any retained copies when a deletion
is meant to apply to backups as well.

Copy the file with mode 0600 into the private `notes-backup` directory for a
recoverable checkpoint. To restore, review that copy and use
`install -m 0600 "$BACKUP" "$NOTES"`. These notes are outside the repository.
For another Agent environment, use its authorized memory or bring the
reviewed excerpt into the conversation.
