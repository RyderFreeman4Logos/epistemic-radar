# How Agents Manage Other Agents: Four Subagents Patterns in 2026

Source: https://x.com/_philschmid/status/2051674663965606052?s=12
Author: @_philschmid

---

Last year I covered why isolating tasks into focused agents improves reliability. Since then, better planning and tool use have unlocked patterns previously too fragile: persistent worker pools and direct inter-agent messaging.

Here are four patterns, ordered by main agent control over the subagent lifecycle.

## 1. Inline Tool: Subagent as a Function Call

The main agent calls a tool (e.g., call_agent) that spawns a subagent and returns the result. To the caller, it's just another tool like read_file. The subagent runs in its own context, and the main agent never manages its lifecycle.

This pattern supports both modes:

- Sync: The tool blocks until the subagent finishes, returning the result directly.
- Async: The tool returns an ID immediately. The result is injected as a notification later, letting the main agent continue work.
In sync, the tool response contains the result. In async, the tool response contains an ID, and the result arrives later as an injected user message.

When to use this: Self-contained work. Research lookups, code reviews, file analysis, test generation. Most subagent use cases start and stay here.

Limitations: Works with any model that supports tool use, including smaller and cheaper ones. Results arrive as a single tool response (sync) or as an injected notification message (async). No way to send follow-up instructions, check progress, or cancel early. If the subagent misunderstands the task, you find out when the result comes back.

## 2. Fan-Out: Spawn Agents and Wait for Results

Spawning and collecting are separate. spawn_agent returns an ID immediately, `wait_agent` blocks until results are ready. This lets the model interleave tasks or spawn multiple agents before waiting.

Two tools: `spawn_agent` dispatches work and returns immediately with an ID. `wait_agent` blocks until one or more agents finish. The model controls sequencing. It can spawn agents and call wait_agent immediately (effectively synchronous), or interleave its own work first:

The model decides the interleaving. It can spawn multiple agents, perform other tool calls, and then use `wait_agent` as a global mailbox to collect all available results.

When to use this: Multiple independent tasks that can run concurrently. The main agent does not need intermediate results from one subagent to start another.

Limitations: The model needs to correctly decide when to wait. A model that calls wait_agent immediately after every spawn gets no benefit over Pattern 1. The value depends on the model's ability to interleave its own work between spawn and wait. Results are collected in batch via wait_agent, which returns all completed agent outputs since the last call. Still fire-and-forget: no way to send follow-up instructions or course-correct mid-task to subagents.

## 3. Agent Pool: Persistent Agents with Messaging

The main agent manages long-lived, stateful subagents via messaging. This supports multi-step coordination where the main agent routes information between specialists who retain their conversation history.

Tools: `spawn_agent`, `send_message`, `wait_agent`, `list_agents`, `kill_agent`.

Unlike Pattern 2, agents here are stateful and interactive. The main agent sends a message, gets a response, and sends another message to the same agent. The agent retains its full conversation history. This supports multi-step workflows where the main agent coordinates between specialists.

The model controls whether it works with one agent at a time (sequential) or messages multiple agents between waits (parallel). It can send to the researcher and writer simultaneously, or wait for the researcher first:

The model controls the orchestration flow. Results arrive incrementally per message via wait_agent, allowing the main agent to adapt its instructions based on intermediate outputs.

When to use this: Multi-step workflows where agents need to collaborate. The main agent routes information between specialists.

Limitations: The main agent must track multiple agent states, decide when to send follow-ups vs wait, and route information correctly. Smaller models lose track of which agent has which context, or forget to call kill_agent when done. Frontier models might handle 2-4 agents okayish.

## 4. Teams: Agents Talk to Each Other

Agents coordinate directly using cross-agent messaging or shared mailboxes. The main agent sets up the team and steps back, only waiting for the final report or periodically checking status.

The tool surface includes cross-agent addressing. Each agent gets send_message in its own tool set and can address other agents by name or path.

From the main agent's perspective, the conversation is short. It sets up the team, kicks off the planner, and waits for the final report. The model can choose to wait silently, or periodically check in using list_agents:

Inter-agent collaboration happens entirely within the subagents' contexts. The main agent only sees what is explicitly reported back. Addressing can use hierarchical paths, mailboxes, or IPC.

When to use this: Large tasks where the coordination logic exceeds what a single agent can manage step-by-step.

Limitations: Every agent in the team needs frontier-class model capabilities, not just the main agent. Each team member must independently decide when to message teammates, what to include, and when to report back. Models can message the wrong agent, forget to report completion, or get stuck in loops. Beyond model capability, there are infrastructure challenges: cycle detection (A waits on B, B waits on A), conflict resolution (two agents edit the same file), and shutdown coordination. Debugging is hard because message chains between agents are difficult to trace and failures cascade.

## Choosing a Pattern

Pattern Tools Main Agent Role Agent Lifetime     Inline Tool call_agent Caller Single task   Fan-Out spawn_agent, wait_agent Dispatcher Single task   Agent Pool spawn, send, wait, list, kill Coordinator Multi-turn   Teams All above + cross-agent send_message Supervisor Persistent

Start with Pattern 1; most tasks don't need complex orchestration. Move up only as needed for parallel work (2), multi-step collaboration (3), or complex team coordination (4).

Higher patterns demand more capable models. Pattern 1 works broadly. Pattern 2 requires reasoning about wait times. Pattern 3 needs multi-turn state tracking. Pattern 4 requires frontier models for all participants.

Originally published at: https://www.philschmid.de/subagent-patterns-2026

