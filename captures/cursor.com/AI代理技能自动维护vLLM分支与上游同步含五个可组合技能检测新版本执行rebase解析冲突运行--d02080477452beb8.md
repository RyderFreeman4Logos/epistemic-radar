# Summary

本文介绍了一套供AI编码代理使用的技能文件，用于自动维护vLLM分支与上游同步。包含五个可组合技能：检测上游新版本、执行rebase、解析冲突、运行测试直至通过。适用于任何长期维护的fork，核心思路是检测扰动、测量差距、迭代直至错误归零。

Source: https://cursor.com/docs/skills


---

AI agent skills for keeping a long-lived

[vLLM]fork in sync with upstream — automated rebase, conflict resolution, and test-driven verification.

Five composable skills that an AI coding agent reads and executes interactively to:

- detect when a new upstream vLLM release is available,
- rebase the fork's custom commits onto it,
- resolve conflicts using upstream diff context,
- and iterate on user-defined checks (tests, benchmarks, evals) until the fork is back to a healthy state.

For the design rationale and a worked case study (Cohere's transcription model on `v0.19.1`

), see [ docs/auto-fork-maintenance.md](/cohere-ai/vllm-skills/blob/main/docs/auto-fork-maintenance.md). To reproduce that example end-to-end, follow

[.](/cohere-ai/vllm-skills/blob/main/docs/reproduce-cohere-transcribe-v0.19.1.md)

`docs/reproduce-cohere-transcribe-v0.19.1.md`

Each skill is a `SKILL.md`

markdown file with YAML frontmatter (`name`

, `description`

), following the [Agent Skills](https://cursor.com/docs/skills) format used by [Cursor](https://cursor.com/docs/skills). The skills only assume access to a shell, the file system, and `git`

, so they should also work with other coding agents that can read and execute the same Markdown-based instructions.

The `rules/skill-edit-checklist.mdc`

file is a [Cursor Rule](https://cursor.com/docs/rules) and is optional.

| Skill | Role in the loop | What it does |
|---|---|---|
`install-vllm` |

`uv`

virtualenv, installs vLLM in editable mode with the correct precompiled CUDA wheel`local-test-runner`

`.buildkite/test_areas/*.yaml`

, manages Hugging Face tokens, captures logs`detect-upstream-base`

`git merge-base`

+ `git describe`

`rebase-assistant`

`auto-rebase`

`gh`

, invokes `detect-upstream-base`

and `rebase-assistant`

end-to-endSee [ skills/README.md](/cohere-ai/vllm-skills/blob/main/skills/README.md) for the dependency graph, shared notation (

`v1`

/`v2`

/`b1`

/`b2`

), and the change-impact table contributors should follow when editing skills.In an agent session inside your vLLM fork checkout:

```
/auto-rebase sync the current branch with the latest upstream release and
make sure tests/entrypoints/openai/correctness/test_transcription_api_correctness.py passes
```


The agent will:

- detect the current upstream base tag (
`v1`

) and the latest release (`v2`

), - confirm with you before rebasing,
- verify the checks pass on the pre-rebase branch as a baseline,
- rebase the custom commits onto
`v2`

and resolve conflicts, - iterate (fix, re-run checks, repeat) until everything passes,
- summarize what changed and offer to push.

Each skill checks its own prereqs at runtime, but at a minimum you'll need:

| Tool | Used by | Install |
|---|---|---|
`uv` |
`install-vllm` |
`curl -LsSf https://astral.sh/uv/install.sh | sh` |
`gh` (authenticated) |
`auto-rebase` |
`gh auth login` |
| Hugging Face token | `local-test-runner` (for tests that pull weights) |
`hf auth login` |
`upstream` git remote |
`detect-upstream-base` , `rebase-assistant` |
`git remote add upstream git@github.com:vllm-project/vllm.git` |

The skills are vLLM-specific, but the underlying pattern — *detect the disturbance, measure the gap, iterate until error → 0* — generalizes to any long-lived fork with a measurable definition of "working" (a test, a benchmark, an eval). The same loop has been applied to other long-lived forks at Cohere, including a Hugging Face transformers fork. For the full framing, see [ docs/auto-fork-maintenance.md](/cohere-ai/vllm-skills/blob/main/docs/auto-fork-maintenance.md).

Apache 2.0 — see [ LICENSE](/cohere-ai/vllm-skills/blob/main/LICENSE).