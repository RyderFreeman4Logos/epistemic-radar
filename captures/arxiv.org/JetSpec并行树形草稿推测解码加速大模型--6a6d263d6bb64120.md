# Summary

本文提出JetSpec，一种基于并行树形草稿的推测解码框架，旨在突破大语言模型推测解码的扩展瓶颈。该方法结合单向草稿效率与分支因果条件化，通过训练因果并行草稿头生成与目标模型自回归分解对齐的候选树。JetSpec能将更大的草稿预算转化为更长的接受前缀和更高的端到端加速比。在数学、代码和对话基准测试中，JetSpec在H100 GPU上最高实现9.64倍加速，显著优于现有基线，并已成功集成至vLLM

Source: https://arxiv.org/abs/2606.18394


---

# Computer Science > Computation and Language

[Submitted on 16 Jun 2026 (

[v1](https://arxiv.org/abs/2606.18394v1)), last revised 25 Jun 2026 (this version, v3)]# Title:JetSpec: Breaking the Scaling Ceiling of Speculative Decoding with Parallel Tree Drafting

[View PDF](/pdf/2606.18394)

[HTML (experimental)](https://arxiv.org/html/2606.18394v3)

Abstract:Speculative decoding (SD) accelerates autoregressive Large Language Models (LLMs) by drafting multiple tokens and verifying them in parallel, but it faces a scaling limitation: increasing the draft budget improves speed only when acceptance remains high and drafting overhead stays low. This ceiling has been difficult to break because prior head-based SD methods face a causality-efficiency dilemma. Autoregressive drafters produce path-conditioned candidates that are effective for tree speculative decoding with higher acceptance length, but their drafting cost grows with tree depth. Bidirectional block-diffusion drafters generate all positions in one pass, but their branch-agnostic marginals can form individually plausible yet mutually inconsistent trees, wasting budget and reducing acceptance. We propose JetSpec, a head-based SD framework that combines one-forward drafting efficiency with branch-wise causal conditioning. JetSpec trains a causal parallel draft head over fused hidden states from the frozen target model, producing candidate trees whose scores align with the target model's autoregressive factorization. This enables JetSpec to convert larger draft budgets into longer accepted prefixes and higher end-to-end speedup. Across math, coding, and chat benchmarks on dense and MoE Qwen3 models, JetSpec consistently outperforms bidirectional-head and tree-based SD baselines. On H100 GPUs, JetSpec achieves up to 9.64x speedup on MATH-500 and 4.58x on open-ended conversational workloads, with further latency gains demonstrated through vLLM integration under realistic serving loads. Our code and models are available at[this https URL].

## Submission history

From: Lanxiang Hu [[view email](/show-email/34afa5d8/2606.18394)]

**Tue, 16 Jun 2026 18:37:32 UTC (645 KB)**

[[v1]](/abs/2606.18394v1)**Wed, 24 Jun 2026 10:23:51 UTC (644 KB)**

[[v2]](/abs/2606.18394v2)**[v3]**Thu, 25 Jun 2026 06:18:29 UTC (647 KB)

### References & Citations

Loading...

# Bibliographic and Citation Tools

Bibliographic Explorer

*(*[What is the Explorer?](https://info.arxiv.org/labs/showcase.html#arxiv-bibliographic-explorer))
Connected Papers

*(*[What is Connected Papers?](https://www.connectedpapers.com/about))
Litmaps

*(*[What is Litmaps?](https://www.litmaps.co/))
scite Smart Citations

*(*[What are Smart Citations?](https://www.scite.ai/))# Code, Data and Media Associated with this Article

alphaXiv

*(*[What is alphaXiv?](https://alphaxiv.org/))
CatalyzeX Code Finder for Papers

*(*[What is CatalyzeX?](https://www.catalyzex.com))
DagsHub

*(*[What is DagsHub?](https://dagshub.com/))
Gotit.pub

*(*[What is GotitPub?](http://gotit.pub/faq))
Hugging Face

*(*[What is Huggingface?](https://huggingface.co/huggingface))
ScienceCast

*(*[What is ScienceCast?](https://sciencecast.org/welcome))# Demos

# Recommenders and Search Tools

Influence Flower

*(*[What are Influence Flowers?](https://influencemap.cmlab.dev/))
CORE Recommender

*(*[What is CORE?](https://core.ac.uk/services/recommender))# arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? [ Learn more about arXivLabs](https://info.arxiv.org/labs/index.html).