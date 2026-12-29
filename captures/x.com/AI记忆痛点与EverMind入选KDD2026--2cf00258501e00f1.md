# Summary

AI记忆的核心痛点并非遗忘，而是信息串味。多人协作中，不同参与者的对话与决策极易混淆。EverMind两项关于多方对话记忆的研究入选KDD 2026 Oral，标志该领域正走向可评测与可复现。长期记忆的真正难点在于关系梳理与版本管理，而非单纯堆叠容量。

Source: https://x.com/tz_2022/status/2065761139531657684?s=12


---

### @elliotchen100 (艾略特)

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

---

### @Tz_2022 (Tz)

说到 AI 的 memory，大家先担心的是它健忘。但我自己用下来，更怕的是另一种毛病：串。

忘，顶多是空一块，重新喂一遍就补回来了。串就麻烦了：它把本来不相干的两件事接到一起，还接得理直气壮，你不一条条核对，根本看不出哪儿错了。

多人协作里这事尤其要命。比如，A 私下跟 B 说过的话，C 后来推翻的决定，某个群里临时聊出来的共识，这几样压根不在一个层面上。你硬要把它们揉进同一段记忆，它们立刻就串味了。

这次 EverMind 有两篇 memory 的工作进了 KDD 2026 Oral。高兴是真高兴。但更让我踏实的，是它说明了一点：“记忆”这个一直糊成一团的问题，我们正在一点点把它拆开，让它能评测、能复现，也能往前推。

说到底，长期记忆难就难在关系和版本上。光把容量堆大，是堆不出来的。

————

把原文试着用我的一个方法论交给 AI 润色了一下，你读着感觉如何？
