# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2097946681715388593?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2097946676388663556`
- URL: https://x.com/mylifcc/status/2097946676388663556

Anthropic 最近发了一篇很值得看的《AI-Native SDLC Playbook》。
它讲的已经不是“怎么让 Claude Code 多写点代码”，而是一个更大的问题：
当写代码不再是瓶颈，整个软件开发流程要怎么重做？ 过去软件工程围绕“实现很慢”设计。现在 Build 被 Agent 压缩，新的堵点开始转移到需求、Plan、Review、测试、安全和部署。

![image](https://pbs.twimg.com/media/HR1AmjMaMAAJDid.jpg?name=orig)

---

### T2 @mylifcc (lifcc)

- ID: `2097946676816478394`
- URL: https://x.com/mylifcc/status/2097946676816478394

传统软件开发大概是：
需求
→ 设计
→ 开发
→ 测试
→ Review
→ 部署
→ 运维
过去最大的成本通常集中在“开发”。
所以 Jira、PRD、Code Review、Sprint、测试流程，全都围绕“工程师写代码很慢”这个事实设计。
现在这个前提正在消失。

---

### T3 @mylifcc (lifcc)

- ID: `2097946677156135156`
- URL: https://x.com/mylifcc/status/2097946677156135156

Claude Code 可能几小时就能做完以前几天的实现。
结果会出现一个很反直觉的现象：
代码变快了，团队却没有同比变快。
因为新的瓶颈跑到了两边：
需求不清楚
设计没有结构
Review 跟不上
安全审批排队
测试速度太慢
上线还依赖人工流程
AI 把 Build 加速了，其他环节开始堵车。

---

### T4 @mylifcc (lifcc)

- ID: `2097946677537849850`
- URL: https://x.com/mylifcc/status/2097946677537849850

Anthropic 给的核心方案是一条 Artifact Chain：
Idea → intent.md → spec.md → plan.md → Code + Tests → PR / Review → Deploy → Production Signal → 新的 intent.md。 
每个阶段都留下一个人和 Agent 都能读的产物，下一阶段直接接着用。开发上下文不再散在 Slack、Jira、会议和工程师脑子里，而是进入版本控制。

---

### T5 @mylifcc (lifcc)

- ID: `2097946677831479763`
- URL: https://x.com/mylifcc/status/2097946677831479763

以前很多开发上下文散落在：
Slack
会议
Jira
PR 评论
工程师脑子里
Agent 很难真正理解。
Anthropic 的思路是把这些隐性信息逐渐“编译”成 Git 里的 artifact。
于是：
Intent → Spec → Plan → Code
每一层都可以交给下一阶段继续消费。

---

### T6 @mylifcc (lifcc)

- ID: `2097946678125076528`
- URL: https://x.com/mylifcc/status/2097946678125076528

比如产品经理有一个想法，“给用户增加订单状态页面。”
以前可能先开会、写 PRD、拆 Jira。
现在可以先生成：
intent.md
写清：
用户是谁
要解决什么问题
期望结果是什么
有哪些约束
还有哪些未知问题
产品负责人做的事情，也开始从“从零写文档”变成 Review AI 生成的意图模型。

---

### T7 @mylifcc (lifcc)

- ID: `2097946678427054267`
- URL: https://x.com/mylifcc/status/2097946678427054267

到了工程阶段，Anthropic 甚至建议先别让 Agent 写代码。
先让 Claude Code 进入 Plan Mode。读取：
intent.md
spec.md
codebase
然后生成：
plan.md
里面提前写清：
改哪些文件
修改顺序
风险在哪里
怎么测试
完成标准是什么
工程师先审 Plan，再启动实现。

---

### T8 @mylifcc (lifcc)

- ID: `2097946678812893494`
- URL: https://x.com/mylifcc/status/2097946678812893494

这背后其实是一个非常重要的工程思想：

AI coding 的质量，很大程度取决于执行前有多少结构。

很多团队现在的做法还是：

一句 prompt
→ Agent 开始疯狂改代码
→ 最后人类检查残局
Anthropic 这套流程反过来：
Intent
→ Spec
→ Plan
→ Execution

Agent 自由度依然很高，但自由发生在一个被约束过的空间里。

---

### T9 @mylifcc (lifcc)

- ID: `2097946679110717775`
- URL: https://x.com/mylifcc/status/2097946679110717775

另外一个值得注意的地方，是 Anthropic 把：
CLAUDE.md
Skills
Hooks
分成了三个不同层级。
我更喜欢这样理解：
CLAUDE.md = Context
告诉 Agent：
这个 repo 怎么运行、架构是什么、测试命令是什么。

---

### T10 @mylifcc (lifcc)

- ID: `2097946679337193714`
- URL: https://x.com/mylifcc/status/2097946679337193714

Skills = Organization Knowledge
例如：
Security Skill
UX Skill
Compliance Skill
Brand Skill
以前公司的知识是：
“去读一下内部 Wiki。”
现在它开始变成：
Agent 在执行任务时可以直接加载的能力模块。
这一步很重要。
因为企业知识开始从“文档”变成“运行时输入”。

---

### T11 @mylifcc (lifcc)

- ID: `2097946679601414378`
- URL: https://x.com/mylifcc/status/2097946679601414378

再往下一层是：
Hooks = Enforcement
有些规则不能指望模型“记得遵守”。
比如：
不能直接推生产
必须跑某个安全检查
特定目录禁止修改
某些操作必须人工批准
这些规则直接写成 deterministic gate。
模型负责推理。
系统负责约束。

---

### T12 @mylifcc (lifcc)

- ID: `2097946679832162797`
- URL: https://x.com/mylifcc/status/2097946679832162797

文章里还有一个我觉得很多人会忽略的变化：
以后 CI 测试的可能不只有代码。
还要测试：
CLAUDE.md
Skills
Hooks
Agent behavior
比如拿过去 50 个真实工程任务做 eval。
改了一版 Skill 后：
之前成功率 94%
现在掉到 81%
那这次 Skill 修改本身就应该被 CI 拦下来。

---

### T13 @mylifcc (lifcc)

- ID: `2097946680180330684`
- URL: https://x.com/mylifcc/status/2097946680180330684

这意味着一个新的工程对象正在出现：
Agent Configuration。
Prompt
Skill
Tool
Context
Hook
Permission
它们开始越来越像代码：
需要版本控制
需要测试
需要 regression
需要 rollout
需要 rollback
“Prompt engineering”这个词可能会越来越不够用了。

---

### T14 @mylifcc (lifcc)

- ID: `2097946680482234766`
- URL: https://x.com/mylifcc/status/2097946680482234766

工程师本身的工作方式也会变化。
以前：
Engineer
→ 写代码
未来可能更像：
Engineer
→ 写 Plan
→ 启动多个 Agent
→ 分配 worktree
→ verifier 检查
→ reviewer 审核
→ 人类做关键判断

一个工程师同时管理 2–3 条 execution stream，可能会变得越来越常见。

---

### T15 @mylifcc (lifcc)

- ID: `2097946680847147475`
- URL: https://x.com/mylifcc/status/2097946680847147475

所以未来衡量工程生产力的指标，也可能发生变化。
以前看：
一个工程师写多少代码。
以后更可能看：
一个工程师能稳定控制多少 Agent execution。
重点会逐渐从：
typing speed
转向：
task decomposition
context design
verification
risk control
system steering

---

### T16 @mylifcc (lifcc)

- ID: `2097946681170116944`
- URL: https://x.com/mylifcc/status/2097946681170116944

这篇文章最有意思的地方，其实在 Maintain。

线上出现异常：

5xx ↑

传统流程：

报警
→ 工程师排查
→ 建 ticket
→ 修复
→ Review
→ Deploy
AI-native：
Monitoring
→ Agent diagnose
→ 新 intent
→ spec
→ plan
→ fix
→ test
→ PR
生产环境开始直接成为下一轮开发循环的输入。

---

### T17 @mylifcc (lifcc)

- ID: `2097946681442713666`
- URL: https://x.com/mylifcc/status/2097946681442713666

所以 Anthropic 描述的最终形态已经很清楚：

软件开发会从一条人驱动的流水线，逐渐变成一个Agent 可以持续执行、人类在关键节点做判断的闭环系统。

而代码生成，只是这个闭环里的一个节点。

---

### T18 @mylifcc (lifcc)

- ID: `2097946681715388593`
- URL: https://x.com/mylifcc/status/2097946681715388593

我觉得这篇文章真正值得记住的一句话是：

AI Coding 的下一阶段，竞争的重点会从“谁写代码更快”，转向“谁能把 Intent → Spec → Plan → Code → Review → Deploy → Feedback 真正闭环”。

模型能力会越来越接近。

真正拉开团队差距的，可能是 Harness、Context、Policy、Evals 和整个 SDLC 的设计。
