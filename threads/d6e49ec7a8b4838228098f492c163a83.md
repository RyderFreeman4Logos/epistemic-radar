# Tweet by Zhongxing_Sun

Source: https://x.com/zhongxing_sun/status/2036508216289534214?s=12
Author: @Zhongxing_Sun

---

Agent 编排本质上是组织设计问题——决定什么 agent 能看到什么、能做什么、怎么协作，和定义员工的职责范围与信息权限是同构的。 这意味着管理学的某些原则不只是"可借鉴"的启发，而可能是信息处理的普遍规律。

但这里存在一个真实的张力：在信息流通层面，agent 不需要层级制度（因为信息不对称——人类层级的根本原因——不适用于 AI）；在责任归属层面，agent 仍然需要层级。 出了问题谁负责？这个问题不会因为信息透明而消失。OpenClaw 的 master agent + sub-agent 架构正是这种折中的体现——信息可以在 agent 间自由流动，但权限和责任是分层的。

Andrej Karpathy 最近说"Coding Is Now a Skill Issue"——但 agent 编排也是。 会不会用 agent，和能不能编排好 agent，是两件事。前者是 vibe coding 的延续；后者需要理解系统设计、错误隔离、权限边界、回滚策略——这些都是工程能力，不是对话能力。经验丰富的 Claude Code 用户同时给 AI 更多自主权和更频繁的干预——这不是矛盾，是监督策略的成熟。

"Agent 不再需要 human in the loop"这个说法需要严格限定条件。 在可验证反馈密集的封闭域（coding、数学、棋类）里，去掉 human in the loop 是合理的，因为 agent 可以通过测试/编译/对弈自我验证。在开放域（商业决策、招聘筛选、客户沟通）里，去掉 human in the loop 的前提是有足够强的 Delegation Contract 和 Action Receipt——事前约束足够严密，事后审计足够完整。没有这两层就去掉人类，结果就是 Matplotlib 事件的放大版。