# Summary

文章分析Karpathy加入Anthropic预训练团队的意义，认为这并非普通跳槽，而是研究者重返核心研发现场。他将主导用Claude加速预训练的研究，推动AI研发从代码堆砌转向上下文驱动。此举将系统化研究流程，将隐性知识转化为模型可理解的语境，并深刻影响未来AI产品向协作型研究代理的演进，标志着AI竞争进入模型深度参与研发循环的新阶段。


---

# @elliotchen100
**艾略特** | Sat May 23 06:52:53 +0000 2026

Karpathy 去 Anthropic 这件事，我现在更愿意把它看成一个人回到现场，而不是一次普通跳槽。

如果只从公司关系看，这当然很有戏剧性：OpenAI founding team 成员、Tesla Autopilot 早期负责人，去了 OpenAI 现在最难缠的竞争对手。但这个角度太容易把故事讲浅，最后只剩「谁挖了谁」「谁赢了谁」。

真正有意思的是，Karpathy 过去几年其实一直站在两个身份之间。一个身份是 frontier researcher：他知道最前沿的大模型训练、系统工程、数据和组织到底长什么样。另一个身份是 public educator：他很在意怎么把复杂东西讲清楚，怎么让更多人真正理解模型，而不是只会复述几个新名词。

这两个身份都很重要，但它们之间有张力。老师讲久了，会离训练场越来越远。AI 这一轮变化太快，2024 年大家还在争论模型能力，2025 年开始集中讨论 agent，到了 2026 年，一个更核心的问题已经冒出来：模型能不能参与训练下一个模型。站在外面当然能观察，但很难知道哪些变化是真拐点，哪些只是 demo 很漂亮。

所以我觉得，他官宣里最关键的不是「加入 Anthropic」这几个字，而是那句「get back to R&D」。这句话很平，但它解释了很多事。Karpathy 不是去拿一个新 title，也不是去给 Claude 做一层漂亮外壳。他是在回到一个只有场内才能看清楚的位置。

Anthropic 给他的，也不是一个普通研究岗。公开信息里最重要的细节是：他会进入 pre-training team，并组一个小团队，用 Claude 加速 pre-training research。换句话说，他去做的不是 Claude 的功能，而是 Claude for Claude。

 

这句话听起来像一个梗，但它其实是 frontier lab 下一阶段竞争的核心问题。GPU 当然重要，数据当然重要，算法当然重要。但当所有大公司都在堆这些东西时，另一个差异会变得越来越关键：谁能更快把一个模糊 hypothesis 变成可跑实验，谁能更快读懂训练里的异常，谁能更快找到失败实验之间的共同点，谁能更快把研究员的判断沉淀成下一轮实验。

这些事过去主要靠研究员、工程师和内部工具慢慢磨。现在的问题变成：Claude 能不能参与进去？不是让 Claude 写几段脚本，而是让 Claude 成为研究流程里的一个工作单元：整理实验日志，追踪数据变化，读 pipeline，读 eval 结果，提出 ablation，把不同实验之间的关系串起来。

如果这条路跑通，Anthropic 得到的就不是一个更会写代码的 Claude，而是一个更会参与 Claude 诞生过程的 Claude。这才是 Karpathy 适合去的地方。他过去几年一直在讲 Software 3.0：软件正在从 code 变成 context，人通过 prompt、tools、memory、instructions 去编程一个 LLM。把这套话放回 pre-training，就会更有意思：未来训练模型的过程本身，也会变成 Software 3.0 的一部分。

这也解释了 Anthropic 这家公司接下来可能会怎么走。它不一定是最会讲消费级叙事的公司，OpenAI 更像在把 ChatGPT 推成默认入口，Google 更像在押 multimodal output 和生成式 UI。Anthropic 的长期气质更像是另一条线：让模型稳定进入人的工作上下文，理解工具边界，按 spec 工作，留下可追踪结果。

Claude Code、Artifacts、MCP、项目指令、sub agents，这些东西单看都是功能。连起来看，它们其实是在回答同一个问题：怎样让一个模型真正成为工作系统的一部分？这也是 Karpathy 的世界观和 Anthropic 的产品气质能够接上的地方。

Karpathy 5 月 12 日那条 HTML output 推文，也可以放进这个故事里看。他当时讲的是：人更喜欢用 audio 输入，但 AI 更适合用 vision 输出。输出会从 raw text 到 markdown，到 HTML，再往 video 和 interactive simulation 走。表面看是在讲输出格式，我更愿意把它理解成在讲 interface：人和 AI 之间的接口正在变化。

以前我们把 AI 当聊天框，所以 text 就够了。后来我们把 AI 当工具，所以 markdown、代码、表格、HTML 开始重要。再往后，如果 AI 真的要进入工作环境，它必须同时理解输入端的 context，和输出端的可交互表达。所以 5/12 和 5/19 能连起来：前者是在讲 interface，后者是一个人去了最执着于 context 和 agent workflow 的公司。

我不想把这件事讲成「Anthropic 赢了」这种简单结论。更准确的说法是：Karpathy 的加入让 Anthropic 的一个长期判断变得更清楚。下一阶段模型竞争，不只是哪个模型回答更聪明，而是谁能把模型放进更高质量的研究和工作循环里。

 

那 Karpathy 具体能带来什么？我觉得有三层。

第一，他可能会把 pre-training research 里大量细碎但关键的工作系统化。frontier research 里很多进展不在发布会上，而在数据清洗、实验复现、训练日志、eval 设计、异常排查、baseline 对比这些地方。一个能稳定参与这些环节的 Claude，对 Anthropic 的价值会比一个只会写 demo 的 Claude 大得多。

第二，他可能会把「研究员的判断」写成模型能读懂的 context。Karpathy 最擅长的事情之一，就是把复杂系统拆开，把 tacit knowledge 变成别人能理解的结构。现在他要做的，可能不是把这些东西讲给学生听，而是把它们整理成 Claude 能理解、能追踪、能复用的研究环境。

第三，这件事会反过来影响 Claude 的产品气质。如果一个模型长期被用于 spec、实验、debug、eval、research memory，它最后大概率会更擅长类似的工作：听懂复杂约束，保留长上下文，处理多步任务，解释中间判断，和人一起做不确定的问题。

这不会立刻体现在某个发布会上。它更可能先体现在 Anthropic 内部研究效率上，然后慢慢渗到 Claude Code、Artifacts、长上下文、MCP 和企业工作流里。也就是说，Karpathy 去 Anthropic 之后，最值得看的不是他会不会马上发论文，而是 6 到 18 个月后，Claude 会不会更像一个能参与复杂项目的研究同事：更能读懂项目，更能追踪上下文，更能提出实验，更能解释失败，也更能把人的模糊意图变成可验证的工作。

所以这次跳槽真正有意思的地方，不是明星工程师去了哪家公司，而是一个长期在「教 AI」和「教人理解 AI」之间来回走的人，回到了一个新的交叉点：用 AI 参与下一代 AI 的训练。

如果你是创业者，这件事落到自己身上也很直接：未来的产品，不只是给人用，也会给 agent 用；未来的文档，不只是给人读，也会给 agent 读；未来的工作流，不只是让人点击，也要让 agent 能理解、调用、验证和恢复。

Karpathy 去 Anthropic 这件事提醒我的不是「谁赢谁输」，而是我们可能正在进入一个阶段：最重要的软件，不再只是写出来的 code，而是能被模型读懂、执行、纠错和继承的 context。

Karpathy 选择回到训练场，可能就是因为这件事只有在场内才能真正看清楚。

资料放这里，方便自己 verify：

Karpathy 官宣与 pre-training 细节：https://techcrunch.com/2026/05/19/openai-co-founder-andrej-karpathy-joins-anthropics-pre-training-team/

Axios 对这次加入的简短整理：https://www.axios.com/2026/05/19/anthropic-openai-karpathy-andrej-claude

Karpathy Sequoia Ascent 2026 整理：https://karpathy.bearblog.dev/sequoia-ascent-2026/

Karpathy 5/12 HTML 推文：https://x.com/karpathy/status/2053872850101285137
