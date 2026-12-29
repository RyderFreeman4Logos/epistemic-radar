# Summary

本文介绍专为Claude Code/Codex设计的threads skill，解决多AI子代理协作时的文件冲突、状态过时及PR队列失控问题。该技能通过严格网关规范子代理生成，明确划分规划、执行与审查角色，并设置严苛合并校验。作者已将其开源至Spellbook仓库，助力开发者在真实代码库中构建稳定可审计的多代理工作流。

Source: https://x.com/mylifcc/status/2067160692881604907?s=12


---

# @mylifcc
**lifcc**

大家用 Claude Code / Codex 做复杂任务时，有没有遇到过这些情况：

让 AI “开几个子 agent 一起干”，结果文件打架、重复劳动
review 自己审自己，merge 的时候远程状态已经 stale 了
issue/PR 队列一多就失控，vague output 满天飞

我最近把 threads skill 又打磨了一版，专门解决这个问题。

![image](https://pbs.twimg.com/media/HLAHLp7bUAAN3kE.jpg?name=orig)

---

threads skill 的核心思路是： 把“开子 agent”这件事本身工程化。
它强制要求在真正 spawn native subagent 之前，先过几道 gate：
Capability Gate（确认真的有 native subagent 工具）

Thread Dispatch Gate（显式记录 spawn 证据）
Queue Gate + 远程 truth 分级（A/B/C/D）
Lane Map（dependency graph + disjoint writable files）
不满足条件就必须降级到 single_agent 或只输出 prompt pack，绝不假装在用 threads。

---

处理 GitHub issue/PR 队列时，它要求你必须：

用 GraphQL 真实拉 reviewThreads 状态（不是只看 comment）
给每个 PR 精确分类（merge_ready / review_thread_blocked / ci_failed 等）
维护 queue_ledger，记录 owner_lane、dependencies、acceptance_evidence
按 bounded tranche 执行，而不是一股脑全上

远程状态变了会明确标记 stale_base，不会偷偷在旧 base 上继续干活。

---

每个子threads的角色分得非常清楚：

Planner（只读，输出依赖图和风险）
Worker（最小可合并 slice，disjoint 文件）
Reviewer（独立 review lane，必须是 native thread）
Merge Reviewer（merge 前最后把关）
Closure Auditor（merge/close 后远程状态校验）

WIP 限制也很现实：默认最多 2 个并发 writable worker + 2 个 reviewer。

---

最严格的是 Merge Gate：

必须 truth_level = A
必须有独立的 reviewer native thread（自审不算）
review thread 必须真正 resolved
当前 head SHA + check rollup 必须新鲜

只靠 “MERGEABLE” 或绿勾是绝对不让 merge 的。

---

实际用法示例（直接对 Codex/Claude Code 说）：
“用 threads skill 处理这个 repo 里 open 的 issue 和 PR，先 plan 再执行，review 完再考虑 merge。”
它会自动走完整流程：Capability Gate → Queue Gate → Lane Map → 按依赖 dispatch → 最终给 compact 的 remote_closure 报告。

---

这个 skill 是 Spellbook 的一部分（83 skills 里比较硬核的 agent orchestration 类）。
Repo 地址：https://github.com/majiayu000/spellbook/tree/main/skills/threads

---

我做这个 skill 的初衷其实很简单： 想让 agentic coding 在真实代码库里跑得更稳、更可审计，而不是只在 demo 里好看。
如果你也在用 Claude Code / Codex 处理复杂仓库、维护 issue/PR 队列，或者想把多 agent 工作流做扎实，强烈建议装一下试试。
