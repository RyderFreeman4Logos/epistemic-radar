Title: AgentWay — Master Agent Development, the Agent Way

URL Source: https://agentway.dev/zh/claudecode/permissions

Markdown Content:
Permissions
权限与安全
-----

控制 Claude 的权限——文件访问、工具许可和沙箱化运行。

权限模式
----

Claude Code 有三种权限级别，使用 Shift + Tab 循环切换：

*   **Normal** — Claude 在每次写入文件、执行命令或使用工具前都会征求许可。这是默认模式。
*   **Auto-accept** — Claude 无需询问直接执行。仅在有版本控制的可信项目中使用。
*   **Plan Mode** — 只读模式。Claude 可以探索但不能修改任何内容。

也可以在启动时指定模式：

对于完全无人值守的场景（CI、脚本），使用 `--dangerously-skip-permissions`。此标志禁用所有权限检查，仅在你能控制输入的沙箱环境中使用。

配置允许的工具
-------

精细控制在 `.claude/settings.json` 中。`allowedTools` 数组白名单化特定工具，使 Claude 无需提示即可使用：

每个条目是一个工具名。对于 `Bash`，可以限定到特定命令——`Bash(npm test)` 仅允许该命令无需提示。未匹配的命令仍会触发权限提示。

目录与文件限制
-------

结合 `allowedTools`、hooks 或 CLAUDE.md 指令来限制写入目录：

要硬性执行，使用 [PreToolUse hook](https://agentway.dev/claudecode/hooks) 来拒绝对非批准目录的写入。CLAUDE.md 指令是尽力而为的；hooks 是确定性的。

沙箱化会话
-----

要获得最大隔离性，在容器中运行 Claude：

何时使用沙箱：

*   在不受信任的代码库上运行
*   CI/CD 管道中 Claude 生成或修改代码
*   需要可复现性的评估和基准测试

在容器内，`--dangerously-skip-permissions` 是安全的，因为影响范围限于容器文件系统。

最佳实践
----

*   **从严到宽。** 从 Normal 模式开始，显式白名单你信任的命令。
*   **项目级设置。** 将 `.claude/settings.json` 放入仓库，团队成员共享相同权限。
*   **全局 vs. 项目级。**`~/.claude/settings.json` 适用于所有项目。仓库级别的 `.claude/settings.json` 仅适用于该项目且优先级更高。
*   **用 hooks 审计。** 使用 [Hooks](https://agentway.dev/claudecode/hooks) 记录或阻止工具调用。`PreToolUse` hook 可以强制执行 CLAUDE.md 无法保证的策略。

Agent 权限模型如何运作？

权限系统是自主 Agent 的核心设计模式。Claude Code 的分层方案——模式、白名单和 hooks——直接映射了生产级 Agent 架构中使用的最小权限原则。

[了解 Agent 架构](https://agentway.dev/learn)

延伸阅读
----

*   [Hooks](https://agentway.dev/claudecode/hooks) — 使用生命周期钩子编程化执行权限
*   [CLAUDE.md 指南](https://agentway.dev/claudecode/claude-md) — 设置项目级约束和规范
*   [工作流](https://agentway.dev/claudecode/workflows) — 查看权限在开发工作流中的实际应用

[上一篇 CLAUDE.md 指南](https://agentway.dev/zh/claudecode/claude-md)[下一篇 Hooks](https://agentway.dev/zh/claudecode/hooks)
