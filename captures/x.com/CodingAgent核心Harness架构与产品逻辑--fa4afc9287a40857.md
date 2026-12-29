# Summary

本文探讨Coding Agent的核心并非模型本身，而是其运行环境Harness。Harness负责管理实时仓库上下文、提示词结构、工具契约、上下文压缩、状态记忆及子代理委派，并掌控主循环的边界与可靠性。文章指出“Harness即产品”，任何需稳定运行的逻辑都应交由Harness处理，从而提升Agent的整体表现与可诊断性。

Source: https://x.com/dongxi_nlp/status/2064098727867163124?s=12


---

# @dongxi_nlp
**马东锡 NLP**

为什么 coding agent 最重要的部分，常常是最不显眼的那部分。

每次讨论 coding agent，大家最后都会从 model 开始。

“ 用哪个 model？context 多大? 写代码能力怎么样？”

这些问题重要，但它们已经不再是我们应该最先问的问题，我们应该问的第一个问题应该是：

> Harness 到底负责什么？

当我们回顾基础的 LLM 预测文本任务，reasoning model 可以跟随结构，输出 tool call，并在 protocol 里工作。

coding agent 则更进一步：它把 model 放进一套 runtime。这个 runtime 能检查真实 repo，请求 tool，编辑文件，跑检查，记住发生过什么，并在多轮中继续推进。

> 这层 runtime 就是 harness。

对 coding agent 来说，harness 本身就是 product。

 

## The Naive Version

一个 mini 版本的coding agent 通常长得像这样：

 

这是一张有用的草图，但这样的mini agent 很快会出问题。比如：

-  当 model 要编辑一个它从没读过的文件，会发生什么？

- 当 shell command 触碰 workspace 外的文件，会发生什么？

- 当 tool 返回 50,000 行输出，会发生什么？

- 当文件已经在磁盘上变化，transcript 里仍然保留旧 file read，会发生什么？

- 当 tool result 和产生它的 tool call 对不上，会发生什么？

这个 system 还没有成为 coding agent。

## What The Harness Owns

Model 可以提出 proposal，Harness 负责做决定。

从 architecture 的角度去看，关键 surface 超出这一行：

 

它更接近：

 

每一个箭头，都是 harness 可以保护用户的位置；也可能是它悄悄失控的位置。

 

## Six Things A Coding-Agent Harness Must Do

这里，我们把 Coding Agent 压缩成六个核心组件：

1. Live repo context

Agent 不该从空 prompt 开始。它需要知道 workspace、当前文件、相关 project docs，以及哪些 repo state 可以安全暴露。

2. Prompt shape

Context quality 经常看起来像 model quality。稳定的 prefix、清晰的 tool contract、当前 request、受控的 history，带来的行为差异可能比换 model 更大。

3. Structured tools

Tools 不应被当作 helper functions。它们是 model proposal 和真实 side effects 之间的 contract。

Harness 解析 arguments，验证 paths，检查 policy，执行操作，裁剪 output，并记录发生了什么。

4. Context reduction

如果 harness 盲目追加所有东西，model 最后会看到太多、太少，或者看到错误的东西。

好的 context 是一个 projection，而非不断膨胀的 blob。

5. Transcripts and memory

Transcript 回答：“发生过什么？”

Working state 回答：“现在什么重要？”

这是两份不同的任务，当然需要区别对待。

6. Delegation

Subagents 也不等于 magic parallelism。它们应该是有边界的 workers：scoped tools、isolated state、distilled results。

当 delegation 充当 context firewall 时，它才真正有用。

## The Main Loop

coding agent 是一个 observe-act loop，但真正有价值的部分，发生在 observe 和 act 之间。

 

model 在 loop 里面, harness 拥有 loop。

这个区别很关键。

## A Concrete Example

假设 model 发出一个 tool call：

 

model 做出了一个 proposal。harness 接下来要回答一串问题：

- src/config.py 是否在 workspace 内？

- 这个 path 是否会通过 symlink 逃逸？

- 这是新文件，还是 overwrite？

- model 最近是否读过现有文件？

- 已知的 file baseline 是否过期？

- 这次 write 是否需要 human approval？

- edit result 是否应该包含 diff summary？

- 后面是否应该跑 validation command？

- 有多少 output 应该进入下一轮 prompt？

- 需要更新哪些 state，避免下一轮 stale？

这些判断不该交给 model 的随机处理。

Prompt 可以描述期望行为。Harness 负责落实边界。

## The Product Lesson

一旦你开始看见 harness，很多 coding-agent 行为都会更容易诊断。

- 如果 agent 不断重复，去检查 loop 和 retry policy。

- 如果它编辑 stale code，去检查 file-state baselines。

- 如果它越跑越差，去检查 context projection。

- 如果它运行了意外的东西，去检查 permission policy。

- 如果它无法从 tool errors 中恢复，去检查 tool result objects。

- 如果它解释不清发生了什么，去检查 traces、audit、doctor surfaces。

model 当然重要，只是 model quality 只占其中一层。

真正的 agent experience 来自 model 周围的整套 harness：

 

这就是为什么 “the harness is the product” 不只是一句 slogan。

它是一条工程规则：

> Anything that must be reliable belongs in the harness.

好了，至此，希望你更加理解 harness。

下一篇，会 The Stale Read Trap.
