# Summary

本文探讨 Coding Agent 中的 Stale Read Trap：模型仅凭对话记录中的旧文件内容进行编辑，而磁盘文件已被外部修改，导致基于过期证据操作。文章指出，Harness 必须独立追踪文件真实状态（路径、行数、修改时间、SHA-256 指纹等），将 read_file 视为安全契约。对于部分读取，需强制要求完整文件基线才能授权高风险编辑。通过记录文件状态并在下一轮提示中刷新或警告，可


---

# @dongxi_nlp
**马东锡 NLP**

Harness 系列文章之二，The Stale Read Trap

模型记住的是 transcript，但 Harness 必须要记住 truth。

> 什么是 Stale Read Trap？

Coding Agent 最危险的 bug，常常看起来很普通。

Agent 读了一个文件。用户改了这个文件。

Model 记得 transcript 里的文件内容，但磁盘上的文件已经变了。

Agent 继续编辑旧版本。

没有夸张的报错，没有明显的 hallucination，只是 model 很自信地基于过期证据工作，落入了 “旧读陷阱” （我造的词 ：））。

这就是 stale read trap。

请记住：

> Transcript text 不等于 file truth。

如果一个 coding agent 分不清 model 记住的文件内容是否还匹配磁盘，它迟早会 patch 昨天的代码。

 

## The Failure

想象这个 sequence：

 

Model 在用心做事，从它的视角看，文件内容就在 conversation 里。

问题在于，conversation 只是历史。workspace 才是当前事实。

## The Naive Design

一个小型 agent 往往把 tool output 当成普通 transcript text：

 

只要 transcript 外没有变化，这样能跑。但 transcript 和 磁盘并非同一状态。

 

如果 harness 只会追加文本，model 就可能在一个已经消失的世界里行动。

## What The Harness Needs To Know

harness 需要单独记录 file truth，不能只记录 “model 读过东西”。

它需要知道 File State Records，简而言之，时刻记录 file state：

 

> Transcript is chronological,  File content is stateful

 

transcript 回答：conversation 里发生过什么？

file state 回答：model 现在可以相信哪些文件内容？

## The Harness Contract

成熟的 harness 会把 read_file 看成一份 contract。

 

这样，file read 从一个方便的工具，变成了 safety mechanism。

Model 依然可以提出 edit proposal。Harness 负责判断这个 proposal 是否基于最新的 file truth。

 

## Partial Reads Are Partial

Stale read trap 里面还要注意一点， 即 partial reads。

Model 只读了 lines 100-140，然后尝试重写整个文件。Harness 应该立刻格外关注这样的 partial reads。Range read 可以帮助回答问题，但它不应自动授权高风险 edit。

 

一个简单规则很有用：

> Existing-file edits should require a fresh full-file baseline, unless the edit tool has a stricter exact-context contract.

这样可以避免 model 只理解局部片段，却要猜完整个文件。

## What should Harness track

当 read_file 运行时，要记录：

- workspace-relative path

- line range 和 total line count

- 这次 read 是否覆盖完整文件

- modification time、file size、SHA-256 fingerprint

- bounded baseline text

- state 的来源

当 write_file 或 patch_file 成功后，要把 post-edit content 记录成新的 known baseline。当下一轮 prompt 构建时，让 Agent 去 lazy refresh tracked files：

- unchanged content 保持 fresh

- timestamp-only change 且内容相同，安静刷新

- external disk edit 会产生当前 changed-line snippet

- deleted 或 oversized changed file 会变成 stale warning

- fresh read_file 会清除 stale 或 external-change state

## Why This Changes Agent Behavior

一旦有 file state，agent 的行为会明显不同。

文件没变时，重复 read 可以被压缩成 summary，避免 context flooding。

文件在 agent 外部变化时，下一轮 prompt 可以显示当前 changed lines，而非旧 transcript content。

文件只被部分读取时，edit 可以在造成破坏前被拒绝。

agent 自己写入文件后，post-edit content 可以成为 fresh baseline。

session resume 之后，harness 可以恢复的不只是文本，还包括 agent 可以信任什么。

这会改变真实产品体验。

用这句话，结束这篇：

> The model can remember text. The harness must remember truth.
