# Summary

EverOS 1.1.0 正式发布，旨在打造开源、本地优先且基于 Markdown 的 Agent 记忆操作系统。新版上线 Knowledge Wiki 与 Reflection 功能：支持将文档自动转化为可编辑、可溯源的 Markdown 知识库，并采用混合检索；后台 Reflection 机制能自动合并分散对话、去重并持续优化记忆。系统以 Markdown 为数据源，搭配 SQLite 与 L

Source: https://x.com/elliotchen100/status/2070076333544362136?s=12


---

# @elliotchen100
**艾略特**

最近更新速度非常快，此版本最后两个重要功能也上线了，有了 Wiki 和 Reflection， 现在全齐活了。

一句话说明白

EverOS 的目标不是做一个 memory API，而是做一个 open-source、local-first、Markdown-native，可进化的 Agent Memory OS。

1. Markdown 是 source of truth
所有长期记忆首先是标准 .md 文件。
能读、能改、能 diff，也能直接进 Git 做版本管理。

2. 可以直接编辑记忆
你改 .md 文件，cascade watcher 会把变化同步到索引。
不需要每次都走 SDK、API、dashboard 或 backend update path。

3. 本地三件套就能跑
Markdown + SQLite + LanceDB。
不需要 MongoDB、Elasticsearch、Redis，也不依赖 managed service。

4. 用户记忆和 Agent 记忆是双轨的
用户有 episodes / profile。
Agent 有 cases / skills。
这两类记忆不是混在一起的 chat history，而是分离的一等记忆表面。

5. 检索作用域是正交的
可以按 user_id、agent_id、app_id、project_id、session_id 来组合检索。
不是只能被某个 thread、namespace 或 tenant 绑死。

6. Knowledge Wiki 是可编辑、可溯源的
上传的资料会变成 Markdown 知识页。
有 taxonomy、CRUD API、topic search，也能回到源文件看上下文。

7. Reflection 让记忆会自己进化
它会在 session 之间离线整理 episode clusters，合并零散记忆，并持续改进 profile 和 skills。
不是只做 retrieval，而是真的有后台 consolidation。

> **七仔** (@Yangtze_Seventh):
> 未来的 Agent 不只是会调用工具，而是要有一套不会丢、不会乱、能自己整理的长期记忆。
>
> EverOS 1.1.0 的重点就是这个方向：
>
> 1. Knowledge Wiki
>
> 以前 EverOS 主要处理 conversation / agent trajectory 里的 memory。
>
> 现在可以把 Markdown / PDF / DOCX 这类文档上传进来，自动抽成 topic tree，生成可读、可编辑、可 Git 管理的 Markdown 知识页。
>
> 同时保留原文件，并支持BM25 + vector + rerank 的 hybrid search。
>
> 简单说：给 Agent 接上一个本地优先、可溯源、能检索的外挂知识库。
>
> 2. Reflection
>
> 长期记忆不能只是一直往里塞。
>
> 1.1.0 加了后台 Reflection：把多次对话里分散的 episodes 按类别合并成一条更完整的时间线叙事，保留最新状态，去重，并 soft-archive 旧片段。
>
> 这有点像 Dream-like memory consolidation：
>
> 白天继续工作，后台整理记忆。
>
> EverOS 1.1.0 is out！
> ![image](https://pbs.twimg.com/media/HLoDAvabYAAYHWP.jpg?name=orig)
