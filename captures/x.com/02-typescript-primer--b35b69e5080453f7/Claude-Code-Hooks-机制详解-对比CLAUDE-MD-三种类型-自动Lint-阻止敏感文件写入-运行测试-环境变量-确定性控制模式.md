Title: AgentWay — Master Agent Development, the Agent Way

URL Source: https://agentway.dev/zh/claudecode/hooks

Markdown Content:
Hooks
Hooks
-----

在 Claude 使用工具前后自动运行的确定性脚本。

Hooks vs. CLAUDE.md
-------------------

关键区别：

*   **CLAUDE.md** — 建议性。Claude 会阅读并_尝试_遵循，但可能遗忘或判断失误。
*   **Hooks** — 确定性。你的脚本每次都会自动运行，无论如何。Claude 无法跳过。

使用 CLAUDE.md 来设置指南和偏好。使用 hooks 来设置绝对不能违反的规则。

Hook 类型
-------

*   **PreToolUse** — 在 Claude 执行工具之前运行（例如，阻止写入敏感文件）
*   **PostToolUse** — 在工具完成之后运行（例如，每次写入文件后自动 lint）
*   **Notification** — 在特定事件时触发（例如，任务完成时发送 Slack 消息）

配置
--

Hooks 在 `.claude/settings.json` 的 `hooks` 键下定义：

`matcher` 字段指定触发 hook 的工具。`command` 是一个 shell 命令，运行时会使用 Claude Code 设置的环境变量。

实用示例
----

### 每次写入后自动 Lint

### 阻止写入敏感文件

如果 pre-hook 返回退出码 1，Claude Code 会阻止工具执行。

### 修改后运行测试

环境变量
----

运行 hooks 时，Claude Code 会设置以下变量：

*   `$CLAUDE_FILE_PATH` — 正在读取或写入的文件
*   `$CLAUDE_TOOL_NAME` — 正在使用的工具（例如 `write_file`、`run_command`）
*   `$CLAUDE_PROJECT_DIR` — 项目根目录

Hooks 是对 agent 的确定性控制

建议性与确定性的区别是 agent 设计中的核心概念。Hooks 让你获得有保障的行为，无论 LLM 做出什么决定——这是所有生产级 agent 系统中使用的模式。

[了解工具使用和 agent 控制模式](https://agentway.dev/learn)

延伸阅读
----

*   [CLAUDE.md 指南](https://agentway.dev/claudecode/claude-md) — 建议性上下文（与 hooks 互补）
*   [Skills 与子 Agent](https://agentway.dev/claudecode/skills) — 扩展 Claude 的能力
*   [工作流](https://agentway.dev/claudecode/workflows) — 在开发工作流中使用 hooks

[上一篇 权限与安全](https://agentway.dev/zh/claudecode/permissions)[下一篇 Skills 与子代理](https://agentway.dev/zh/claudecode/skills)
