# Summary

本文深度解析Claude Code源码，揭示五大核心机制：SKILL.md实含15+隐藏字段，是可执行模块配置；权限系统内置两阶段ML分类器，随使用频率动态调整信任度；采用沙盒边界审批避免用户疲劳；上下文压缩为五层分级管线，原始记录追加存储；暴露27种Hook事件覆盖Agent全生命周期。文章强调其工程实践价值，建议开发者精读以优化使用体验。


---

# @yibie
**yibie** | Tue May 12 00:30:23 +0000 2026

Claude Code 源码级拆解：SKILL.md 有 15+ 个隐藏字段

---

有人把 Claude Code 的 TypeScript 源码翻了个底朝天，发了篇论文。我读了原文，发现几个细节远比「主循环是 while-loop」有意思。

1. SKILL.md 不只是 Markdown，它有 15+ 个解析字段

我们以为 SKILL.md 就是个文本文件，Agent 读一读就完了。实际上 Claude Code 的 `parseSkillFrontmatterFields()` 函数会解析至少 15 个字段：

- display name、description（基础）
- allowed tools —— 可以给 Skill 授权额外的工具
- argument hints —— 参数提示
- model overrides —— 可以指定用哪个模型
- execution context —— 设为 'fork' 就是隔离执行

这意味着一个 SKILL.md 不只是「知识注入」，它是一个**可执行的模块配置**。你可以在里面声明「这个 Skill 需要访问 GitHub API」、「用 Sonnet 跑更快」、「fork 出去独立执行」。

我之前从来没用到这些字段。大部分人可能也没用到。

2. 权限系统里藏了一个 ML 模型

Claude Code 的权限不是简单的白名单。源码里有个 `yoloClassifier.ts`——一个**两阶段的 ML 分类器**：

- 第一阶段：快速过滤（fast-filter）
- 第二阶段：Chain-of-Thought 评估

也就是说，当 Claude Code 问你「可以执行吗」的时候，背后是一个推理模型在实时判断这个操作的风险。不是规则匹配，是推理。

而且论文引了一组纵向数据：用户使用 50 个 session 以内，自动批准率约 20%；超过 500 个 session 后，上升到 40% 以上。换句话说，Claude Code 在你用得越多之后，越「信任」你的环境——或者换个角度，你越用越知道它的判断靠谱，就更少手动干预。

3. 沙盒思路：画边界，而不是逐条审批

论文把 Claude Code 的安全策略和传统做法做了一个对比，很有意思。

传统做法：每个操作都弹窗让你审批。问题是用户在习惯了之后就不再认真看了——「疲劳审批」让安全形同虚设。

Claude Code 的做法：**画一个圈**（sandboxing + auto-mode classifier），圈内 Agent 自由行动，圈外才需要审批。它不是让你审批每一个操作，而是让你定义「什么范围我可以信任你」。

这和 Apple 的 App Sandbox 一个思路——不是盯着每个 API 调用，而是定义 capability 边界。

4. 上下文压缩不是「删旧的」，是五层管线

论文拆出了五层压缩的具体机制：

- 不是简单的 truncation（截断旧消息）
- 而是 graduated pipeline（分级管线）：摘要 → 去重 → 保留 → 精简 → append-only 存储

关键是最后这个 **append-only**。Claude Code 的会话存储是追加式的——永远不会覆盖旧数据。这意味着你可以回到任何一个时间点，看到当时 Agent 的完整状态。压缩只是减少了当前上下文窗口的 token，但原始记录永不丢失。

5. 27 种 Hook 事件，不只是 file save

Hook 系统的覆盖面远超我预期。不只是「保存文件时触发」，而是 27 种事件类型：

- 文件变化（CwdChanged, FileChanged）
- 工作区事件（WorktreeCreate, WorktreeRemove）
- 权限决策事件
- 上下文注入事件
- MCP 结果转换事件
- 重试控制事件

其中 15 种有专门的输出 schema。本质上 Claude Code 把整个 Agent 生命周期的事件都暴露出来了，你可以 hook 进任何一个环节。

---

这篇论文没有提出什么新理论。它就是老老实实地把源码翻了一遍，告诉你一个真正的生产级 Agent 系统是怎么搭的。但正因为没有理论——全是工程——所以特别值得看。

如果你想更好地用 Claude Code，花一小时读一遍比看十篇「AI 趋势预测」有用。

https://arxiv.org/abs/2604.14228

#ClaudeCode #AgentArchitecture #SKILL #AI

![image](https://pbs.twimg.com/media/HIFCfWfbcAAB_n5.jpg?name=orig)
![image](https://pbs.twimg.com/media/HIFCiVRagAAduU6.jpg?name=orig)
![image](https://pbs.twimg.com/media/HIFCkSmasAAnRdu.png?name=orig)
![image](https://pbs.twimg.com/media/HIFClIdbUAA8-QX.jpg?name=orig)