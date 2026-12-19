# Research with the archive

Start from the [date index](../posts/README.md) in the public GitHub
repository. Pin the commit, date, and file hash from [`posts/catalog.json`](../posts/catalog.json) at the start of the discussion.
Use the same commit for follow-ups and cite the post URLs. Resolve dates in
America/Los_Angeles. To search available text locally:

```sh
rg -n -i --fixed-strings -g '*.md' 'topic' posts/
python3 tools/research.py --date yesterday --limit 8 search 'topic'
python3 tools/research.py --date yesterday --ref "$PIN" --limit 8 --offset 8 timeline
python3 tools/research.py --date yesterday --ref "$PIN" inspect "$POST_ID"
python3 tools/research.py --date yesterday --ref "$PIN" episodes
```

Compare compact records with `git diff OLD_COMMIT NEW_COMMIT -- posts/DATE.md`.
For DA09 revision inspection and `changes`, pass the original `--ref`.
See [an example](first-production-reading.md) for an earlier pinned snapshot.
To read the trial on 2026-12-06, combine `--sample` with a commit that has the
trial files.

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
