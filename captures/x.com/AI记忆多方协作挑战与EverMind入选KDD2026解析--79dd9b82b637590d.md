# Summary

AI记忆的核心难点并非“遗忘”而是“串线”，即多方协作中的关系与版本管理。EverMind团队两篇关于多方对话长程记忆评估的论文入选KDD 2026 Oral（录取率仅4.5%）。研究指出，当前AI记忆系统在跨参与者多跳推理中准确率仅26%，凸显了复杂协作场景下的记忆挑战。该工作正推动AI记忆技术向可评测、可复现的方向演进。

Source: https://x.com/elliotchen100/status/2065709209384296481?s=12


---

# @elliotchen100
**艾略特**

AI memory 最大的问题可能不是「忘了」，而是「串了」。

多人协作里，A 对 B 说过的话、C 后来改过的决定、某个群里的临时共识，都不能被压成一段统一记忆。

这次 EverMind 两篇 memory 相关工作入选 KDD 2026 Oral，我觉得意义不只是发了论文，而是说明我们在持续把这个问题做成可评测、可复现、可推进的技术方向。

长期记忆真正难的地方，是关系和版本，而不只是容量。

> **EverMind** (@evermind):
> We are honored to announce that two papers from the EverMind research team have been selected for oral presentation at KDD 2026, Datasets and Benchmarks Track.
>
> Of 466 submissions to the track, only 21 papers (approximately 4.5%) received this distinction.
>
> • Evaluating Long-Horizon Memory for Multi-Party Collaborative Dialogues
> • MPCEval: A Benchmark for Multi-Party Conversation Generation
>
> Memory for multi-party collaboration is one of the hardest open problems in AI. Our EverMemBench benchmark spans million-token, multi-user, multi-group conversations with interleaved topics and evolving facts. The findings are striking: even with oracle evidence, today's leading memory systems achieve only 26% accuracy on multi-hop reasoning that requires attributing information across participants.
>
> We congratulate the authors and thank the community for recognizing this work. We look forward to presenting at KDD 2026.
>
> Paper: http://arxiv.org/pdf/2602.01313
