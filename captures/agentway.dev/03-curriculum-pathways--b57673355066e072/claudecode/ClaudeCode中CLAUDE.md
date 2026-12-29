Title: AgentWay — Master Agent Development, the Agent Way

URL Source: https://agentway.dev/zh/claudecode/claude-md

Markdown Content:
CLAUDE.md
CLAUDE.md 深度指南
--------------

CLAUDE.md 是 Claude 在每次会话开始时读取的持久化上下文。

文件层级
----

Claude Code 从最广泛到最具体的层级读取 CLAUDE.md 文件：

1.   `~/.claude/CLAUDE.md` — 全局偏好（适用于所有项目）
2.   `./CLAUDE.md` — 项目根目录（主要项目上下文）
3.   `./src/CLAUDE.md` — 子目录覆盖（该区域的专用上下文）

所有层级会被合并。子目录文件是对项目根目录文件的补充（而非替换）。将信息放置在最适用的具体层级。

精准原则
----

对于 CLAUDE.md 中的每一行，问自己：_如果我删除这行，Claude 会犯错吗？_

*   如果是 → 保留它
*   如果否 → 删除它

简短而精准的 CLAUDE.md 胜过冗长而泛泛的版本。上下文窗口中的每个 token 都有成本——无关的上下文会分散 Claude 对重要内容的注意力。

应该包含的内容
-------

### 构建和测试命令

最具影响力的内容。Claude 会使用这些命令来运行、测试和检查你的代码：

### 架构和关键文件

### 编码规范

只包含 Claude 在没有明确指导时会出错的规范：

### 项目特定警告

生成和更新
-----

*   `/init` — 通过扫描项目自动生成 CLAUDE.md
*   # 键 — 在会话期间交互式更新 CLAUDE.md（Claude 会根据对话建议添加内容）
*   手动编辑 — 像对待其他配置文件一样；定期审查和精简

反模式
---

*   **直接复制整个 README** — CLAUDE.md 不是文档，而是运行上下文。
*   **列出每个文件** — Claude 可以探索文件系统。只列出不明显的入口文件。
*   **泛泛的编码建议** — "写干净的代码" 毫无意义。"使用 server actions 而非 API routes" 才是可操作的。
*   **从不更新** — 你的项目在演进。当重大架构变更发生时，重新审视 CLAUDE.md。

为什么精简的上下文比更多上下文效果更好？

延伸阅读
----

*   [快速开始](https://agentway.dev/claudecode/getting-started) — 包含基础 CLAUDE.md 的快速设置
*   [Hooks](https://agentway.dev/claudecode/hooks) — 执行 CLAUDE.md 单独无法保证的规则
*   [Skills 和 Subagents](https://agentway.dev/claudecode/skills) — 通过模块化能力扩展 Claude

[上一篇 快速开始](https://agentway.dev/zh/claudecode/getting-started)[下一篇 权限与安全](https://agentway.dev/zh/claudecode/permissions)
