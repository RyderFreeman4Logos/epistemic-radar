Title: AgentWay — Master Agent Development, the Agent Way

URL Source: https://agentway.dev/zh/claudecode/getting-started

Markdown Content:
Getting Started
Claude Code 快速入门
----------------

安装 Claude Code，配置项目，运行第一个会话。

1. 安装 Claude Code
-----------------

Claude Code 是一个在终端中运行的 CLI 工具。使用一条命令即可安装：

其他安装方式：

*   `brew install claude-code`（macOS）
*   `npm install -g @anthropic-ai/claude-code`（Node.js）

你需要 **Claude.ai Max 订阅** 或 **Anthropic API 密钥**（通过 Claude Console 获取）来完成认证。

2. 首次运行
-------

进入任意项目目录，输入 `claude` 启动交互会话：

Claude 会分析你的项目结构并开始交互对话。试试这些命令：

3. 配置 CLAUDE.md
---------------

在项目根目录创建 `CLAUDE.md` 文件，为 Claude 提供持久化上下文。你可以自动生成：

或手动创建基础配置：

保持简洁。对每一行都问自己：_如果删掉这行，Claude 会犯错吗？_ 如果不会，就删掉。查看 [CLAUDE.md 深度指南](https://agentway.dev/claudecode/claude-md) 了解高级用法。

4. 自定义斜杠命令
----------

在 `.claude/commands/` 目录中定义可复用的命令：

然后在任意会话中使用 `/review` 调用。命令会自动发现。

5. 理解权限系统
---------

Claude Code 对工具使用采用三级权限系统：

*   **Allow（允许）** — 工具自动运行（如读取文件）
*   **Ask（询问）** — Claude 在运行前请求你的批准（写操作的默认行为）
*   **Deny（拒绝）** — 工具被完全禁止

使用 Shift + Tab 在普通模式、自动接受模式和计划模式之间切换。查看 [计划模式](https://agentway.dev/claudecode/plan-mode) 了解只读探索。

为什么 CLAUDE.md 如此重要？

延伸阅读
----

*   [键盘快捷键](https://agentway.dev/claudecode/productivity) — 掌握 CLI 快捷操作
*   [CLAUDE.md 指南](https://agentway.dev/claudecode/claude-md) — 高级上下文配置
*   [计划模式](https://agentway.dev/claudecode/plan-mode) — 安全的只读探索

[下一篇 CLAUDE.md 指南](https://agentway.dev/zh/claudecode/claude-md)
