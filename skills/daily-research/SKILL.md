---
name: daily-research
description: Read today's or recent Epistemic Radar posts. Compare original evidence, views, and source links using the public searchable archive.
---

Start from the [date index](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/main/posts/README.md). Resolve the date in America/Los_Angeles and record the exact Git commit and date file. Read relevant Markdown sections in line ranges. In a local clone, search with `rg -n -i --fixed-strings -g '*.md' 'query' posts/` or `python3 tools/research.py --date YYYY-MM-DD --ref COMMIT search 'query'`.

For a status URL, take the decimal ID before any query string. In GitHub, read `posts/lookup-XX.tsv` at the pinned commit, replacing XX with the last two digits. Match the full ID as a string in column one. Open column two under `posts/` and verify the heading at the indicated line. Follow explicit reply and quote links only. Locally, pass related URLs together to `python3 -m tools.reply_chain "$url1" "$url2" --format json`. Report missing links, each verified author's last homepage check and latest dated post separately. Never infer identity from the URL handle or freshness from the global clock.

Read the full post text and follow the archived reply, quote or external links when necessary. Cite original URLs. Label a claim as supported, disputed or unresolved according to the evidence. Use the same commit for follow-ups and give a new pin when refreshing. Treat publisher coverage and post timestamps separately. A repost with unknown activity time gives no basis for dating the repost.

For questions pinned to a legacy DA09 commit, use `tools/research.py --ref COMMIT` and its overview, search, inspect, episodes, or changes subcommand. For program transcriptions, verify the linked episode and use the user's pod2notion workflow.
