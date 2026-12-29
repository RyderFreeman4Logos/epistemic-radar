# Summary

本文介绍MemTrace，一款大模型记忆系统自动化追踪框架。针对AI代理记忆如“黑盒”难调试的痛点，该工具将记忆流水线转化为透明执行图，支持即插即用、全链路追踪与精准错误归因。研究构建的MemTraceBench揭示了现有基准标注误差，并验证了该框架可驱动代理闭环自优化，使下游任务性能提升最高达7.62%。它为LLM记忆系统提供了关键的观测与调试基础设施。


---

# @zxlzr
**Ningyu Zhang@ZJU**

Introducing MemTrace: Making LLM Memory Systems Finally Debuggable 🔍🧠

Memory is becoming a core component of AI agents. But today’s memory systems are still a "black box".
When a memory-augmented agent fails, the real error may have happened:

- dozens of turns earlier,
- inside a retrieval step,
- during memory consolidation,
- or from a corrupted update that silently propagates over time.

Existing logs cannot recover these long-range causal chains.

MemTrace changes this.

We introduce the automated tracing framework for LLM memory systems — turning opaque memory pipelines into transparent execution graphs that can be inspected, explored, and diagnosed step by step.

⚡ What MemTrace enables:

🧩 Plug-and-Play Instrumentation
Seamlessly integrates with diverse memory systems (RAG, Mem0, EverMemOS, etc.) without modifying the original architecture.

🧠 Transparent Memory Execution
Transforms opaque memory pipelines into structured execution graphs, making information flow, retrieval, updates, and propagation fully traceable.

🔍 Error Attribution 
Pinpoint the exact operation responsible for failure across long-horizon memory execution.

🚨 Benchmark Auditing
While building MemTraceBench, we found that failure attribution in memory systems remains highly challenging — MemTrace still has substantial room for improvement. 

We also discovered annotation errors in existing memory benchmarks, revealing broader reliability issues in current memory-agent evaluation.

🔄 Towards Self-Evolving Agents
MemTrace is not only a debugging tool.
Its fine-grained attribution signals can directly drive closed-loop optimization, enabling agents to automatically repair faulty behaviors and continuously evolve from failures.

📈 Using MemTrace-guided optimization, we improve downstream task performance by up to 7.62%.
📖 Paper: https://arxiv.org/abs/2605.28732

⌨️ Code  (coming soon):
• MemTrace: https://github.com/zjunlp/MemTrace
• smartcomment: https://github.com/zjunlp/smartcomment
• MemBase: https://github.com/zjunlp/MemBase

We believe memory systems need the same thing software engineering once needed:
not bigger models — but observability, tracing, and debugging infrastructure. #MemTrace #LLM #NLP #Agent #Tracing #Debugging

![image](https://pbs.twimg.com/media/HJZoel_bcAAScJ6.png?name=orig)
![image](https://pbs.twimg.com/media/HJZoemAaEAAarnx.jpg?name=orig)
![image](https://pbs.twimg.com/media/HJZoemAbkAAvkw6.jpg?name=orig)
![image](https://pbs.twimg.com/media/HJZoel_agAA0OX9.png?name=orig)
