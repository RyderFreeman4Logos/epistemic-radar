# Summary

本文介绍Google推出的开放知识格式（OKF v0.1），旨在解决企业级AI Agent面临的上下文碎片化痛点。OKF采用极简的Markdown加YAML元数据结构，无需复杂SDK或数据库，仅靠文件与Git即可实现知识管理。该格式可作为多Agent系统的长期记忆，促进跨团队、跨工具的知识互操作与版本控制。目前处于早期阶段，生态仍在成长中，是缓解上下文贫乏的关键基础设施。

Source: https://x.com/mylifcc/status/2065863057084199153?s=12


---

# @mylifcc
**lifcc**

Karpathy 的 LLM Wiki 被Google模式标准化了！！

企业级（大规模）AI Agent 最大的痛点不是模型不够强，而是上下文碎片化。公司里的 schema、metric 定义、runbook、join path 全散落在 catalog、wiki、代码注释、甚至老工程师脑子里。每次新 Agent 都要从头组装知识，重复造轮子。

Google 直接甩出解决方案：Open Knowledge Format (OKF v0.1) —— 一个极简、开放、人类和 Agent 都友好的知识格式。

![image](https://pbs.twimg.com/media/HKtpqhuaYAAKuTK.jpg?name=orig)

---

OKF 的核心理念超级简单：

一个目录 = 一个知识 Bundle
每个概念（table、metric、API、playbook）就是一个 .md 文件
用 YAML frontmatter 做结构化元数据（type、title、description、resource、tags、timestamp）
正文用普通 Markdown + 内部链接形成知识图谱

完全不需要 SDK、数据库、专有平台。Just files + Git。

---

Obsidian、CLAUDE.md、AGENTS.md、metadata-as-code……这些零散实践终于有了一个 interoperable 的 lingua franca。
Google 还开源了：

BigQuery 自动 enrichment Agent（读 dataset → 生成+丰富 OKF）
单文件静态 HTML visualizer（graph view）
GA4、Stack Overflow、Bitcoin 等 sample bundles

---

Harness / 多 Agent 系统可以直接挂载 OKF bundle 作为长期记忆
不同团队、不同工具产出的知识终于能无缝互操作
版本控制 + Git 天然支持，LLM 负责维护 cross-ref 和更新
解决「context poverty」的一个关键基础设施

---

当然 v0.1 还很早期：

只有最小的约定（type 字段必填）
生态要慢慢长（producer/consumer 越多越好）
矛盾处理、冲突合并还是得靠 Agent 自己或人工 curation

---

推荐大家去读原文（8 分钟）： https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing/
