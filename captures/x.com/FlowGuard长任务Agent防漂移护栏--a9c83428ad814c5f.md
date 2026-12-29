# Summary

长任务Agent易因上下文漂移和范围扩大而失控。本文介绍Spellbook新增的FlowGuard防漂移护栏，核心为“不信任旧状态，以新鲜证据为准”。通过状态验证、检查点循环、结构化交接及证据门禁，强制Agent启动前明确目标，执行中实时快照验证，完成时提供当前会话测试结果。适用于多步重构、自主修复等复杂场景，有效避免任务黑箱化，提升编排可靠性。

Source: https://x.com/mylifcc/status/2067984368568807601?s=12


---

# @mylifcc
**lifcc**

长任务 agent 做着做着就容易失控：

context 慢慢漂移
前面做的决定后面忘了
scope 越来越大
最后产出和最初目标完全不一样

今天想聊聊我最近在 Spellbook 里加的 FlowGuard —— 给长任务 agent 装上的「防漂移护栏」。

![image](https://pbs.twimg.com/media/HLL0cTQWEAAPvsY.jpg?name=orig)

---

FlowGuard 的核心设计理念就一句话：
不相信任何旧状态，必须用新鲜证据说话。
它把长任务的生命周期收紧成几个关键环节：

State Verification（状态验证）
Checkpoint + Bounded Loop（检查点 + 有界循环）
Structured Handoff（结构化交接）
Fresh Evidence Gate（新鲜证据门禁）

---

具体怎么做到的：

启动前必须做 Preflight明确 route（execute_direct / plan_first / clarify_first）、目标、约束、done-when 条件。
每一步都要验证当前真实状态不是靠之前的 summary，而是跑 workflow_state_snapshot.sh，检查 repo、git、文件、runtime 的实时状态。
执行过程带检查点和停止条件设定好「什么情况下必须停下来重新评估」，避免一头扎进错误方向。
完成必须出示新鲜证据不能自说「我做完了」，必须用当前 session 的真实验证结果（比如 cargo test / pytest 通过）来证明。

---

典型适用场景：

多步重构（跨几十个文件、多个模块）
自主循环修复（让 agent 自己找 bug、修、验证）
跨 session 恢复（昨天做到一半，今天继续）
大型 PR 准备 + 多代理协作
任何「目标模糊 + 步骤多 + 风险高」的任务

简单说：只要任务超过 10-15 步，或者涉及状态变化，就该考虑上 FlowGuard。

---

FlowGuard 目前已经放在 Spellbook 里了（和 VibeGuard、Threads、Fixflow 等技能在一起）。
想做可靠的 agent orchestration、不想让长任务变成黑箱的人，特别推荐试试。
安装后在 Claude Code / Codex 里直接调用即可。

---

链接：
https://github.com/majiayu000/spellbook/tree/main/skills/flowguard
