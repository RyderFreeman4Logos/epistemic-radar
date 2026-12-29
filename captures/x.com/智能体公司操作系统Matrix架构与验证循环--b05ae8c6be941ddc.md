# Summary

本文探讨如何构建“智能体公司操作系统”Matrix。作者指出，依赖单一巨型智能体缺乏问责制，真正的自主性需结构化架构：工作区大脑提供共享上下文，运行时协调部门与智能体，窄范围分工减少偏差，记忆与验证循环确保进度。通过隔离工作区与模式复用，小团队可高效管理复杂业务。真正的自我进化源于组织层面的结构化迭代与验证，而非单一模型的盲目扩展。

Source: https://x.com/dereknee/status/2070065136442933407?s=12


---

# @DerekNee
**Derek Nee**

everyone is talking about agent loops, harnesses, and self-evolving agents.

but almost no one is talking about the actual hard part:

you cannot run a company on one giant agent with every tool, every file, and no accountability. that's not autonomy. that's a fog machine.

here's how we're building an agent company OS inside Matrix.

—

the stack:

Workspace Brain
→ Matrix Runtime Orchestrator
→ Department Verticals
→ Department Lead Agents
→ Worker Agent Pool
→ Proof / Check-in Loop

Matrix is not a chatbot. it's an operating system for autonomous work.

—

the workspace brain is the company boundary.

it gets loaded with the things a real company actually runs on:

→ product docs
→ codebase context
→ chats, files, goals
→ operating rules
→ prior runs + examples of good work
→ approvals, memory, skills

this isn't "context." it's the shared operating layer. it knows what the company knows, what it's trying to do, who owns what, what good looks like, and what must be proven before work counts as done.

—

on top sits the Matrix Runtime. it coordinates wake, cron, department messages, OKR state, permissions, worker dispatch, proof ledger, memory updates.

under the runtime, work is organized into departments.

a department is not a chat thread. it's a long-running agent with identity, memory, skills, goals, history, tool boundaries, taste, and accountability.

Founder Strategy. Product Engineering. Growth. Ops. Research.

each one has a lead agent that decides what happens, reads the relevant Memory Skill, breaks work into scoped tasks, and picks the right execution seat.

—

sometimes that seat is a native Matrix worker.
sometimes Codex.
sometimes Claude Code.
sometimes a browser / computer automation worker.

the point is not "one model does everything." the point is:

→ the right agent
→ with the right context
→ inside the right boundary
→ using the right tools
→ with a clear definition of done

—

this is why scoped workers matter.

a "do everything" agent is too vague. but:

→ a release worker with repo context, tests, and approval gates → very good
→ a Codex worker scoped to one patch and one validation path → very good
→ a Claude Code worker doing deep repo analysis → very good
→ a browser worker with a specific flow and proof requirement → very good

narrow scope reduces drift. Memory Skill keeps narrow agents from going blind. proof prevents fast output from pretending to be progress.

—

that is the loop:

Workspace Brain → Department Lead → Worker → Artifact → Proof → Check-in → Memory Skill update

every cycle, the company gets smarter. that's the real self-evolution. not a single agent rewriting its own prompt in a void — but a whole org compounding through proof.

—

each workspace is an isolated agent company. its own brain, departments, memory, workers, proof ledger.

workspaces can talk when needed. but context should not bleed by default.

isolation is not a limitation. it's what makes the system usable.

—

once a department pattern works, you fork the pattern — not the raw context. you still customize memory, examples, approval gates, tools, voice, definition of done.

but you're not starting from zero. you might already have 70% of the OS for that kind of work.

—

what this actually changes:

a small team of strong operators can now run surfaces that used to require entire departments.

but only if the agents are actually good. and good agents don't come from connecting more tools. they come from source material, taste, iteration, narrow scope, workflow design, proof, memory, and human judgment.

vague agents just create vague output faster.

Matrix is our attempt to build the opposite:

an agent company OS where autonomous work has structure, memory, ownership, and proof.

the loop is the product.

![image](https://pbs.twimg.com/media/HLpXnLGbkAAg2sM.jpg?name=orig)
