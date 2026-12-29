# Claude Code 源码泄露：伪造工具、挫折检测正则、隐身模式等深度解析 | Alex Kim 的博客

Anthropic 意外在其 npm 包中附带了 source map，暴露了 Claude Code 的完整源码。以下是我在其中的发现。

2026年3月31日 · 阅读时间 8 分钟 · Alex Kim

---

**更新：** 查看关于此帖子的 HN 讨论：[https://news.ycombinator.com/item?id=47586778](https://news.ycombinator.com/item?id=47586778)

---

我每天都使用 Claude Code，所以当 [Chaofan Shou](https://x.com/Fried_rice/status/2038894956459290963) 在今天早些时候注意到 Anthropic 在其 Claude Code npm 包中附带了一个 `.map` 文件（其中包含该 CLI 工具完整、可读的源代码）时，我立即想一探究竟。虽然该包随后已被撤回，但代码已被广泛镜像（[包括我自己的仓库](https://github.com/alex000kim/claude-code)），并在 [Hacker News](https://news.ycombinator.com/item?id=47584540) 上被深度剖析。

这是 Anthropic 在一周内的第二次意外泄露（几天前刚发生了模型规范泄露），Twitter 上有些人甚至开始怀疑公司内部是否有人故意为之。虽然可能并非如此，但无论如何这都很尴尬。时机也耐人寻味：就在十天前，Anthropic 向 [OpenCode 发送了法律威胁](https://github.com/anomalyco/opencode/pull/18186)，强迫其移除内置的 Claude 身份验证，因为第三方工具正利用 Claude Code 的内部 API 以订阅价而非按 Token 计费的价格访问 Opus。这一系列[事件](https://news.ycombinator.com/item?id=47444748)使得下文的一些发现更具针对性。

我花了整个上午阅读 HN 的评论和泄露的源码。以下是我的发现，大致按我觉得“有料”的程度排序。

## 反蒸馏：注入伪造工具以毒害抄袭者

在 [`claude.ts`（第301-313行）](https://github.com/alex000kim/claude-code/blob/main/src/services/api/claude.ts#L301-L313) 中，有一个名为 `ANTI_DISTILLATION_CC` 的标记。启用后，Claude Code 会在 API 请求中发送 `anti_distillation: ['fake_tools']`。这会告知服务器在系统提示词中静默注入诱饵工具定义。

其核心思路是：如果有人记录 Claude Code 的 API 流量来训练竞争模型，这些伪造工具就会污染训练数据。该功能受 GrowthBook 特性标记（`tengu_anti_distill_fake_tool_injection`）控制，且仅对第一方 CLI 会话生效。

这是 HN 上人们最早注意到的事情之一。

在 [`betas.ts`（第279-298行）](https://github.com/alex000kim/claude-code/blob/main/src/utils/betas.ts#L279-L298) 中还有第二种反蒸馏机制：服务器端连接文本摘要。启用后，API 会缓冲工具调用之间的助手文本，对其进行摘要处理，并返回带有加密签名的摘要。在随后的回合中，可以根据签名还原原始文本。如果你记录 API 流量，你只能得到摘要，而不是完整的推理链。

绕过这些机制有多难？并不难。查看 [`claude.ts`](https://github.com/alex000kim/claude-code/blob/main/src/services/api/claude.ts#L301-L313) 中的激活逻辑，伪造工具注入需要同时满足四个条件：`ANTI_DISTILLATION_CC` 编译时标记、`cli` 入口点、第一方 API 提供商，以及 GrowthBook 标记返回 true。通过 MITM 代理在请求到达 API 前剥离 `anti_distillation` 字段即可完全绕过，因为注入是服务器端且可选的。[`shouldIncludeFirstPartyOnlyBetas()`](https://github.com/alex000kim/claude-code/blob/main/src/utils/betas.ts#L215-L220) 函数还会检查 `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` 环境变量，设置它也能禁用整个机制。如果你使用的是第三方 API 提供商或 SDK 入口点而非 CLI，则根本不会触发检查。连接文本摘要的范围甚至更窄，仅限 Anthropic 内部（`USER_TYPE === 'ant'`），因此外部用户无论如何都不会遇到。

任何认真想要从 Claude Code 流量中进行模型蒸馏的人，在阅读源码一小时内就能找到绕过方法。真正的保护力可能在于法律，而非技术。

## 隐身模式：隐藏 AI 痕迹的 AI

文件 [`undercover.ts`](https://github.com/alex000kim/claude-code/blob/main/src/utils/undercover.ts)（约 90 行）实现了一种模式，当 Claude Code 在非内部仓库中使用时，会剥离所有 Anthropic 内部痕迹。它指示模型永远不要提及“Capybara”或“Tengu”等内部代号、内部 Slack 频道、仓库名称，甚至不要提及“Claude Code”这个短语本身。

查看[第 15 行](https://github.com/alex000kim/claude-code/blob/main/src/utils/undercover.ts#L15)：

> “没有强制关闭（force-OFF）选项。这旨在防止模型代号泄露。”

你可以通过 `CLAUDE_CODE_UNDERCOVER=1` 强制开启，但无法强制关闭。在外部构建版本中，整个函数会被死代码消除（dead-code-eliminated）为琐碎的返回。这是一个单向门。

这意味着 Anthropic 员工在开源项目中的 AI 生成的提交和 PR 将完全看不出 AI 的痕迹。隐藏内部代号是合理的，但让 AI 主动伪装成人类则是另一回事。

## 通过正则表达式检测挫折感（没错，就是正则）

[`userPromptKeywords.ts`](https://github.com/alex000kim/claude-code/blob/main/src/utils/userPromptKeywords.ts#L7-L8) 包含一个用于检测用户挫折感的正则表达式模式：

```
/\b(wtf|wth|ffs|omfg|shit(ty|tiest)?|dumbass|horrible|awful|
piss(ed|ing)? off|piece of (shit|crap|junk)|what the (fuck|hell)|
fucking? (broken|useless|terrible|awful|horrible)|fuck you|
screw (this|you)|so frustrating|this sucks|damn it)\b/
```

一家 LLM 公司使用正则表达式进行情感分析颇具讽刺意味，但也合乎逻辑：仅仅为了检查是否有人在骂你的工具，正则比 LLM 推理调用更快、更便宜。

## JS 运行时之下的原生客户端鉴权

在 [`system.ts`（第59-95行）](https://github.com/alex000kim/claude-code/blob/main/src/constants/system.ts#L59-L95) 中，API 请求包含一个 `cch=00000` 占位符。在请求离开进程之前，Bun 的原生 HTTP 栈（由 Zig 编写）会用计算出的哈希值覆盖这五个零。然后服务器验证该哈希，以确认请求来自真实的 Claude Code 二进制文件，而非伪造。

他们使用相同长度的占位符，这样替换就不会改变 `Content-Length` 请求头，也不需要重新分配缓冲区。计算发生在 JavaScript 运行时之下，因此对 JS 层运行的任何内容都是不可见的。这基本上是 API 调用的数字版权管理（DRM），在 HTTP 传输层实现。

这就是 OpenCode 法律纠纷背后的技术执行手段。Anthropic 不仅仅是要求第三方工具不要使用他们的 API，二进制文件本身还通过密码学证明了它是真实的 Claude Code 客户端。如果你想知道为什么 OpenCode 社区在收到 Anthropic 的法律通知后不得不求助于[会话缝合黑客手段](https://github.com/anomalyco/opencode/pull/18186)和身份验证插件，这就是原因。

不过，这种鉴权并不是密不透风的。整个机制受编译时特性标记（`NATIVE_CLIENT_ATTESTATION`）控制，且 `cch=00000` 占位符仅在该标记开启时注入到 `x-anthropic-billing-header` 中。该请求头可以通过将 `CLAUDE_CODE_ATTRIBUTION_HEADER` 设置为 false 值或通过 GrowthBook 远程开关（`tengu_attribution_header`）来完全禁用。Zig 层的哈希替换也仅在官方 Bun 二进制文件中有效。如果你重新构建 JS 包并在标准的 Bun（或 Node）上运行，占位符将保持原样：五个零字面上直接发送到服务器。服务器是直接拒绝还是仅仅记录日志尚无定论，但代码注释引用了一个服务器端的 `_parse_cc_header` 函数，该函数“容忍未知的额外字段”，这表明验证可能比你预期的 DRM 式系统更宽容。这虽然不是一键绕过，但也不足以长时间阻挡坚决的第三方客户端。

## 每天浪费 250,000 次 API 调用

[`autoCompact.ts`（第68-70行）](https://github.com/alex000kim/claude-code/blob/main/src/services/compact/autoCompact.ts#L68-L70) 中的一段注释提到：

> “BQ 2026-03-10: 1,279 个会话出现了 50 次以上的连续失败（最高达 3,272 次），全球每天浪费约 25 万次 API 调用。”

修复方法？`MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES = 3`。连续失败 3 次后，该会话剩余部分的压缩功能将被禁用。三行代码就阻止了每天浪费 25 万次 API 调用。

## KAIROS：未发布的自主代理模式

在整个代码库中，多次引用了一个受特性控制的模式，名为 `KAIROS`。根据 [`main.tsx`](https://github.com/alex000kim/claude-code/blob/main/src/main.tsx) 中的代码路径，它看起来像是一个尚未发布的自主代理模式，包括：

*   用于“夜间记忆蒸馏”的 `/dream` 技能
*   每日增量日志
*   GitHub webhook 订阅
*   后台守护进程
*   每 5 分钟一次的 cron 定时刷新

这可能是本次泄露中最大的产品路线图揭示。

该实现受到严格控制，所以没人知道它已经进展到什么程度，但支持全天候后台运行代理的框架已经搭建好了。

## 其他琐事

明天就是 4 月 1 日，源码中包含几乎可以确定是今年愚人节玩笑的内容：[`buddy/companion.ts`](https://github.com/alex000kim/claude-code/blob/main/src/buddy/companion.ts) 实现了一个电子宠物（Tamagotchi）风格的伙伴系统。每个用户都会获得一个根据用户 ID 通过 Mulberry32 伪随机数生成器生成的确定性生物（18 个物种，从普通到传奇的稀有度，1% 的闪光率，以及 DEBUGGING 和 SNARK 等 RPG 属性）。物种名称使用 `String.fromCharCode()` 编码，以规避构建系统的 grep 检查。

[`ink/screen.ts`](https://github.com/alex000kim/claude-code/blob/main/src/ink/screen.ts) 和 [`ink/optimizer.ts`](https://github.com/alex000kim/claude-code/blob/main/src/ink/optimizer.ts) 中的终端渲染借鉴了游戏引擎技术：基于 `Int32Array` 的 ASCII 字符池、位掩码编码的样式元数据、合并光标移动并取消隐藏/显示对的补丁优化器，以及自驱逐的行宽缓存（源码声称“在 Token 流式传输期间，`stringWidth` 调用减少了约 50 倍”）。考虑到这些工具逐个 Token 流式输出，这听起来可能有些过度设计，但实则必要。

在 [`bashSecurity.ts`](https://github.com/alex000kim/claude-code/blob/main/src/tools/BashTool/bashSecurity.ts) 中，每个 bash 命令都要经过 23 项编号的安全检查：18 个禁用的 Zsh 内置命令、针对 Zsh 等号扩展（`=curl` 绕过 `curl` 的权限检查）的防御、Unicode 零宽空格注入、IFS 空字节注入，以及在 HackerOne 审查期间发现的畸形 Token 绕过。我还没见过其他工具拥有如此针对 Zsh 的威胁模型。

Prompt 缓存经济学显然驱动了许多架构设计。[`promptCacheBreakDetection.ts`](https://github.com/alex000kim/claude-code/blob/main/src/services/api/promptCacheBreakDetection.ts) 追踪 14 种缓存中断向量，并且有“粘性锁存器（sticky latches）”来防止模式切换破坏缓存。一个函数被标记为 `DANGEROUS_uncachedSystemPromptSection()`。当你按 Token 付费时，缓存失效就不再只是一个计算机科学笑话，而变成了一个会计问题。

[`coordinatorMode.ts`](https://github.com/alex000kim/claude-code/blob/main/src/coordinator/coordinatorMode.ts) 中的多代理协调器非常有趣，因为其编排算法是提示词（Prompt）而非代码。它通过系统提示词指令管理工作代理，例如“不要橡皮图章（敷衍了事）式通过弱项工作”和“在指示后续工作之前，你必须理解发现的结果。严禁将理解工作甩给另一个工作代理。”

代码库中也有一些粗糙的地方。`print.ts` 长达 5,594 行，其中一个函数跨越 3,167 行，嵌套层级多达 12 层。他们使用 Axios 进行 HTTP 请求，这很讽刺，因为 [Axios 刚在 npm 上被攻破](https://news.ycombinator.com/item?id=47582220)，恶意版本会植入远程访问木马。

## 那又怎样？

有些人对此不以为然，因为 Google 的 Gemini CLI 和 OpenAI 的 Codex 已经是开源的了。但那些公司开源的是代理 SDK（工具包），而不是其旗舰产品的完整内部机制。

真正的损害不在于代码，而在于特性标记。KAIROS、反蒸馏机制：这些是竞争对手现在可以预见并做出反应的产品路线图细节。代码可以重构，但战略上的出奇制胜无法从泄露中挽回。

最绝妙的是：Anthropic 在去年年底[收购了 Bun](https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone)，而 Claude Code 正是构建在其之上的。3 月 11 日提交的一个 Bun Bug（[oven-sh/bun#28001](https://github.com/oven-sh/bun/issues/28001)）报告称，尽管 Bun 的文档说明在生产模式下应禁用 source map，但它们仍会被提供。该问题目前仍处于开启状态。如果这就是导致泄露的原因，那么 Anthropic 自己的工具链发布了一个已知 Bug，从而暴露了他们自己产品的源码。

正如一位 Twitter 用户回复的那样：“意外将 source map 发布到 npm 听起来像是那种不可能发生的错误，直到你意识到代码库中有很大一部分可能是由你发布的那个 AI 编写的。”

---
标签：[Llm](https://alex000kim.com/tags/llm/) [Ai-Tools](https://alex000kim.com/tags/ai-tools/) [Security](https://alex000kim.com/tags/security/) [Anthropic](https://alex000kim.com/tags/anthropic/)
