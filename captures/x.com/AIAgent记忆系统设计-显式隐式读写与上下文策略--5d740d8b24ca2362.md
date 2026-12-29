# Summary

本文深度解析AI Agent记忆系统设计。核心在于Token预算与延迟的权衡，涵盖显式与隐式读写四种组合策略。强调画像应“推”而非“拉”，结合静态与动态Profile优化上下文。针对不同场景提供最优记忆组合方案。Supermemory通过模块化架构支持灵活搭配，为构建生产级Agent提供系统化设计指南。

Source: https://x.com/mylifcc/status/2070504256462074235?s=12


---

# @mylifcc
**lifcc**

AI Agent 记忆系统设计天花板级解析！
Supermemory 创始人 @DhravyaShah 最新长文《Memory on the harness level》出炉，系统拆解了 Agent 在 harness 层（上下文编排层）处理记忆的所有方式、trade-off 和真实场景最佳实践。
文章超干货，还有 interactive demo + audio 可听！

![image](https://pbs.twimg.com/media/HLvoMncbkAEYOwE.jpg?name=orig)

---

核心洞见：记忆的本质是 Token Budget 与 Latency 的永恒权衡
所有记忆最终都要塞进有限的 Context Window，和 system prompt、tools、history 抢 token。
没有「最好」的记忆系统，只有「最适合你场景」的组合策略。 Explicit（显式） vs Implicit（隐式） × Write vs Read → 4 种组合，效果天差地别。

---

存储侧（Remembering / Write）两种策略
Explicit（显式工具调用）

Agent 主动调用 remember() tool 写事实
优点：简单、无需额外模型、便宜
缺点：占用 hot path latency、模型常抗拒写操作、知识碎片化、token 浪费在主流程

适合 coding / research agent（长循环、高质量需求）

---

Implicit（隐式 / 观察者）

后台 Observer（Dreaming Job）监听完整 transcript，自动 consolidate、解决矛盾、更新事实
优点：完全不阻塞 hot path、知识更连贯新鲜、无 tool 干扰
缺点：额外 inference 成本、最终一致性

适合 personal assistant / voice agent（低延迟、类人体验）

---

召回侧（Recall / Read）两种策略
Explicit（Agentic）
Model 自己决定何时 query、支持迭代 chaining 查找 → 质量最高，但多轮延迟
Implicit（Harness-driven）
Harness 根据当前消息预检索 + 提前注入 context → 极速、一跳完成、可预测
演示效果：同样一句 “hi”，Explicit 可能空着，Implicit 已带个性化 profile。

---

最重要升级：Profile（画像）要 Push，不要 Pull
不要简单 push 最近 N 条记忆！ Recent ≠ Important，还会丢掉「永远为真」的事实（名字、职业、核心偏好）。
正确做法：
Static Profile：永远注入的核心事实

Dynamic Profile：最近相关、自动更新
好处：小（省 token）、fresh、可 prompt cache、能处理模糊 query（如根据「CEO who codes all day」直接推荐显示器）。

---

不同场景的最优组合（Latency vs Quality 图）

个人助理 / Voice Agent：Implicit Write + Implicit Recall + Pushed Profile（低延迟优先）
Coding / Research Agent：Explicit + Explicit + Filesystem tools（质量优先）
客服 / Support：Pushed Profile + recent tickets + Implicit retrieval
Throwaway 脚本：直接无记忆

没有银弹，mix & match 才是王道！

---

Supermemory 的实践（为什么他们能支持所有策略）
把所有策略做成可自由组合的模块：

Self-managing static/dynamic profiles + buckets
Dynamic Dreaming 后台连接知识点
SMFS Agentic Filesystem（检索成本降 55%+、更准确）
自动 Forgetting（衰减陈旧事实）
Context Cloud（极致便宜的基础设施）

开发者不用重复造轮子，专注业务即可。

---

总结 + 行动号召
这篇文章把 Agent Memory 从「markdown 文件 + vector store」的朴素认知，升级到 harness 层的系统性设计思考。 读完后对构建 production-grade Agent 信心直接拉满！
强烈推荐所有做 AI Agent、Context Engineering、RAG 的朋友必读。
你目前 build agent 时，memory 部分用的是哪种策略？ Explicit 还是 Implicit？遇到过哪些经典坑？欢迎评论区讨论～

原文：https://dhravya.dev/writing/memory-on-the-harness-level/
#AIAgent #LLMMemory #ContextEngineering #Supermemory #AgenticAI
