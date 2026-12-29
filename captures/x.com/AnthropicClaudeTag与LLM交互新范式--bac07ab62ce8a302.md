# Summary

Anthropic推出Claude Tag，支持在Slack中@Claude派活。Karpathy视其为LLM交互第三次范式转变：从网页、App进化为嵌入工作流的持久异步实体。Orosz指出核心是云端AI深度集成内部系统后“开箱即用”，大幅降低新人配置成本。集成落地难度仍是关键，开源社区正探索具备主动感知能力的数字员工方案。

Source: https://x.com/0xding/status/2071468929843921070?s=12


---

### @dotey (宝玉)

Anthropic 上周发布了 Claude Tag，目前以 beta 形式面向 Claude Team 和 Enterprise 用户开放。

简单说，Claude Tag 让团队可以在 Slack 频道里 @ Claude，像 @ 同事一样给它派活。管理员事先配置好 Claude 能访问哪些频道、工具、数据源和代码库，之后频道里的任何人都能直接给它布置任务，Claude 会在后台拆解、执行，完成后在 Slack 线程里回复结果。

Claude Tag 发布当天，Andrej Karpathy 发了一条长帖，称这是 LLM 交互方式的第三次重大重新设计。他的框架是这样的：

第一代，LLM 是你去访问的网站（ChatGPT 网页版）；
第二代，是你下载到电脑上的 App（Codex App、Claude 桌面端、Cursor 这类）；
第三代，也就是 Claude Tag 代表的方向，LLM 变成了一个持久存在、异步运行、拥有组织级工具和上下文的实体，直接嵌入团队的工作流里。

Karpathy 说，一旦底层的集成工作做好了（工具、计算环境、权限、记忆这些），Claude 就像一个无缝加入团队的成员，你像跟人说话一样跟它沟通，它能处理各种各样的工作。他的原话是：
> "it really takes a while to wrap your head around it, but it works and it is awesome"。

这条帖子引发了两极反应。一部分人认为 Karpathy 在给 Anthropic 做软广，一个 Slack bot 而已，何至于"第三次重新设计"。另一部分人则认为他抓住了一个真实的产品范式变化，只是用了一个很容易被误读的产品（Slack 集成）来承载这个观点。

Gergely Orosz 今天发帖说，他跟 Anthropic 内部几个人聊过之后，理解了 Karpathy 在说什么，也理解了为什么很多人会误解。

重点不在 Slack。真正的突破是一个云端 AI 被接入了公司内部系统后开箱即用。Slack 只是入口，背后是云端执行环境、持久记忆、工具集成和组织级权限控制这套组合。

他举了个例子：两周前有家创业公司给他演示了自己搭的类似系统，在 Slack 里 @ 一下就能启动云端开发环境、自动连接内部工具。他们的评价是“绝对的 game changer”，因为触发并行工作变得极其简单。

这套东西对已经配好本地开发环境的工程师来说没什么新鲜感，就是个“哦，然后呢”的反应。真正受益的是三类人：
1. 新入职员工
2. 非工程师
3. 以及需要改动不熟悉代码库的开发者
他们不再需要花时间配本地环境了。

那家创业公司花了几个月才把这套集成做出来，这里面集成才是核心难题，未来会有更多厂商跟进这个模式，因为“云端开发环境 + agent + 集成 + Slack 入口”这个组合才是真正的解锁点。

Claude Tag 并非没有竞争对手。GitHub Copilot 已经支持在 Slack 里 @ GitHub 触发 coding agent，OpenAI Codex 也在做云端异步执行，Salesforce 更是凭借 Slack 东家的身份天然占据入口。Claude Tag 的差异化在于频道级共享身份、持久记忆和异步执行的组合，但“集成”这两个字说起来容易，做到“just works”是另一回事。

这家创业公司花几个月才搞定的事，Anthropic 能不能让企业客户开箱即用，才是这个产品能不能兑现 Karpathy 那番愿景的关键。

> **Gergely Orosz** (@GergelyOrosz):
> I talked with a few folks inside Anthropic and I am starting to understand what @karpathy is saying (and what lots of people are misunderstanding)
>
> It's not about Slack, but about a cloud AI, hooked up to ALL internal company systems, that "just works." THIS is the breakthrough
>
>> **Andrej Karpathy** (@karpathy):
>> This is a new paradigm for interacting with Claude that is significantly more "inline" with all the other human activity org-wide. Once you do all of the under the hood engineering work to make this "just work" (e.g. across tools, integrations, compute environments, memory, security, etc.), Claude basically joins the team in a seamless way - you can talk to it as you would talk to a person and it can help with a very large variety of workloads.
>>
>> Imo this is the 3rd major redesign of LLM UIUX. The first paradigm was that the LLM is a website you go to, the second was that it is an app you download to your computer. This third one is that it is a self-contained, persistent, asynchronous entity with org-wide tools and context, working alongside teams of humans. It really takes a while to wrap your head around it, but it works and it is awesome.
>>
>>> **Claude** (@claudeai):
>>> Introducing Claude Tag, a new way for teams to work with Claude.
>>>
>>> In Slack, Claude joins as a team member with access to the channels and tools you choose. Tag Claude in and delegate tasks to it while you focus on other work.
>>> [video](https://video.twimg.com/amplify_video/2069465784653348866/vid/avc1/1920x1080/aOm62nVrBOoaXvw_.mp4?tag=28)

---

### @0xDing (Ding)

@dotey 我们在做1个相近的开源版。从“数字助理”转变为“数字员工”，这块最大的区别在于对群里消息的主动感知能力。 https://github.com/AgentBull/ankole/blob/main/docs/design-docs/SignalsGateway.md#core-user-stories
