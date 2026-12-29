# The Anatomy of an Agent Harness
# 智能体“外束”的解剖学

Source: https://x.com/vtrivedy10/status/2031408954517971368
Author: Viv (@vtrivedy10)

**TLDR: Agent = Model + Harness.** Harness engineering is how we build systems around models to turn them into work engines. The model contains the intelligence and the harness makes that intelligence useful. We define what a harness is and derive the core components today's and tomorrow's agents need.
**太长不看版：智能体（Agent）= 模型（Model）+ 外束（Harness）。** 外束工程（Harness engineering）是指我们如何围绕模型构建系统，将其转化为工作引擎。模型包含智能，而外束让这种智能变得有用。我们将定义什么是外束，并推导出当今和未来智能体所需的核心组件。

### Agent = Model + Harness
### 智能体 = 模型 + 外束

If you're not the model, you're the harness.
如果你不是模型，那你就是外束。

A harness is every piece of code, configuration, and execution logic that isn't the model itself. A raw model is not an agent. But it becomes one when a harness gives it things like state, tool execution, feedback loops, and enforceable constraints.
外束是指除了模型本身之外的每一段代码、配置和执行逻辑。一个原始模型并不能称为智能体。但当外束赋予它状态、工具执行、反馈循环和可强制执行的约束时，它就成了一个智能体。

Concretely, a harness includes things like:
具体而言，外束包括以下内容：
*   System Prompts (系统提示词)
*   Tools, Skills, MCPs + and their descriptions (工具、技能、MCP 及其描述)
*   Bundled Infrastructure (filesystem, sandbox, browser) (捆绑的基础设施：文件系统、沙盒、浏览器)
*   Orchestration Logic (subagent spawning, handoffs, model routing) (编排逻辑：子智能体生成、交接、模型路由)
*   Hooks/Middleware for deterministic execution (compaction, continuation, lint checks) (用于确定性执行的钩子/中间件：压缩、延续、代码检查)

There are many messy ways to split the boundaries of an agent system between the model and the harness. But in my opinion, this is the cleanest definition because it forces us to think about designing systems around model intelligence.
有很多混乱的方式来划分智能体系统中模型和外束的边界。但在我看来，这是最清晰的定义，因为它迫使我们思考如何围绕模型智能来设计系统。

### Harness Engineering / 外束工程

There are things we want an agent to do that a model cannot do out of the box. This is where a harness comes in.
我们希望智能体做一些模型开箱即无法做到的事情。这就是外束发挥作用的地方。

Models (mostly) take in data like text, images, audio, video and they output text. That's it. Out of the box they cannot:
模型（大多数情况下）接收文本、图像、音频、视频等数据，并输出文本。仅此而已。它们开箱无法做到：
*   Maintain durable state across interactions (跨交互维护持久状态)
*   Execute code (执行代码)
*   Access realtime knowledge (获取实时知识)
*   Setup environments and install packages to complete work (设置环境并安装包以完成工作)

These are all harness level features. The structure of LLMs requires some sort of machinery that wraps them to do useful work.
这些都是外束层面的功能。大语言模型（LLM）的结构需要某种机制将它们包裹起来才能完成有用的工作。

Harness Engineering helps humans inject useful priors to guide agent behavior. And as models have gotten more capable, harnesses have been used to surgically extend and correct models to complete previously impossible tasks.
外束工程帮助人类注入有用的先验知识来引导智能体行为。随着模型变得越来越强大，外束被用来精准地扩展和纠正模型，以完成以前不可能完成的任务。

### 1. Filesystem as the Core Primitive / 作为核心原语的文件系统

We want agents to have durable storage to interface with real data, offload information that doesn't fit in context, and persist work across sessions.
我们希望智能体拥有持久存储，以便与真实数据交互，卸载无法放入上下文的信息，并跨会话持久化工作。

Harnesses ship with filesystem abstractions and tools for fs-ops.
外束附带了文件系统抽象和用于文件系统操作的工具。
*   Agents get a workspace to read data, code, and documentation. (智能体获得一个工作区来读取数据、代码和文档。)
*   Work can be incrementally added and offloaded instead of holding everything in context. (工作可以增量添加和卸载，而不是把所有东西都保留在上下文中。)
*   The filesystem is a natural collaboration surface. Multiple agents and humans can coordinate through shared files. (文件系统是一个天然的协作界面。多个智能体和人类可以通过共享文件进行协调。)

### 2. Code Execution (Bash) / 代码执行

We want agents to autonomously solve problems without humans needing to pre-design every tool.
我们希望智能体自主解决问题，而不需要人类预先设计每一个工具。

Harnesses ship with a bash tool so models can solve problems autonomously by writing & executing code.
外束附带了 bash 工具，因此模型可以通过编写和执行代码自主解决问题。
Bash + code exec is a big step towards giving models a computer and letting them figure out the rest autonomously.
Bash + 代码执行是迈向“给模型一台电脑，让它们自主搞定剩下的一切”的一大步。

### 3. Sandboxes and Environments / 沙盒与环境

Agents need an environment with the right defaults so they can safely act, observe results, and make progress.
智能体需要一个具有正确默认设置的环境，以便它们可以安全地采取行动、观察结果并取得进展。

Sandboxes give agents safe operating environments. Running agent-generated code locally is risky. Sandboxes create secure, isolated execution of code.
沙盒为智能体提供安全的操作环境。在本地运行智能体生成的代码是有风险的。沙盒创造了安全、隔离的代码执行环境。

### 4. Memory and Context Compaction / 记忆与上下文压缩

Agent performance shouldn’t degrade over the course of work.
智能体的性能不应该在工作过程中下降。

Harnesses today are largely delivery mechanisms for good context engineering.
如今的外束在很大程度上是提供优秀上下文工程的交付机制。

*   **Compaction (压缩)**: intelligently offloads and summarizes the existing context window so the agent can continue working. (智能地卸载和总结现有的上下文窗口，以便智能体继续工作。)
*   **Tool call offloading (工具调用卸载)**: helps reduce the impact of large tool outputs that can noisily clutter the context window. (帮助减少可能在上下文窗口中产生噪音的大型工具输出的影响。)
*   **Skills (技能)**: solve this via progressive disclosure instead of loading all tools at start. (通过渐进式披露解决这个问题，而不是在启动时加载所有工具。)

### Conclusion / 总结

As models get more capable, some of what lives in the harness today will get absorbed into the model. But just as prompt engineering continues to be valuable today, it’s likely that harness engineering will continue to be useful for building good agents.
随着模型能力的增强，今天存在于外束中的一些功能将被模型吸收。但就像提示词工程（Prompt engineering）今天仍然有价值一样，外束工程在构建优秀的智能体方面也可能继续发挥作用。

The model contains the intelligence and the harness is the system that makes that intelligence useful.
模型包含智能，而外束是让这种智能发挥作用的系统。
