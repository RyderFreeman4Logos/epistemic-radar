# Summary

本文详解现代LLM采样器机制，涵盖Temperature、Top-P、Min-P、DRY、Mirostat等方法的原理与交互顺序。针对不同场景给出实用参数组合建议：创意写作用高温度配Min-P与DRY，代码与工具调用用低温度配Top-P与轻量DRY，长文本用加强DRY与Mirostat避免循环。强调采样策略是平衡创造力与可靠性的核心杠杆，避免多截断叠加导致输出死板。

Source: https://pbs.twimg.com/media/HLV55hTasAAS2o7.jpg?name=orig


---

# @mylifcc
**lifcc**

宝藏级 LLM 采样指南来了

标题：《Dummy's Guide to Modern LLM Sampling》
这篇文章把现代 LLM 文本生成里的采样器（Sampler）机制讲得非常透彻：
从 Temperature、Top-P/Min-P，到 DRY、Mirostat 等进阶方法 + 它们之间的交互和顺序影响。
对 prompt engineer、构建 Agent 系统、追求输出质量的开发者来说，属于「必读」级别。
采样策略 = 控制 AI「创造力 vs 可靠性」的核心杠杆。

![image](https://pbs.twimg.com/media/HLV55hTasAAS2o7.jpg?name=orig)

---

LLM 生成下一个 token 的流程其实是：
模型输出 raw logits → Sampler 改造这个分布 → Softmax 转概率 → 采样
Sampler 的本质就是在「确定性」和「多样性」之间做有控制的权衡。
用得好 → 输出高质量且有创意 用不好 → 重复、幻觉、死板或完全跑偏
很多人在 Temperature 以外就停了，其实后面还有更多可工程化的空间。

---

Temperature（温度） —— 最基础也最容易被误用的参数

低温度（0.1-0.5）：分布尖锐，输出确定、一致（适合代码、事实、工具调用）
中等（0.7-0.9）：大多数场景的平衡点
高温度（1.0+）：更多随机性和创意，但幻觉风险显著上升

实用建议：

创意写作/头脑风暴：0.8~1.1
结构化输出/Agent 工具调用：0.2~0.4
不要盲目拉高 temperature，要配合后面的过滤器一起用。

---

过滤类采样器（日常最常用组合）

Top-K：只保留概率最高的 K 个 token（经典如 K=40）
Top-P (Nucleus)：保留累计概率达到 P 的最小集合，自适应当前分布（P=0.9 很常见）
Min-P：只保留概率 ≥ max_prob × min_p 的 token

当前更推荐 Min-P，因为它会根据当前分布动态调整，比固定 Top-K 更合理，尤其适合搭配较高 temperature。

---

实用组合建议（可直接参考）
创意生成 / 故事 / 头脑风暴： 较高 Temperature (0.8~1.1) + Min-P (0.05~0.1) + DRY
代码 / JSON / 工具调用 / 结构化输出： 较低 Temperature (0.2~0.4) + Top-P (0.95) + 轻量 DRY
长文本避免循环： 加强 DRY + Mirostat 或 Dynamic Temperature
常见坑：
同时开多个强截断方法 → 输出过于死板
高 Temperature + 极低 Top-K → temperature 效果被抵消
