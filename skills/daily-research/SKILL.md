---
name: daily-research
description: Read today's or recent Epistemic Radar posts. Compare original evidence, views, and source links using the private searchable archive.
---

Start from the [private date index](https://github.com/RyderFreeman4Logos/epistemic-radar/blob/main/posts/README.md). Resolve the date in America/Los_Angeles and record the exact Git commit and date file. Read relevant Markdown sections in line ranges. In a local clone, search with `rg -n -i --fixed-strings -g '*.md' 'query' posts/` or `python3 tools/research.py --date YYYY-MM-DD --ref COMMIT search 'query'`.

Read the full post text and follow the archived reply, quote or external links when necessary. Cite original URLs. Label a claim as supported, disputed or unresolved according to the evidence. Use the same commit for follow-ups and give a new pin when refreshing. Treat publisher coverage and post timestamps separately. A repost with unknown activity time gives no basis for dating the repost.

For questions pinned to a legacy DA09 commit, use `tools/research.py --ref COMMIT` and its overview, search, inspect, episodes, or changes subcommand. For program transcriptions, verify the linked episode and use the user's pod2notion workflow.
