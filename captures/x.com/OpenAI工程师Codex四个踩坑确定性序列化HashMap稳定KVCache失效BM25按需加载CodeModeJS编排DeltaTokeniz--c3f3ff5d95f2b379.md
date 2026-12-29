# Summary

OpenAI工程师交底Codex/ChatGPT Work优化细节：MCP工具用无序HashMap导致序列化顺序不稳定，Prompt前缀变化、KV Cache失效、Prefill重算，需确定性序列化；几百个工具不全塞上下文，只暴露核心工具加tool_search，用BM25词法搜索而非向量库；引入Code Mode，让模型写小JS脚本一次性编排调用并过滤数据；只对新增消息做Delta Tokeni

Source: https://x.com/mylifcc/status/2126202360292655269?a=04DIfEDitYvB1oCNTdU&s=12


---

# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2126202360292655269?a=04DIfEDitYvB1oCNTdU&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2126202360292655269`
- URL: https://x.com/mylifcc/status/2126202360292655269

[推文 2126202360292655269 正文](../_tweets/69/2126202360292655269--e260d8f4c71b71d290a901bd251553f0761ff508b71642d73bd7e3dd0cfa8479.md) <!-- radar-tweet lf -->
