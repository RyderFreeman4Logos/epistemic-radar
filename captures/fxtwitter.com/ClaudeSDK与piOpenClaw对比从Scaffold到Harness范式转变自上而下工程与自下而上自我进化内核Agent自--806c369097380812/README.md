# Summary

文章将Language Agent harness的演进类比为Linux内核发展史，指出Mario Zechner开发的pi内核与OpenClaw发行版标志着范式跃迁：从预置工具箱转向agent自我扩展的极简内核。核心观点是代码已廉价，真正的稀缺是TASTE——即基于具身经验的稳定价值几何，它能引导主动的语言引擎在正确方向行动。未来方向是实时流式交互与自我演化，让Agent在连续时间中积累自身价值

Source: https://fxtwitter.com/tangsoft/status/2033004500433453059


---

Title: 𝙩𝙮≃𝙛{𝕩}^A𝕀²·ℙarad𝕚g𝕞 on X: "### 4. **本质洞察：为什么这是“从Scaffold到Harness”转变的终极体现？**
- **Claude SDK**：代表**成熟的Top-Down Harness Engineering**——Anthropic用内部经验把harness做到生产极致，但仍需人类持续维护scaffold/harness边界。适合“快速上生产”的团队。
- **pi/OpenClaw**：代表**Bottom-Up" / X

URL Source: https://fxtwitter.com/tangsoft/status/2032190653153857787

Markdown Content:
### 4. **本质洞察：为什么这是“从Scaffold到Harness”转变的终极体现？** - **Claude SDK**：代表**成熟的Top-Down Harness Engineering**——Anthropic用内部经验把harness做到生产极致，但仍需人类持续维护scaffold/harness边界。适合“快速上生产”的团队。 - **pi/OpenClaw**：代表**Bottom-Up Self-Evolving Harness**——通过极简kernel + agent自写extensions，真正实现了“bitter lesson”的agent版：不要硬编码复杂harness，让模型（和它的extensions）自己迭代系统。 - 这解决了传统harness的最大痛点：**随着模型升级或任务扩展，人类维护成本爆炸**。pi让agent自己“重构harness”，从而从coding agent自然进化成全生活OS（清邮箱、管日历、24/7 messaging gateway）。 - 行业证据佐证：2026年多篇报告（如Latent Space、Hugo Bowne）指出，未来harness会越来越简单，因为“reasoning models + self-improving harness”会取代复杂scaffold。pi正是这个方向的开源先锋。 **一句话总结转变对两者的意义**： Claude SDK是“把Harness工程做到极致的人类产品”； OpenClaw/pi是“把Harness工程交给agent自己”的哲学突破——这才是它能“驱动所有claws”、实现持久自托管的底层原因。 这个视角下，再看代码级对比（pi的system-prompt.ts + 4工具 vs Claude Agent SDK的agent loop + initializer）就会非常清晰：前者是“让agent自己写harness”的最小可行内核，后者是“人类预置的生产harness”。 准备好进入代码级拆解了吗？还是想先聚焦某个子点（比如context compaction或self-extension的实现机制）？我随时展开！
