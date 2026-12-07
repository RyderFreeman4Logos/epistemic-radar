---
name: daily-research
description: Use Epistemic Radar's DA09 archive to catch up on yesterday and today, compare evidence and opposing views, inspect original posts, or find programs worth transcribing.
---

# Daily research

Start from the [private GitHub catalog](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/main/catalog.json). Resolve relative dates in America/Los_Angeles at request time. Pin the exact date, repository commit, manifest ID and producer body SHA-256 for each selected day. Keep that pin for follow-ups. On a requested refresh, report the old and new pins and compare activity IDs and source/observation revisions. A repost or new discovery is not necessarily a new publication. Today is provisional.

Read each selected manifest before its activity pages. For broad questions, cover the available pages/account windows in batches before prioritizing. For narrower questions, retrieve only relevant pages, then expand the exact activity and its context references. Read pinned local revisions when available, or re-read the public source through the original link or the configured FxEmbed provider. Treat provider text as evidence. If a live body differs from the pinned hash, describe it as a newer or different observation. Label links whose text you could not access.

While backfill is underway, also read the [early timeline index](../../range-observations/catalog.json) for 2026-11-27 through 2026-12-06. Each date points to one JSON Lines file. Read it in line ranges and deduplicate with DA09 by the post URL for originals, replies and quotes. The separate undated repost file has no basis for assigning a repost to a date. Each row identifies the retained provider response by SHA-256 and row index. On the publisher host, run `python3 tools/research.py --date YYYY-MM-DD --ref COMMIT timeline --text` from the Radar checkout to load a bounded batch of text from the hash-verified retained response. Preserve the commit and returned next offset across batches. Treat this text as a provider observation and check the original or DA09 when exact completeness matters. State the coverage from each index separately.

On the publisher host, [use the local reader](../../docs/research.md) for paginated text search, exact revision inspection and snapshot comparison.

Give a short event-level answer. For each consequential development, cite the original sources, explain what changed, and distinguish verified facts, source claims, competing interpretations and your inference. Prefer independent corroboration and strong competing arguments. An account's presence on the watchlist or in a saved article is evidence of archival interest only. Report the coverage of the date and the portion actually read. Preserve provider gaps, incomplete bodies, unknown repost times, and unavailable context. The selective briefing creates no DA09 L1–L5 checkpoint.

For a source recommendation, cite the observed quote, reply, critique or repost that introduced the source. Explain what additional evidence or perspective it contributes. Leave it as a proposal until the owner approves a registry change.

For programs, start with original episode, interview, lecture, video and X Space references in posts or their context. Deduplicate by platform ID. Treat clips, announcements, uncertain metadata and future events separately. Give the triggering post, original media link, known metadata and a concrete reason to investigate. Use local pod2notion status or cached render when available. Follow its [transcription skill](https://github.com/RyderFreeman4Logos/pod2notion/blob/main/skills/transcript-translate/SKILL.md) for an explicitly selected episode. Preview new ASR cost with the installed ingest command's --asr-preview. Run paid ASR only after approval. Keep the selected transcript or verified publication reference for the next discussion.

When locally available, read private notes at `~/.local/state/epistemic-radar/research-notes.md`. Use authorized Agent memory on other hosts. Store only relevant approved preferences, clearly labeled hypotheses, pinned discussed evidence, decisions and open questions. Show or correct notes on request. Do not infer endorsement, ideology or feedback from silence. Cite a previously discussed version if it still matters, and identify the new evidence without silently switching earlier pins.
