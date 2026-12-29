Title: Best practices / 最佳实践

URL Source: https://developers.openai.com/codex/learn/best-practices

Published Time: Fri, 13 Mar 2026 08:50:11 GMT

Markdown Content:

Best practices
==============
最佳实践

Getting started with Codex and proven practices for better results
开始使用 Codex，并了解能够获得更好结果的成熟实践

If you’re new to Codex or coding agents in general, this guide will help you get better results faster. It covers the core habits that make Codex more effective across the [CLI](https://developers.openai.com/codex/cli), [IDE extension](https://developers.openai.com/codex/ide), and the [Codex app](https://developers.openai.com/codex/app), from prompting and planning to validation, MCP, skills, and automations.
如果你是 Codex 或编程智能体的新手，本指南将帮助你更快地获得更好的结果。它涵盖了使 Codex 在 [CLI](https://developers.openai.com/codex/cli)、[IDE 扩展](https://developers.openai.com/codex/ide) 和 [Codex 应用](https://developers.openai.com/codex/app) 中更有效的核心习惯，从提示（prompting）和计划到验证、MCP、技能和自动化。

Codex works best when you treat it less like a one-off assistant and more like a teammate you configure and improve over time.
当你把 Codex 不仅仅看作一个一次性的助手，而是一个你可以不断配置和改进的团队成员时，它的表现最好。

A useful way to think about this: start with the right task context, use `AGENTS.md` for durable guidance, configure Codex to match your workflow, connect external systems with MCP, turn repeated work into skills, and automate stable workflows.
一个有用的思考方式：从正确的任务上下文开始，使用 `AGENTS.md` 提供持久的指导，配置 Codex 以匹配你的工作流，通过 MCP 连接外部系统，将重复的工作转化为技能，并自动化稳定的工作流。

Strong first use: Context and prompts
-------------------------------------
强大的第一步：上下文和提示

Codex is already strong enough to be useful even when your prompt isn’t perfect. You can often hand it a hard problem with minimal setup and still get a strong result. Clear [prompting](https://developers.openai.com/codex/prompting) isn’t required to get value, but it does make results more reliable, especially in larger codebases or higher-stakes tasks.
即使你的提示不够完美，Codex 已经强大到足以发挥作用。你通常可以在最少的设置下交给它一个难题，仍然能得到很好的结果。虽然清晰的 [提示](https://developers.openai.com/codex/prompting) 不是获取价值的必要条件，但它确实能让结果更可靠，特别是在较大的代码库或高风险的任务中。

If you work in a large or complex repository, the biggest unlock is giving Codex the right task context and a clear structure for what you want done.
如果你在一个大型或复杂的仓库中工作，最大的突破点是给 Codex 正确的任务上下文以及你想要完成工作的清晰结构。

A good default is to include four things in your prompt:
一个好的默认做法是在你的提示中包含四件事：

*   **Goal:** What are you trying to change or build?
*   **目标：** 你想要改变或构建什么？
*   **Context:** Which files, folders, docs, examples, or errors matter for this task? You can @ mention certain files as context.
*   **上下文：** 哪些文件、文件夹、文档、示例或错误对这项任务很重要？你可以通过 @ 提及某些文件作为上下文。
*   **Constraints:** What standards, architecture, safety requirements, or conventions should Codex follow?
*   **约束：** Codex 应该遵循哪些标准、架构、安全要求或规范？
*   **Done when:** What should be true before the task is complete, such as tests passing, behavior changing, or a bug no longer reproducing?
*   **完成标准：** 在任务完成之前应该满足什么条件，例如测试通过、行为改变或错误不再重现？

This helps Codex stay scoped, make fewer assumptions, and produce work that’s easier to review.
这有助于 Codex 保持在范围内，减少假设，并产生更容易审查的工作。

Choose a reasoning level based on how hard the task is and test what works best for your workflow. Different users and tasks work best with different settings.
根据任务的难度选择推理级别，并测试最适合你工作流的设置。不同的用户和任务在不同的设置下表现最好。

*   Low for faster, well-scoped tasks
*   低（Low）：适用于较快、范围明确的任务
*   Medium or High for more complex changes or debugging
*   中（Medium）或高（High）：适用于更复杂的更改或调试
*   Extra High for long, agentic, reasoning-heavy tasks
*   极高（Extra High）：适用于长期的、智能体化的、重推理的任务

To provide context faster, try using speech dictation inside the Codex app to dictate what you want Codex to do rather than typing it.
为了更快地提供上下文，可以尝试在 Codex 应用中使用语音听写来描述你想要 Codex 做什么，而不是打字。

Plan first for difficult tasks
------------------------------
对于困难任务，先进行计划

If the task is complex, ambiguous, or hard to describe well, ask Codex to plan before it starts coding.
如果任务复杂、模糊或难以描述清楚，请在 Codex 开始编码之前要求它制定计划。

A few approaches work well:
有几种方法效果很好：

**Use Plan mode:** For most users, this is the easiest and most effective option. Plan mode lets Codex gather context, ask clarifying questions, and build a stronger plan before implementation. Toggle with `/plan` or Shift+Tab.
**使用计划模式（Plan mode）：** 对于大多数用户来说，这是最简单且最有效的选择。计划模式允许 Codex 在实施之前收集上下文、提出澄清问题并建立更强大的计划。使用 `/plan` 或 Shift+Tab 进行切换。

**Ask Codex to interview you:** If you have a rough idea of what you want but aren’t sure how to describe it well, ask Codex to question you first. Tell it to challenge your assumptions and turn the fuzzy idea into something concrete before writing code.
**让 Codex 采访你：** 如果你对想要的东西有一个大致的想法，但不确定如何描述清楚，可以让 Codex 先向你提问。告诉它挑战你的假设，并在编写代码之前将模糊的想法转化为具体的东西。

**Use a PLANS.md template:** For more advanced workflows, you can configure Codex to follow a `PLANS.md` or execution-plan template for longer-running or multi-step work. For more detail, see the [execution plans guide](https://developers.openai.com/cookbook/articles/codex_exec_plans).
**使用 PLANS.md 模板：** 对于更高级的工作流，你可以配置 Codex 遵循 `PLANS.md` 或执行计划模板，以进行长期运行或多步骤的工作。有关更多详情，请参见 [执行计划指南](https://developers.openai.com/cookbook/articles/codex_exec_plans)。

Make guidance reusable with `AGENTS.md`
---------------------------------------
使用 `AGENTS.md` 使指导可重用

Once a prompting pattern works, the next step is to stop repeating it manually. That’s where [AGENTS.md](https://developers.openai.com/codex/guides/agents-md) comes in.
一旦提示模式生效，下一步就是停止手动重复。这就是 [AGENTS.md](https://developers.openai.com/codex/guides/agents-md) 发挥作用的地方。

Think of `AGENTS.md` as an open-format README for agents. It loads into context automatically and is the best place to encode how you and your team want Codex to work in a repository.
将 `AGENTS.md` 视为智能体的开放格式 README。它会自动加载到上下文中，是编码你和你的团队希望 Codex 如何在仓库中工作的最佳场所。

A good `AGENTS.md` covers:
一个好的 `AGENTS.md` 涵盖：

*   repo layout and important directories
*   仓库布局和重要目录
*   How to run the project
*   如何运行项目
*   Build, test, and lint commands
*   构建、测试和 lint 命令
*   Engineering conventions and PR expectations
*   工程规范和 PR 预期
*   Constraints and do-not rules
*   约束和禁止规则
*   What done means and how to verify work
*   完成意味着什么以及如何验证工作

The `/init` slash command in the CLI is the quick-start command to scaffold a starter `AGENTS.md` in the current directory. It’s a great starting point, but you should edit the result to match how your team actually builds, tests, reviews, and ships code.
CLI 中的 `/init` 斜杠命令是快速启动命令，用于在当前目录中脚手架一个初始的 `AGENTS.md`。这是一个很好的起点，但你应该根据团队实际构建、测试、审查和发布代码的方式来编辑结果。

You can create `AGENTS.md` files at different levels: a global `AGENTS.md` for personal defaults that sits in `~/.codex`, a repo-level file for shared standards, and more specific files in subdirectories for local rules. If there’s a more specific file closer to your current directory, that guidance wins.
你可以在不同层级创建 `AGENTS.md` 文件：坐落在 `~/.codex` 中的用于个人默认设置的全局 `AGENTS.md`，用于共享标准的仓库级文件，以及子目录中用于局部规则的更具体的文件。如果有一个更具体的文件更靠近你当前的目录，该指导优先。

Keep it practical. A short, accurate `AGENTS.md` is more useful than a long file full of vague rules. Start with the basics, then add new rules only after you notice repeated mistakes.
保持实用性。一份简短、准确的 `AGENTS.md` 比一份充满模糊规则的长文件更有用。从基础开始，只有在你注意到重复的错误后才添加新规则。

If `AGENTS.md` starts getting too large, keep the main file concise and reference task-specific markdown files for things like planning, code review, or architecture.
如果 `AGENTS.md` 开始变得太大，请保持主文件简洁，并引用特定于任务的 markdown 文件，例如用于计划、代码审查或架构的文件。

When Codex makes the same mistake twice, ask it for a retrospective and update `AGENTS.md`. Guidance stays practical and based on real friction.
当 Codex 犯了两次同样的错误时，要求它进行回顾并更新 `AGENTS.md`。指导保持实用，并基于真实的摩擦。

Configure Codex for consistency
-------------------------------
配置 Codex 以保持一致性

Configuration is one of the main ways to make Codex behave more consistently across sessions and surfaces. For example, you can set defaults for model choice, reasoning effort, sandbox mode, approval policy, profiles, and MCP setup.
配置是使 Codex 在不同会话和界面中表现更一致的主要方式之一。例如，你可以为模型选择、推理工作量、沙箱模式、审批策略、配置文件和 MCP 设置设定默认值。

A good starting pattern is:
一个好的起始模式是：

*   Keep personal defaults in `~/.codex/config.toml` (Settings → Configuration → Open config.toml from the Codex app)
*   将个人默认设置保存在 `~/.codex/config.toml` 中（从 Codex 应用中点击 设置 → 配置 → 打开 config.toml）
*   Keep repo-specific behavior in `.codex/config.toml`
*   将特定于仓库的行为保存在 `.codex/config.toml` 中
*   Use command-line overrides only for one-off situations (if you use the CLI)
*   仅在一次性情况下使用命令行覆盖（如果你使用 CLI）

[`config.toml`](https://developers.openai.com/codex/config-basic) is where you define durable preferences such as MCP servers, profiles, multi-agent setup, and experimental features. You can edit it directly or ask Codex to update it for you.
[`config.toml`](https://developers.openai.com/codex/config-basic) 是你定义持久偏好的地方，例如 MCP 服务器、配置文件、多智能体设置和实验性功能。你可以直接编辑它，或要求 Codex 为你更新。

Codex ships with operating level sandboxing and has two key knobs that you can control. Approval mode determines when Codex asks for your permission to run a command and sandbox mode determines if Codex can read or write in the directory and what files the agent can access.
Codex 附带操作系统的沙箱，并有两个你可以控制的关键旋钮。审批模式（Approval mode）决定了 Codex 何时请求你运行命令的许可，沙箱模式（sandbox mode）决定了 Codex 是否可以读取或写入目录以及智能体可以访问哪些文件。

If you’re new to coding agents, start with the default permissions. Keep approval and sandboxing tight by default, then loosen permissions only for trusted repos or specific workflows once the need is clear.
如果你是编程智能体的新手，请从默认权限开始。默认情况下保持审批和沙箱严格，然后在需求明确后，仅对受信任的仓库或特定工作流放宽权限。

Note that the CLI, IDE, and Codex app all share the same configuration layers. Learn more on the [sample configuration](https://developers.openai.com/codex/config-sample) page.
请注意，CLI、IDE 和 Codex 应用都共享相同的配置层。在 [示例配置](https://developers.openai.com/codex/config-sample) 页面了解更多信息。

Configure Codex for your real environment early. Many quality issues are really setup issues, like the wrong working directory, missing write access, wrong model defaults, or missing tools and connectors.
尽早为你的真实环境配置 Codex。许多质量问题实际上是设置问题，例如错误的工作目录、缺少写入权限、错误的模型默认值或缺少工具和连接器。

Improve reliability with testing and review
-------------------------------------------
通过测试和审查提高可靠性

Don’t stop at asking Codex to make a change. Ask it to create tests when needed, run the relevant checks, confirm the result, and review the work before you accept it.
不要仅仅要求 Codex 做出更改。要求它在需要时创建测试，运行相关检查，确认结果，并在你接受工作之前进行审查。

Codex can do this loop for you, but only if it knows what “good” looks like. That guidance can come from either the prompt or `AGENTS.md`.
Codex 可以为你执行这个循环，但前提是它知道“好”是什么样子的。这种指导可以来自提示或 `AGENTS.md`。

That can include:
这可以包括：

*   Writing or updating tests for the change
*   为更改编写或更新测试
*   Running the right test suites
*   运行正确的测试套件
*   Checking lint, formatting, or type checks
*   检查 lint、格式化或类型检查
*   Confirming the final behavior matches the request
*   确认最终行为与请求匹配
*   Reviewing the diff for bugs, regressions, or risky patterns
*   审查 diff 以发现 bug、回归或风险模式

Toggle the diff panel in the Codex app to directly [review changes](https://developers.openai.com/codex/app/review) locally. Click on a specific row to provide feedback that gets fed as context to the next Codex turn.
在 Codex 应用中切换 diff 面板以直接在本地 [审查更改](https://developers.openai.com/codex/app/review)。点击特定行以提供反馈，这些反馈将作为下一次 Codex 轮次的上下文。

A useful option here is the slash command `/review`, which gives you a few ways to review code:
这里一个有用的选项是斜杠命令 `/review`，它为你提供几种审查代码的方式：

*   Review against a base branch for PR-style review
*   针对基准分支进行 PR 风格的审查
*   Review uncommitted changes
*   审查未提交的更改
*   Review a commit
*   审查一个提交
*   Use custom review instructions
*   使用自定义审查指令

If you and your team have a `code_review.md` file and reference it from `AGENTS.md`, Codex can follow that guidance during review as well. This is a strong pattern for teams that want review behavior to stay consistent across repositories and contributors.
如果你和你的团队有一个 `code_review.md` 文件并在 `AGENTS.md` 中引用它，Codex 在审查期间也可以遵循该指导。这对于希望审查行为在不同仓库和贡献者之间保持一致的团队来说是一个强大的模式。

Codex shouldn’t just generate code. With the right instructions, it can also help **test it, check it, and review it**.
Codex 不应该仅仅生成代码。配合正确的指令，它还可以帮助 **测试、检查和审查** 代码。

If you use GitHub Cloud, you can set up Codex to run [code reviews for your PRs](https://developers.openai.com/codex/integrations/github). At OpenAI, Codex reviews 100% of PRs. You can enable automatic reviews or have Codex reactively review when you @Codex.
如果你使用 GitHub Cloud，你可以设置 Codex 为你的 [PR 运行代码审查](https://developers.openai.com/codex/integrations/github)。在 OpenAI，Codex 审查 100% 的 PR。你可以启用自动审查，或者在你 @Codex 时让 Codex 被动地进行审查。

Use MCPs for external context
-----------------------------
使用 MCP 获取外部上下文

Use MCPs when the context Codex needs lives outside the repo. It lets Codex connect to the tools and systems you already use, so you don’t have to keep copying and pasting live information into prompts.
当 Codex 需要的上下文存在于仓库之外时，请使用 MCP。它允许 Codex 连接到你已经使用的工具和系统，因此你无需不断地将实时信息复制并粘贴到提示中。

[Model Context Protocol](https://developers.openai.com/codex/mcp), or MCP, is an open standard for connecting Codex to external tools and systems.
[模型上下文协议](https://developers.openai.com/codex/mcp)（简称 MCP）是一个用于将 Codex 连接到外部工具和系统的开放标准。

Use MCP when:
在以下情况下使用 MCP：

*   The needed context lives outside the repo
*   所需的上下文存在于仓库之外
*   The data changes frequently
*   数据频繁变化
*   You want Codex to use a tool rather than rely on pasted instructions
*   你希望 Codex 使用工具，而不是依赖粘贴的指令
*   You need a repeatable integration across users or projects
*   你需要在不同用户或项目之间建立可重复的集成

Codex supports both STDIO and Streamable HTTP servers with OAuth.
Codex 支持带有 OAuth 的 STDIO 和流式 HTTP 服务器。

In the Codex App, head to Settings → MCP servers to see custom and recommended servers. Often, Codex can help you install the needed servers. All you need to do is ask. You can also use the `codex mcp add` command in the CLI to add your custom servers with a name, URL, and other details.
在 Codex 应用中，前往 设置 → MCP 服务器 查看自定义和推荐的服务器。通常情况下，Codex 可以帮助你安装所需的服务器。你所要做的就是开口。你还可以在 CLI 中使用 `codex mcp add` 命令，通过名称、URL 和其他详情添加你的自定义服务器。

Add tools only when they unlock a real workflow. Do not start by wiring in every tool you use. Start with one or two tools that clearly remove a manual loop you already do often, then expand from there.
仅在工具能解锁真实工作流时才添加它们。不要一开始就连接你使用的每一个工具。从一两个能明显消除你经常进行的繁琐手动循环的工具开始，然后以此为基础进行扩展。

Turn repeatable work into skills
--------------------------------
将重复性工作转化为技能

Once a workflow becomes repeatable, stop relying on long prompts or repeated back-and-forth. Use a [Skill](https://developers.openai.com/codex/skills) to package the instructions in a SKILL.md file, context, and supporting logic Codex should apply consistently. Skills work across the CLI, IDE extension, and Codex app.
一旦工作流变得可重复，就停止依赖长提示或重复的往复。使用 [技能（Skill）](https://developers.openai.com/codex/skills) 将指令打包在 SKILL.md 文件、上下文以及 Codex 应该一致应用的配套逻辑中。技能可以在 CLI、IDE 扩展和 Codex 应用中使用。

Keep each skill scoped to one job. Start with 2 to 3 concrete use cases, define clear inputs and outputs, and write the description so it says what the skill does and when to use it. Include the kinds of trigger phrases a user would actually say.
使每项技能专注于一项任务。从 2 到 3 个具体的用例开始，定义清晰的输入和输出，并编写描述，说明该技能的作用以及何时使用。包含用户实际会说的触发词。

Don’t try to cover every edge case up front. Start with one representative task, get it working well, then turn that workflow into a skill and improve from there. Include scripts or extra assets only when they improve reliability.
不要试图预先涵盖每一个边缘情况。从一个具有代表性的任务开始，让它良好运作，然后将该工作流转化为一项技能并在此基础上进行改进。仅在能够提高可靠性时才包含脚本或额外资产。

A good rule of thumb: if you keep reusing the same prompt or correcting the same workflow, it should probably become a skill.
一个好的经验法则：如果你不断重复使用相同的提示或纠正相同的工作流，它可能应该变成一项技能。

Skills are especially useful for recurring jobs like:
技能对于经常发生的任务特别有用，例如：

*   Log triage
*   日志分拣
*   Release note drafting
*   发布日志起草
*   PR review against a checklist
*   针对检查清单的 PR 审查
*   Migration planning
*   迁移计划
*   Telemetry or incident summaries
*   遥测或事件摘要
*   Standard debugging flows
*   标准调试流程

The `$skill-creator` skill is the best place to start to scaffold the first version of a skill and to use the `$skill-installer` skill to install it locally. One of the most important parts of a skill is the description. It should say what the skill does and when to use it.
`$skill-creator` 技能是开始脚手架第一个版本技能的最佳场所，并使用 `$skill-installer` 技能将其安装在本地。技能最重要的部分之一是描述。它应该说明该技能的作用以及何时使用。

Personal skills are stored in `$HOME/.agents/skills`, and shared team skills can be checked into `.agents/skills` inside a repository. This is especially helpful for onboarding new teammates.
个人技能存储在 `$HOME/.agents/skills` 中，共享的团队技能可以检入仓库内的 `.agents/skills` 中。这对新团队成员的入职特别有帮助。

Use automations for repeated work
---------------------------------
对重复性工作使用自动化

Once a workflow is stable, you can schedule Codex to run it in the background for you. In the Codex app, [automations](https://developers.openai.com/codex/app/automations) let you choose the project, prompt, cadence, and execution environment for a recurring task.
一旦工作流稳定，你就可以安排 Codex 为你在后台运行它。在 Codex 应用中，[自动化（automations）](https://developers.openai.com/codex/app/automations) 让你选择项目、提示、频率以及重复任务的执行环境。

Once a task becomes repetitive for you, you can create an automation in the Automations tab on the Codex app. You can choose which project it runs in, the prompt it runs (you can invoke skills), and the cadence it will run. You can also choose whether the automation runs in a dedicated git worktree or in your local environment. Learn more about [git worktrees](https://developers.openai.com/codex/app/worktrees).
一旦某项任务对你来说变得重复，你可以在 Codex 应用的“自动化”选项卡中创建一个自动化。你可以选择它在哪个项目中运行、它运行的提示（你可以调用技能）以及它运行的频率。你还可以选择自动化是在专用的 git 工作树中运行，还是在你的本地环境中运行。了解有关 [git worktrees](https://developers.openai.com/codex/app/worktrees) 的更多信息。

Good candidates include:
合适的候选任务包括：

*   Summarizing recent commits
*   总结最近的提交
*   Scanning for likely bugs
*   扫描潜在的 bug
*   Drafting release notes
*   起草发布日志
*   Checking CI failures
*   检查 CI 失败
*   Producing standup summaries
*   生成站会总结
*   Running repeatable analysis workflows on a schedule
*   按计划运行可重复的分析工作流

A useful rule is that skills define the method, automations define the schedule. If a workflow still needs a lot of steering, turn it into a skill first. Once it’s predictable, automation becomes a force multiplier.
一个有用的规则是：技能定义方法，自动化定义时间表。如果一个工作流仍然需要大量的引导，请先将其转化为技能。一旦它是可预测的，自动化就会成为力量倍增器。

Use automations for reflection and maintenance, not just execution. Review recent sessions, summarize repeated friction, and improve prompts, instructions, or workflow setup over time.
将自动化用于反思和维护，而不不仅仅是执行。审查最近的会话，总结重复的摩擦，并随着时间的推移改进提示、指令或工作流设置。

Organize long-running work with session controls
------------------------------------------------
通过会话控制组织长期工作

Codex sessions aren’t just chat history. They’re working threads that accumulate context, decisions, and actions over time, so managing them well has a big impact on quality.
Codex 会话不仅仅是聊天历史。它们是随时间累积上下文、决策和操作的工作线程，因此管理好它们对质量有很大影响。

The Codex app UI makes thread management easiest because you can pin threads and create worktrees. If you are using the CLI, these [slash commands](https://developers.openai.com/codex/cli/slash-commands) are especially useful:
Codex 应用界面使线程管理最简单，因为你可以固定线程并创建工作树。如果你使用的是 CLI，这些 [斜杠命令](https://developers.openai.com/codex/cli/slash-commands) 特别有用：

*   `/experimental` to toggle experimental features and add to your `config.toml`
*   `/experimental` 切换实验性功能并添加到你的 `config.toml`
*   `/resume` to resume a saved conversation
*   `/resume` 恢复保存的对话
*   `/fork` to create a new thread while preserving the original transcript
*   `/fork` 在保留原始转录的同时创建新线程
*   `/compact` when the thread is getting long and you want a summarized version of earlier context. Note that Codex does automatically compact conversations for you
*   `/compact` 当线程变长且你想要早期上下文的摘要版本时。请注意，Codex 会自动为你压缩对话
*   `/agent` when you are running parallel agents and want to switch between the active agent thread
*   `/agent` 当你运行并行智能体并希望在活动智能体线程之间切换时
*   `/theme` to choose a syntax highlighting theme
*   `/theme` 选择语法高亮主题
*   `/apps` to use ChatGPT apps directly in Codex
*   `/apps` 直接在 Codex 中使用 ChatGPT 应用
*   `/status` to inspect the current session state
*   `/status` 检查当前会话状态

Keep one thread per coherent unit of work. If the work is still part of the same problem, staying in the same thread is often better because it preserves the reasoning trail. Fork only when the work truly branches.
每个连贯的工作单元保持一个线程。如果工作仍然是同一个问题的一部分，留在同一个线程中通常更好，因为它保留了推理轨迹。只有在工作真正分支时才进行 Fork。

Use Codex’s [multi-agent](https://developers.openai.com/codex/concepts/multi-agents) workflows to offload bounded work from the main thread. Keep the main agent focused on the core problem, and use subagents for tasks like exploration, tests, or triage.
使用 Codex 的 [多智能体](https://developers.openai.com/codex/concepts/multi-agents) 工作流将有界工作从主线程卸载。让主智能体专注于核心问题，并使用子智能体执行探索、测试或分拣等任务。

Common mistakes
---------------
常见错误

A few common mistakes to avoid when first using Codex:
初次使用 Codex 时应避免的一些常见错误：

*   Overloading the prompt with durable rules instead of moving them into `AGENTS.md` or a skill
*   过度加载带有持久规则的提示，而不是将它们移动到 `AGENTS.md` 或技能中
*   Not letting the agent see its work by not giving details on how to best run build and test commands
*   不给智能体提供如何最好地运行构建和测试命令的细节，从而导致它无法看到自己的工作结果
*   Skipping planning on multi-step and complex tasks
*   在多步骤和复杂的任务中跳过计划
*   Giving Codex full permission to your computer before you understand the workflow
*   在你了解工作流之前就给 Codex 访问你电脑的完整权限
*   Running live threads on the same files without using git worktrees
*   在不使用 git 工作树的情况下，在相同文件上运行实时线程
*   Turning a recurring task into an automation before it’s reliable manually
*   在手动运行可靠之前，就将经常性任务转化为自动化
*   Treating Codex like something you have to watch step by step instead of using it in parallel with your own work
*   把 Codex 当作需要你一步步监视的东西，而不是与你自己的工作并行使用
*   Using one thread per project instead of one thread per task. This leads to bloated context and worse results over time
*   每个项目使用一个线程，而不是每个任务使用一个线程。随着时间的推移，这会导致上下文臃肿和结果变差
