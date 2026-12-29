# Summary

本文解析了 Anthropic 发布的 MCP 无状态核心更新。旧版 MCP 依赖会话状态，导致无法横向扩展；新版移除会话握手，每个请求自带协议版本和能力信息，支持无状态部署。同时，文章引用了作者早前关于 MCP 与 CLI 之争的长文，指出真正的问题在于将工具定义全部加载进上下文，提出 Code Mode 模式：让模型编写代码调用工具，按需导入类型化模块，大幅降低 token 消耗。

Source: https://x.com/akshay_pachaar/status/2082454281630961687?s=12


---

# @akshay_pachaar
**Akshay 🚀**

Source: https://x.com/akshay_pachaar/status/2082454281630961687?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @akshay_pachaar (Akshay 🚀)

- ID: `2082454281630961687`
- URL: https://x.com/akshay_pachaar/status/2082454281630961687

[推文 2082454281630961687 正文](../_tweets/87/2082454281630961687--eb2aaf929745ecfeb19ea028a4109c4aa522b084bcdaff850baeba9199ac710d.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @akshay_pachaar/2053166970166772052**
>
> #### Q1 @akshay_pachaar (Akshay 🚀)
>
> - ID: `2053166970166772052`
> - URL: https://x.com/akshay_pachaar/status/2053166970166772052
>
> [推文 2053166970166772052 正文](../_tweets/52/2053166970166772052--832b7d802da442a7cdb97dc3033393b20096dd0efcac13c717fa0a1c5205d9f0.md) <!-- radar-tweet lf -->
>
