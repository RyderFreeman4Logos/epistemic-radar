# Summary

本文解析Agentic RAG（自主智能体检索增强生成）架构。传统RAG检索流程固定，而Agentic RAG赋予智能体反思、规划、工具调用及多智能体协同能力，实现检索动态控制。文章梳理RAG从静态、迭代到自主的三阶段演进，强调其处理复杂查询的优势：智能体可自主分解查询、评估结果、编排多源知识库并动态调整策略。内容聚焦智能体主导的检索路由与知识编排，为构建高级RAG系统提供指导。


---

Title: Agentic RAG · Learn

URL Source: https://agentway.dev/zh/learn/docs/agentic-rag

Markdown Content:
# Agentic RAG · Learn - AgentWay

[AgentWay](https://agentway.dev/zh)

[Agent Lab](https://agentway.dev/zh/learn)·[ClaudeCode](https://agentway.dev/zh/claudecode)·[OpenClaw](https://agentway.dev/zh/openclaw)

[登录](https://agentway.dev/zh/auth)搜索...⌘K EN

[AgentWay](https://agentway.dev/zh)

[首页](https://agentway.dev/zh)[Agent Lab](https://agentway.dev/zh/learn)[ClaudeCode](https://agentway.dev/zh/claudecode)[OpenClaw](https://agentway.dev/zh/openclaw)

Agent Lab

Track 0 · 准备

[P0 · TypeScript Agent 开发基础 Opt](https://agentway.dev/zh/learn/docs/typescript-primer)

Track 1 · 觉醒

[P1 · 什么是 Agent？Ex](https://agentway.dev/zh/learn/docs/basics)[P2 · 工具与行动 Ex](https://agentway.dev/zh/learn/docs/tools)[P3 · LLM 与 Prompt](https://agentway.dev/zh/learn/docs/prompts)

Track 2 · 锻造

[P4 · 记忆系统 Ex](https://agentway.dev/zh/learn/docs/memory "Premium content")[P5 · 评估 Ex](https://agentway.dev/zh/learn/docs/evaluation "Premium content")[P6 · Agent 设计模式 Cap](https://agentway.dev/zh/learn/docs/architecture "Premium content")

Track 3 · 远征

[P7 · MCP 与 Skills Ex](https://agentway.dev/zh/learn/docs/mcp "Premium content")[P8 · Agentic RAG Ex](https://agentway.dev/zh/learn/docs/agentic-rag "Premium content")[P9 · 多 Agent 系统 Ex](https://agentway.dev/zh/learn/docs/multi-agent "Premium content")[P10 · 用 Agent 构建 Agent Ex](https://agentway.dev/zh/learn/docs/code-gen "Premium content")[P11 · 人机协作（HITL）Ex](https://agentway.dev/zh/learn/docs/hitl "Premium content")[P12 · 生产环境 Agent Cap](https://agentway.dev/zh/learn/docs/production "Premium content")

专题

[P13 · 工业级 RAG Ex](https://agentway.dev/zh/learn/docs/industrial-rag "Premium content")[P14 · Agent 微调（SFT）Ex](https://agentway.dev/zh/learn/docs/sft-agents "Premium content")[P15 · LLM 推理部署 Ex](https://agentway.dev/zh/learn/docs/llm-serving "Premium content")[P16 · Agent 安全 Cap](https://agentway.dev/zh/learn/docs/agent-security "Premium content")[P17 · 知识图谱 & GraphRAG Ex](https://agentway.dev/zh/learn/docs/kg-graphrag "Premium content")[P18 · 多模态 & GUI Agent Ex](https://agentway.dev/zh/learn/docs/multimodal-gui "Premium content")

菜单[Agent Lab](https://agentway.dev/zh/learn)[登录](https://agentway.dev/zh/auth)[](https://agentway.dev/zh/learn/chat)

Track 0 · 准备

[P0 · TypeScript Agent 开发基础 Opt](https://agentway.dev/zh/learn/docs/typescript-primer)

Track 1 · 觉醒

[P1 · 什么是 Agent？Ex](https://agentway.dev/zh/learn/docs/basics)[P2 · 工具与行动 Ex](https://agentway.dev/zh/learn/docs/tools)[P3 · LLM 与 Prompt](https://agentway.dev/zh/learn/docs/prompts)

Track 2 · 锻造

[P4 · 记忆系统 Ex](https://agentway.dev/zh/learn/docs/memory "Premium content")[P5 · 评估 Ex](https://agentway.dev/zh/learn/docs/evaluation "Premium content")[P6 · Agent 设计模式 Cap](https://agentway.dev/zh/learn/docs/architecture "Premium content")

Track 3 · 远征

[P7 · MCP 与 Skills Ex](https://agentway.dev/zh/learn/docs/mcp "Premium content")[P8 · Agentic RAG Ex](https://agentway.dev/zh/learn/docs/agentic-rag "Premium content")[P9 · 多 Agent 系统 Ex](https://agentway.dev/zh/learn/docs/multi-agent "Premium content")[P10 · 用 Agent 构建 Agent Ex](https://agentway.dev/zh/learn/docs/code-gen "Premium content")[P11 · 人机协作（HITL）Ex](https://agentway.dev/zh/learn/docs/hitl "Premium content")[P12 · 生产环境 Agent Cap](https://agentway.dev/zh/learn/docs/production "Premium content")

专题

[P13 · 工业级 RAG Ex](https://agentway.dev/zh/learn/docs/industrial-rag "Premium content")[P14 · Agent 微调（SFT）Ex](https://agentway.dev/zh/learn/docs/sft-agents "Premium content")[P15 · LLM 推理部署 Ex](https://agentway.dev/zh/learn/docs/llm-serving "Premium content")[P16 · Agent 安全 Cap](https://agentway.dev/zh/learn/docs/agent-security "Premium content")[P17 · 知识图谱 & GraphRAG Ex](https://agentway.dev/zh/learn/docs/kg-graphrag "Premium content")[P18 · 多模态 & GUI Agent Ex](https://agentway.dev/zh/learn/docs/multimodal-gui "Premium content")

[v 0.1.52-2949f98](https://agentway.dev/zh/changelog)

[学习](https://agentway.dev/zh/learn)/文档/Agentic RAG

P 8 22分钟

# Agentic RAG

超越静态检索。Agentic RAG 让自主 Agent 掌控检索流程——动态规划查询、反思检索结果、编排多源知识。

SDK Focus MCP tools outputFormat multi-step tool calls verification loop

#### RAG 学习路径

本课聚焦于 **Agent 如何控制检索** —— 路由、反思和多源编排。 检索引擎本身的优化（分块、混合搜索、重排序、评估）请参见 [P13: 工业级 RAG](https://agentway.dev/learn/docs/industrial-rag)。 基于图的检索和多跳推理请参见 [P17: GraphRAG](https://agentway.dev/learn/docs/kg-graphrag)。

## RAG 的演进

RAG 经历了三个明显的发展阶段：

text

```
阶段 1：静态 RAG（朴素）
  Query → Retrieve → Generate → Done
  单次检索，单次生成。无反馈循环。

阶段 2：迭代 RAG（进阶）
  Query → Retrieve → Check → Re-retrieve → Generate
  多步检索，预定义流水线。

阶段 3：Agentic RAG（自主）
  Query → Agent 决定策略 → Retrieve/Search/Ask
       → 反思质量 → 调整 → Generate
  Agent 动态控制整个工作流。
```

## 为什么需要 Agentic RAG？

传统 RAG 在处理复杂查询时会失效，因为它将检索视为一次性的黑盒操作。Agentic RAG 通过添加四项关键能力来解决这个问题：

| 能力 | 作用 | 示例 |
| --- | --- | --- |
| **反思** | 自我评估检索质量 | "这些结果没有回答问题——我需要重新组织查询" |
| **规划** | 分解复杂查询 | 将"比较 X 和 Y"拆分为针对每个对象的子查询 |
| **工具使用** | 编排多个检索源 | 向量数据库 + 网络搜索 + SQL 查询 + API 调用 |
| **多 Agent** | 专业化 Agent 协同工作 | 检索 Agent + 事实核查 Agent + 综合 Agent |

## 架构模式

高级课程预览

继续阅读完整内容

高级课程会保留在当前 URL 下供预览，完整正文、闪卡和练习需开通高级版后解锁。

[登录后解锁](https://agentway.dev/auth?redirect=%2Flearn%2Fdocs%2Fagentic-rag)
解锁全部进阶课程、实战练习以及后续更新。

[相关练习: RAG Pipeline](https://agentway.dev/auth?redirect=%2Flearn%2Fpractice%2Frag-pipeline)

[上一篇 P 7: MCP 与 Skills](https://agentway.dev/zh/learn/docs/mcp)[下一篇 P 9: 多 Agent 系统](https://agentway.dev/zh/learn/docs/multi-agent)

本页目录

*   [RAG 的演进](https://agentway.dev/zh/learn/docs/agentic-rag#rag)
*   [为什么需要 Agentic RAG？](https://agentway.dev/zh/learn/docs/agentic-rag#agentic-rag)
*   [架构模式](https://agentway.dev/zh/learn/docs/agentic-rag#section)
