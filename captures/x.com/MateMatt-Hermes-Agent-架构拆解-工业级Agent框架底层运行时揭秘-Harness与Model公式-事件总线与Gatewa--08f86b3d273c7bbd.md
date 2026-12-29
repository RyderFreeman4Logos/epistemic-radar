# Summary

本文深度拆解 Hermes Agent 框架底层运行时架构。文章指出 AI Agent 本质是状态化、事件驱动且长期存活的系统，其核心公式为 Agent = Harness + Model。文章逐层剖析了从用户入口、适配器、事件总线、GatewayRunner 调度器、本地 AIAgent 控制器到远端 LLM 接口的完整链路，重点解释了共享线程池调度、会话并发控制及 ReAct 循环机制，揭示了

Source: https://x.com/mate_mattt/status/2074313623523271010?s=12


---

# @mate_mattt
**MateMatt**

Source: https://x.com/mate_mattt/status/2074313623523271010?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mate_mattt (MateMatt)

- ID: `2074313623523271010`
- URL: https://x.com/mate_mattt/status/2074313623523271010

[推文 2074313623523271010 正文](../_tweets/10/2074313623523271010--981064d45cf42fa52c9a4c8595634d5d070484c946baf232f6e058d8344a17e6.md) <!-- radar-tweet lf -->
