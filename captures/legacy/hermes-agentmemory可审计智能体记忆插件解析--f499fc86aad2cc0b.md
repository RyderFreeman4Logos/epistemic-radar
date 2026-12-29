# Summary

针对AI智能体在长期自我改进与记忆管理中面临的信任瓶颈，hermes-agentmemory插件采用纯pull模式实现同步写入与显式预取，支持数据彻底删除与完整JSON审计轨迹，并提供按需总结功能。该插件通过暴露召回、遗忘与漂移等工具，赋予智能体可审计、可逆且可控的记忆能力，为构建透明可靠的长期记忆基础设施及安全的智能体自我进化提供了解决方案，值得相关开发者深入探索。


---

# @mylifcc
**lifcc** | Tue May 19 02:30:12 +0000 2026

当AI agents的推理能力已足够强大，却在长期自我改进与记忆管理上面临信任瓶颈——传统后台整合导致删除不彻底、预取过程不透明、无法真正“忘记”过时或错误信息时，真正的挑战就清晰显现了。

hermes-agentmemory作为Hermes Agent的pull-model episodic memory插件，带来系统性突破：采用纯pull模式，所有写入同步完成、每次预取显式执行、无任何后台工作；支持真正的即时删除（real deletes，数据彻底清除无残留）；每一次记忆召回都生成完整JSON审计轨迹（trace.jsonl），记录intent、event_ids、summary与drift快照；并支持BYO Claude进行高质量按需总结，确保记忆质量与主agent模型完全一致。 

它同时暴露agentmemory_recall、agentmemory_forget、agentmemory_drift等工具，让agents拥有可审计、可逆、可控的记忆能力，实现真正安全的长期自我进化。 这正在为整个agentic AI社区构建更透明、更可靠的长期记忆基础设施。每一位在探索self-improving agents或生产级记忆系统的开发者，都值得深入了解、积极尝试并携手共建，一起拓展边界。

![image](https://pbs.twimg.com/media/HIphKyKb0AAw6_8.jpg?name=orig)