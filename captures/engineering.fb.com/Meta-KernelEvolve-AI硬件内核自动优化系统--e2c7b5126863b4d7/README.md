# Summary

Meta发布KernelEvolve，一个由Ranking Engineer Agent使用的代理式内核编写系统，用于优化异构AI基础设施。该系统将内核优化视为搜索问题，通过树搜索和自动评估框架，在数小时内完成以往需数周的手动调优。在NVIDIA GPU上提升广告模型推理吞吐量60%以上，在MTIA芯片上提升训练吞吐量25%以上，支持跨硬件平台生成优化内核。

Source: https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/


---

Title: KernelEvolve: How Meta’s Ranking Engineer Agent Optimizes AI Infrastructure

URL Source: https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/

Published Time: 2026-04-02T19:59:46+00:00

Markdown Content:
# KernelEvolve: How Meta’s Ranking Engineer Agent Optimizes AI Infrastructure - Engineering at Meta

[Skip to content](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/#content)

# [![Image 1: Engineering at Meta](https://engineering.fb.com/wp-content/themes/code-fb-com/img/logo-meta.svg)](https://engineering.fb.com/ "Engineering at Meta")

Search this site ![Image 2](https://engineering.fb.com/wp-content/themes/code-fb-com/img/icon-search.svg)

*   [Open Source](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Open Source")
    *   [Open Source](https://engineering.fb.com/category/open-source/ "Open Source")
    *   [Meta Open Source](https://opensource.fb.com/ "Meta Open Source")

*   [Platforms](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Platforms")
    *   [Android](https://engineering.fb.com/category/android/ "Android")
    *   [iOS](https://engineering.fb.com/category/ios/ "iOS")
    *   [Web](https://engineering.fb.com/category/web/ "Web")

*   [Infrastructure Systems](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Infrastructure Systems")
    *   [Core Infra](https://engineering.fb.com/category/core-infra/ "Core Infra")
    *   [Data Infrastructure](https://engineering.fb.com/category/data-infrastructure/ "Data Infrastructure")
    *   [DevInfra](https://engineering.fb.com/category/developer-tools/ "DevInfra")
    *   [Production Engineering](https://engineering.fb.com/category/production-engineering/ "Production Engineering")
    *   [Security & Privacy](https://engineering.fb.com/category/security/ "Security & Privacy")
    *   [Research Publications](https://research.facebook.com/publications/research-areas/systems-infrastructure/ "Research Publications")

*   [Physical Infrastructure](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Physical Infrastructure")
    *   [Connectivity](https://engineering.fb.com/category/connectivity/ "Connectivity")
    *   [Data Center Engineering](https://engineering.fb.com/category/data-center-engineering/ "Data Center Engineering")
    *   [Networking & Traffic](https://engineering.fb.com/category/networking-traffic/ "Networking & Traffic")
    *   [Research Publications](https://research.facebook.com/publications/research-areas/networking-connectivity/ "Research Publications")

*   [Video Engineering & AR/VR](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Video Engineering & AR/VR")
    *   [Video Engineering](https://engineering.fb.com/category/video-engineering/ "Video Engineering")
    *   [Virtual Reality](https://engineering.fb.com/category/virtual-reality/ "Virtual Reality")
    *   [Research Publications](https://research.facebook.com/publications/research-areas/augmented-reality-virtual-reality/ "Research Publications")

*   [Artificial Intelligence](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Artificial Intelligence")
    *   [ML Applications](https://engineering.fb.com/category/ml-applications/ "ML Applications")
    *   [AI Research](https://engineering.fb.com/category/ai-research/ "AI Research")
    *   [Research Publications](https://ai.facebook.com/results/?content_types%5B0%5D=publication "Research Publications")

*   [Watch Videos](https://engineering.fb.com/videos "Watch Videos")

 POSTED ON APRIL 2, 2026 TO [DevInfra](https://engineering.fb.com/category/developer-tools/), [ML Applications](https://engineering.fb.com/category/ml-applications/)
# KernelEvolve: How Meta’s Ranking Engineer Agent Optimizes AI Infrastructure

![Image 3](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-Hero.png)

 By [Gang Liao](https://engineering.fb.com/author/gang-liao/ "Posts by Gang Liao"), [Yavuz Yetim](https://engineering.fb.com/author/yavuz-yetim/ "Posts by Yavuz Yetim"), [Ruichao Xiao](https://engineering.fb.com/author/ruichao-xiao/ "Posts by Ruichao Xiao"), [Zewei Jiang](https://engineering.fb.com/author/zewei-jiang/ "Posts by Zewei Jiang"), [Raghav Boinepalli](https://engineering.fb.com/author/raghav-boinepalli/ "Posts by Raghav Boinepalli"), [Sheela Yadawad](https://engineering.fb.com/author/sheela-yadawad/ "Posts by Sheela Yadawad"), [Liyuan Li](https://engineering.fb.com/author/liyuan-li/ "Posts by Liyuan Li"), [Nathan Yan](https://engineering.fb.com/author/nathan-yan/ "Posts by Nathan Yan"), [Ajit Mathews](https://engineering.fb.com/author/ajit-mathews/ "Posts by Ajit Mathews"), [Chunqiang (CQ) Tang](https://engineering.fb.com/author/chunqiang-cq-tang/ "Posts by Chunqiang (CQ) Tang"), [Carole-Jean Wu](https://engineering.fb.com/author/carole-jean-wu/ "Posts by Carole-Jean Wu"), [Gaoxiang Liu](https://engineering.fb.com/author/gaoxiang-liu/ "Posts by Gaoxiang Liu")

_This is the second post in the Ranking Engineer Agent blog series exploring the autonomous AI capabilities accelerating Meta’s Ads Ranking innovation. The_ _previous post_ _introduced [Ranking Engineer Agent’s ML exploration capability](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/), which autonomously designs, executes, and analyzes ranking model experiments. This post covers how to optimize the low-level infrastructure that makes those models run efficiently at scale. We introduce KernelEvolve, an agentic kernel authoring system used by Ranking Engineer Agent and generally applicable to a range of AI models beyond Ads Ranking._

## Summary

*   Meta operates a large fleet of heterogeneous hardware — NVIDIA GPUs, AMD GPUs, Meta’s custom MTIA silicon chips, and CPUs. Using this hardware effectively and efficiently requires developing software that translates high-level model operations into efficient, chip-specific instructions called optimized kernels. Authoring and optimizing kernels must be done for each new chip generation and ML model architecture. Beyond standard kernel operators like general matrix multiplications (GEMMs) and convolutions covered by vendor libraries, production workloads require many custom operators across ranking models. With the number of models and number of hardware types and generations, hand-tuning by kernel experts doesn’t scale.
*   To address the volume of performance optimization work required by the increasing number of models X number of hardware types & generations, we built [KernelEvolve](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta), an agent to optimize performance used by [Meta’s Ranking Engineer Agent](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/). It enables:
    *   **Faster development**: Compresses weeks of expert engineering time optimizing kernels, including profiling, optimizing, and cross-hardware debugging, into hours of automated search and evaluation, freeing engineers for other work.
    *   **Better performance**: Over 60% inference throughput improvement for the [Andromeda](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/) Ads model on NVIDIA GPUs and over 25% training throughput improvement for an ads model on Meta’s custom MTIA silicon chips.
    *   **Broad applicability**: Optimizes across public and proprietary hardware including NVIDIA GPUs, AMD GPUs, [MTIA](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/) chips and CPUs, generating kernels in high-level DSLs like Triton, Cute DSL, and FlyDSL, as well as low-level languages including CUDA, HIP, and MTIA C++.

*   KernelEvolve treats kernel optimization as a search problem: a purpose-built job-harness evaluates each candidate kernel, feeds diagnostics back to the LLM, and drives a continuous search over hundreds of alternatives, exceeding the performance of human expert generated kernels.
*   More details are available in the paper, “[KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta),” which will appear at the [53rd International Symposium on Computer Architecture (ISCA) 2026](https://iscaconf.org/isca2026/).

* * *

Every day, Meta serves billions of AI-powered experiences, from personalized recommendation to generative AI assistants, on a global infrastructure including diverse hardware from NVIDIA, AMD, and Meta’s custom MTIA silicon chips. Behind every training or inference request lies a layer of highly optimized low-level hardware kernels: small programs that translate high-level model operations into instructions a specific chip can execute efficiently. As AI models grow more complex and the hardware landscape diversifies, the number of kernels scales across hardware platforms, model architectures and operator types, resulting in thousands of configurations that can no longer realistically be tuned by human experts, creating a critical bottleneck that delays hardware enablement and performance tuning and slowing model iteration cycles that drive critical advances in ML technology and its applications.

Today, we are sharing [KernelEvolve](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta), an agentic AI system that improved ads model inference throughput by 60% in hours of experimentation, a task that would take human experts weeks. KernelEvolve autonomously generates and optimizes production-grade kernels for heterogeneous hardware used in training and inference, including NVIDIA GPUs, AMD GPUs, Meta’s custom MTIA silicon, and CPUs. Unlike typical large language model (LLM)-based agents that perform one-shot code generation, KernelEvolve treats kernel optimization as a search problem. It explores hundreds of alternative kernel implementations to identify a solution that often matches or exceeds human expert performance, and does so in hours instead of weeks. In Meta’s production environment, KernelEvolve is optimizing code that serves trillions of daily inference requests.

KernelEvolve represents a fundamental shift in how we think about the relationship between AI software and hardware. Where kernel development was once a manual, expert-driven process that struggled to keep pace with hardware and model evolution, KernelEvolve makes it continuous and automated — adapting as each changes. As Meta continues to diversify its AI hardware portfolio, the ability to rapidly generate optimized kernels for new chips substantially reduces the engineering effort required to integrate heterogeneous hardware for training and inference.

## The Challenge: The Bottleneck of Explosive Kernel Growth

We’re seeing explosive kernel growth because the total number of kernels scales with the product of three factors: {hardware types and generations X model architectures X number of operators}. This product results in thousands of unique kernel configurations that must be written, tested, and maintained. Hand-tuning each kernel doesn’t scale, and kernel experts alone can’t keep up with the pace.

### Hardware Heterogeneity

Meta’s accelerator fleet now spans NVIDIA GPUs, AMD GPUs, and Meta’s custom [MTIA](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/) silicon, each with fundamentally different memory architectures and hierarchies, instruction sets, and execution models. A kernel that runs optimally on one platform may perform poorly or fail entirely on another. And the complexity doesn’t stop at vendor boundaries. Even within a single hardware family, successive generations introduce architectural changes that require different optimization strategies. Meta’s MTIA roadmap spans four chip generations in two years ([MTIA 300 through 500](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/)), each introducing new compute capabilities, memory bandwidth characteristics, and numeric data types optimized for evolving workloads. A kernel optimized for one generation will underperform when run on the next generation of the same hardware architecture.

### Model Architecture Variation

Meta’s recommendation models have evolved through three major phases: from early embedding-based deep learning recommendation models, to [sequence learning models](https://engineering.fb.com/2024/11/19/data-infrastructure/sequence-learning-personalized-ads-recommendations/) that process engagement histories with attention mechanisms, to Meta’s [Generative Ads Recommendation Model (GEM](https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/)), and most recently Meta’s foundation inference model that brings LLM-scale to ads ([Meta Adaptive Ranking Model](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)). Each generation introduces operator types the previous generation never needed. Beyond these generational shifts, Meta’s production stack simultaneously serves fundamentally different model families, each with its own unique operators, and a single ads request may traverse multiple families in one serving call. With a vast and growing number of distinct models in production, every new architecture extends the matrix of operators that must be optimized across hardware.

### Kernel Diversity Beyond Standard Libraries

Vendor libraries like cuBLAS and cuDNN cover a set of common operations — GEMMs, convolutions, standard activations — but even these standard operators resist one-size-fits-all solutions. A single operator like matrix multiplication behaves differently across contexts: The optimal kernel for a training batch differs from an inference serving request, and tensor shapes vary widely across ranking stages and ranking models, creating a combinatorial space of configurations that neither human experts nor today’s compiler-based autotuning and fusion can fully cover at scale. Beyond standard operators, production workloads are dominated by a long tail of operators that fall outside library coverage. These include data preprocessing transforms like feature hashing, bucketing, and sequence truncation that prepare raw input for model inference, as well as custom model operators like fused feature interaction layers and specialized attention variants that are unique to Meta’s architectures.

None of these custom operators appear in vendor libraries, and many are too workload-specific to warrant a library implementation. Without native accelerator implementations, these operators either fall back to CPU — forcing disaggregated serving architectures with significant latency overhead — or run via unoptimized code paths that underutilize hardware.

The problem compounds with hardware diversity. A hand-tuned NVIDIA kernel cannot simply be recompiled for AMD GPUs or MTIA. Each new model architecture extends the tail further, and each new chip multiplies the work required to cover it.

## How KernelEvolve Addresses These Challenges

Each challenge maps to a specific architectural decision:

**Challenge****How KernelEvolve Addresses It**
Hardware Heterogeneity A retrieval-augmented knowledge base injects platform-specific documentation including architecture manuals, instruction sets, and/or optimization patterns into the generation context. The LLM reasons over this documentation at inference time—no prior training on the target hardware required. A single universal prompting interface eliminates per-platform prompt templates.
Model Architecture Variation Tree search explores implementation alternatives for any operator, including novel ones. Successful optimizations are distilled into reusable patterns that transfer across model families—an optimization discovered for one architecture accelerates similar operators in future ones.
Kernel Diversity / Long Tail Automated evaluation validates hundreds of candidates in parallel. Search-based optimization replaces the need for hand-tuning, making operators feasible that wouldn’t otherwise justify weeks of manual tuning.

## KernelEvolve: Searching for Optimal Kernels

KernelEvolve approaches this challenge differently from standard AI coding assistants. Rather than prompting an LLM to generate a single kernel and testing it, the system formalizes kernel optimization as a structured search problem across the space of possible implementations. Under the hood, a purpose-built long-running job harness drives each iteration – compiling candidates, evaluating correctness and performance, profiling hardware utilization, and generating analysis reports – all while handling the multi-minute build cycles and infrastructure failures that make native approaches impractical.

![Image 4](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image1.png)

Figure 1: ​​How a kernel optimization request flows through KernelEvolve’s six components.

### LLM Synthesizer

An LLM generates candidate kernels across multiple programming languages and hardware targets — from high-level DSLs like Triton, [TLX](https://github.com/facebookexperimental/triton), CuTe DSL, and FlyDSL, to low-level backends including CUDA, HIP, and MTIA C++.

Rather than using static prompts, the synthesizer constructs **dynamic, context-aware prompts** that are continuously enriched with runtime diagnostics, hardware constraints, and the historical signals from prior candidate optimization evaluation. This replaces the traditional approach of maintaining separate prompt templates for debugging, performance tuning, and correctness verification with a single adaptive interface that unifies these workflows into a single adaptive interface that drives a continuous, feedback-driven optimization loop.

### Tree Search Engine

The system explores the optimization space using graph-based search algorithms, including Monte Carlo tree search and evolutionary strategies. Each kernel candidate becomes a node in a search tree. The engine selects promising candidates, applies transformations, evaluates results, and decides whether to explore further or backtrack — balancing exploitation of known-good strategies against exploration of novel approaches.

Crucially, nodes do not evolve in isolation. Each node carries a configurable memory operator that determines how it draws context from the search tree when generating the next round of candidates. A node may inherit its parent’s optimization trajectory to refine a promising direction, compare against siblings to learn what differentiates high-performing variants, combine insights from both parent and sibling histories, or start with a clean slate to escape local optima. This selective memory mechanism allows the tree search to move beyond simple independent sampling – sibling nodes collaborate by surfacing complementary strategies, parent-child chains preserve and deepen successful optimization paths, and memory-free restarts inject diversity when the search stagnates.

![Image 5](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image2.png)

Figure 2: How the tree search engine navigates the optimization space to find high-performing kernels.

### Retrieval-Augmented Knowledge Base

To generate optimized code for hardware the underlying LLM was never trained on, KernelEvolve maintains a hierarchical knowledge base organized into three categories: correctness constraints that enforce valid kernel implementations, platform-agnostic optimization guidance covering debugging and tuning strategies, and hardware-specific documentation containing architectural details for each accelerator platform. The system retrieves relevant knowledge dynamically based on runtime signals. For example, a memory bandwidth bottleneck triggers retrieval of memory hierarchy documentation; a compilation error activates debugging guidance.

This knowledge base is not static. As the system solves new optimization problems it distills successful strategies into reusable skills — compact optimization patterns and debugging heuristics — that are continuously written back into the knowledge base. This self-evolving skill library acts as a form of **in-context reinforcement learning**: Each successful exploration enriches the context available to future sessions, enabling the system to solve similar problems faster and with fewer search steps, without requiring model retraining.

### Automated Evaluation Framework

Every generated kernel passes through a rigorous validation pipeline that checks both correctness — bitwise accuracy against reference implementations — and performance. And evaluation goes far beyond a single runtime number.

KernelEvolve leverages a stack of profiling tools, each targeting a different level of analysis. [TritonBench](https://github.com/meta-pytorch/tritonbench) validates numerical correctness against PyTorch baselines and measures end-to-end speedup across production input shapes. PyTorch Profiler captures system-level execution timelines, including kernel launch overhead and host-device synchronization. For GPU targets, tools like [NCU](https://developer.nvidia.com/nsight-compute) provide kernel-level hardware metrics — occupancy, memory throughput, instruction mix — while [Proton](https://ieeexplore.ieee.org/document/11395207) delivers intra-kernel instruction-level latency and pipeline behavior. For MTIA targets, MTIA Insight provides comprehensive accelerator-specific instrumentation: PE utilization, fixed-function engine metrics (DPE, SFU, MLU utilization and stall cycles), cache behavior, and per-PE memory bandwidth counters.

Rather than treating these tools as standalone steps, KernelEvolve unifies them through a compiler-centric abstraction. The framework composes analysis through job graphs: compiler transforms insert MLIR-level instrumentation, profiling passes collect metrics, and trace synthesis produces structured output. This means the search engine doesn’t just see “kernel A is 1.2x faster than kernel B” — it sees why: whether the bottleneck is memory-bound, compute-bound, or limited by occupancy — and feeds that diagnostic signal back into the LLM synthesizer to guide the next round of candidates.

### Shared Data Foundation

Every optimization session contributes to a shared data foundation. When one engineer’s exploration discovers an effective tiling strategy for a class of operators, that insight becomes available to every future session targeting similar workloads — creating a compounding effect where the system grows more capable with each use. Early adopters perform the hardest exploration; subsequent users inherit much closer to optimal starting points and refine from there.

### Agentic Reinforcement Learning

Every optimization session generates structured training data as a natural byproduct: agentic trajectories capturing the reasoning, code transformations, and evaluation feedback behind high-performing kernels. **This domain-specific data is rare and valuable**. It encodes optimization intuition that no public dataset contains.

We use this data to post-train smaller, specialized models through agentic reinforcement learning, where the reward signal comes directly from measured kernel performance. The result is a virtuous cycle where better models produce better kernels in fewer reasoning tokens and fewer search steps, which in turn generate higher-quality training data. Over successive iterations, this compounding flywheel enables us to self-host increasingly efficient models that are compact enough to run cost-effectively at scale while retaining the optimization capability of much larger frontier models.

## Enabling Proprietary AI Chips

One of the most consequential capabilities of this architecture is its ability to generate optimized code for hardware that does not exist in any public training dataset.

Meta’s custom MTIA chips present a unique programming challenge. Because these chips are proprietary, no public LLM has been trained on MTIA code. A standard coding assistant lacks the context to write optimized MTIA kernels because it has never seen MTIA documentation, instruction set details, or programming idioms.

KernelEvolve solves this through systematic knowledge injection. We encode MTIA-specific documentation (architecture manuals, instruction set references, memory hierarchy specifications, and optimization patterns) directly into the retrieval-augmented knowledge base. When the system targets MTIA, it retrieves and incorporates this proprietary knowledge into its reasoning, effectively “learning” the hardware in real time.

This approach extends to any new accelerator. When a new chip arrives, the engineering cost shifts from writing thousands of kernels by hand to curating a set of hardware documents and injecting them into the knowledge base. The system then autonomously generates optimized kernels for the new platform, ensuring the software stack is ready at the speed of hardware deployment rather than the speed of manual engineering.

## KernelEvolve’s Impact Across Benchmark and Production

KernelEvolve has delivered strong results across both standardized benchmarks and production workloads.

**Benchmark performance**: On KernelBench, a benchmark suite of 250 kernel optimization problems from Stanford spanning three difficulty levels, KernelEvolve achieves a **100%****pass****rate** — all generated kernels are both functionally correct and faster than their PyTorch reference implementations. The system also validates 160 PyTorch ATen operators with 100% correctness across three hardware platforms (480 total configurations).

**Production****speedups**: On Meta’s MTIA chips, KernelEvolve’s generated kernels, which spanned compute-bound, memory-bound, and custom operations, achieved speed ups of over 25% training throughput improvement on an ads model. On NVIDIA GPUs, it delivered more than 60% inference throughput improvement over a model with highly optimized kernels including torch.compile and vendor libraries — performance gains that directly translate to serving capacity and infrastructure efficiency.

**Hardware****coverage**: The system generates optimized kernels for NVIDIA GPUs, AMD GPUs, Meta’s custom MTIA silicon, and CPUs — from a single unified framework. Rather than maintaining separate prompt templates per platform, the system dynamically retrieves hardware-specific constraints and optimization patterns, adapting to each target through retrieval augmentation rather than manual prompt engineering.

### Development Velocity

Kernel development that previously required weeks of expert effort — profiling, iterating on tiling strategies, debugging edge cases across hardware — now completes in hours through automated search and evaluation. This shifts engineer time from writing low-level code to higher-value work such as designing model architectures, improving training techniques, and defining optimization objectives.

## How It All Fits Together

An engineer specifies a target operator, hardware platform, and performance goals. The system then autonomously:

1.   **Retrieves** relevant hardware documentation and optimization knowledge from the knowledge base.
2.   **Generates** an initial set of kernel candidates using the LLM synthesizer with context-aware prompting.
3.   **Evaluates** each candidate for correctness and performance using distributed benchmarking infrastructure.
4.   **Feeds results** back into the search engine, which selects the most promising candidates and applies further optimizations.
5.   **Iterates** steps 1-4, exploring the search tree until the termination criteria are met — either a performance target is achieved, the search budget is exhausted, or progress stalls.
6.   **Outputs** the best-performing, fully validated kernel, ready for production deployment.

The process runs on Meta’s distributed infrastructure, evaluating thousands of candidates in parallel. Persistent storage of search trees and implementations lets the system build on prior results when targeting new model variants or hardware generations.

## Looking Ahead

The same agentic techniques powering KernelEvolve — structured reasoning, retrieval-augmented knowledge, closed-loop evaluation — can be applied to hybrid model search, compiler optimization, memory management, and system configuration. KernelEvolve represents an early step toward the vision of a **Ranking Engineer Agent****that can continuously optimize its own performance-critical infrastructure.**

Within REA, [ML Exploration](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/) discovers better models. KernelEvolve makes them production-ready. Together, they accelerate how quickly ranking improvements reach advertisers.

In the next post in the REA series, where we’ll explore other agentic ML optimizations.

## Read the Paper

_For more technical details, read our paper, “_[_KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta_](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta)_” from_[_ISCA 2026_](https://l.facebook.com/l.php?u=https%3A%2F%2Fiscaconf.org%2Fisca2026%2F&h=AT6o7XjmZSqYeW-QgDv4XMP9GbMJJH8lPHUB4HrtNY-d6NJXb5GyVAtBYpMy4txe5quxmT90eh0th-fCanDvWg4tUHd265rq_J0f-eFMd8LhAxP9ajSh2KMh2uAwyAap8UXgWo6B)_._

## Acknowledgements

_We would like to thank_ _Ying Wang, Hongsen Qin, Tao Yang, Jia Jiunn Ang, Yujia He, Alicia Golden, Michael Kuchnik, Wei Guo, Yihan He, Jiangyuan Li, Dianshi Li, Chao Xie, Adele Sun, Richard Li, Alec Hammond, Roman Levenstein, Hongtao Yu, Yuanwei (Kevin) Fang, Kunming Ho, Haishan Zhu, Site Cao, Abdullah Ozturk, Jort Gemmeke, Daniel Wang, Juan Angeles Acuna, Yoram Bachrach, Ming Chen, Terry Chen, Jake Cheng, Wayne Chiang, Wenyuan Chi, Rick Chang, Wyatt Cook, Tri Dao, Barry Dong, Liubov Dmitrieva, Derek Dunfield, Zhou Fang, Rob Fergus, Maxwell Harrison Fisch, Zacharias Fisches, Zach Freeman, Chunli Fu, Vishal Gandhi, Kaustubh Gondkar, Wentian Guo, Han Guo, William Hanwei Liang, Samuel Hsia, Barney Huang, Nicholas Hungria, Martin Josifoski, Jacob Kahn, Shobhit Kanaujia, Drew Lackman, Marek Latuskiewicz, Kristin Lauter, Matan Levi, Evan Li, Yiting Li, Jiang Liu, Alexey Loginov, Yining Lu, Anuj Madan, John Martabano, Anna Mcburney, Keyur Muzumdar, Kelvin Niu, Sandeep Pandey, Uladzimir Pashkevich,_ _Dmitrii Pedchenko,_ _Pedro Pedreira, Varna Puvvada, Preyas Janak Shah, Bidit Sharma, Feng Shi, Stanley Shi, Ketan Singh, Vibha Sinha, Matt Steiner, Gabriel Synnaeve, Oleksandr Stashuk, Jim Tao, Ritwik Tewari, Chris Wiltz, Yao Xuan, Tak Yan, Bill Yoshimi, Xiayu Yu, Abdul Zainul-Abedin, Qing Zhang, and Mingjie Zhu_

### Share this:

*   [Share on Facebook (Opens in new window)Facebook](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=facebook)
*   [Share on Threads (Opens in new window)Threads](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=threads)
*   [Share on WhatsApp (Opens in new window)WhatsApp](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=jetpack-whatsapp)
*   [Share on LinkedIn (Opens in new window)LinkedIn](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=linkedin)
*   [Share on Reddit (Opens in new window)Reddit](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=reddit)
*   [Share on X (Opens in new window)X](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=x)
*   [Share on Bluesky (Opens in new window)Bluesky](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=bluesky)
*   [Share on Mastodon (Opens in new window)Mastodon](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=mastodon)
*   [Share on Hacker News (Opens in new window)Hacker News](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=custom-1699562127)
*   [Email a link to a friend (Opens in new window)Email](mailto:?subject=%5BShared%20Post%5D%20KernelEvolve%3A%20How%20Meta%E2%80%99s%20Ranking%20Engineer%20Agent%20Optimizes%20AI%20Infrastructure&body=https%3A%2F%2Fengineering.fb.com%2F2026%2F04%2F02%2Fdeveloper-tools%2Fkernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure%2F&share=email)

### Read More in DevInfra

[View All](https://engineering.fb.com/category/developer-tools/)

![Image 6](https://engineering.fb.com/wp-content/uploads/2026/04/capacity_efficiency_hero_white_option_5_1775676974.png?w=580&h=326&crop=1)

 APR 16, 2026 

[Capacity Efficiency at Meta: How Unified AI Agents Optimize Performance at Hyperscale](https://engineering.fb.com/2026/04/16/developer-tools/capacity-efficiency-at-meta-how-unified-ai-agents-optimize-performance-at-hyperscale/)

![Image 7](https://engineering.fb.com/wp-content/uploads/2026/04/Escaping-the-Fork-Hero-2.png?w=580&h=326&crop=1)

 APR 9, 2026 

[Escaping the Fork: How Meta Modernized WebRTC Across 50+ Use Cases](https://engineering.fb.com/2026/04/09/developer-tools/escaping-the-fork-how-meta-modernized-webrtc-across-50-use-cases/)

![Image 8](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-Tech-Podcast-episode-84-Configuration-Safety-at-Scale.webp?w=580&h=326&crop=1)

 APR 8, 2026 

[Trust But Canary: Configuration Safety at Scale](https://engineering.fb.com/2026/04/08/security/trust-but-canary-configuration-safety-at-scale-meta-tech-podcast/)

![Image 9](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png?w=580&h=326&crop=1)

 MAR 17, 2026 

[Ranking Engineer Agent (REA): The Autonomous AI Agent Accelerating Meta’s Ads Ranking Innovation](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)

![Image 10](https://engineering.fb.com/wp-content/uploads/2021/03/RiB_LightNavy.jpg?w=580&h=326&crop=1)

 FEB 11, 2026 

[The Death of Traditional Testing: Agentic Development Broke a 50-Year-Old Field, JiTTesting Can Revive It](https://engineering.fb.com/2026/02/11/developer-tools/the-death-of-traditional-testing-agentic-development-jit-testing-revival/)

![Image 11](https://engineering.fb.com/wp-content/uploads/2025/12/Python-Typing-Survey-Meta.png?w=580&h=326&crop=1)

 DEC 22, 2025 

[Python Typing Survey 2025: Code Quality and Flexibility As Top Reasons for Typing Adoption](https://engineering.fb.com/2025/12/22/developer-tools/python-typing-survey-2025-code-quality-flexibility-typing-adoption/)

### Related Posts

* * *

[![Image 12](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png?w=580&h=326&crop=1)Mar 17, 2026 #### Ranking Engineer Agent (REA): The Autonomous AI Agent Accelerating Meta’s Ads Ranking Innovation](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)

[![Image 13](https://engineering.fb.com/wp-content/uploads/2026/03/Meta-Adaptive-Ranking-Model.webp?w=580&h=326&crop=1)Mar 31, 2026 #### Meta Adaptive Ranking Model: Bending the Inference Scaling Curve to Serve LLM-Scale Models for Ads](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)

[![Image 14](https://engineering.fb.com/wp-content/uploads/2024/12/Andromeda-Blog-Hero_small.png?w=580&h=326&crop=1)Dec 02, 2024 #### Meta Andromeda: Supercharging Advantage+ automation with the next-gen personalized ads retrieval engine](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/)

### Related Positions

* * *

*   [Software Engineer, Product SUNNYVALE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product LOS ANGELES, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product BELLEVUE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product MENLO PARK, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product SEATTLE, US](https://www.metacareers.com/jobs/1079158160340219/)

[See All Jobs](https://www.metacareers.com/)

### Available Positions

* * *

*   [Software Engineer, Product SUNNYVALE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product LOS ANGELES, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product BELLEVUE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product MENLO PARK, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [Software Engineer, Product SEATTLE, US](https://www.metacareers.com/jobs/1079158160340219/)

[See All Jobs](https://www.metacareers.com/)

### Technology at Meta

*   ![Image 15: footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Engineering at Meta - X  [Follow](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/) 
*   ![Image 16: footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) AI at Meta  [Read](https://ai.meta.com/blog/) 
*   ![Image 17: footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta Quest Blog  [Read](https://www.meta.com/blog/quest/) 
*   ![Image 18: footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta for Developers  [Read](https://developers.facebook.com/) 
*   ![Image 19: footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta Bug Bounty  [Learn more](https://bugbounty.meta.com/) 
*   ![Image 20: footer-rss](https://engineering.fb.com/wp-content/themes/code-fb-com/img/rss.png) RSS  [Subscribe](https://code.facebook.com/posts/rss/) 

### Open Source

Meta believes in building community through open source technology. Explore our latest projects in Artificial Intelligence, Data Infrastructure, Development Tools, Front End, Languages, Platforms, Security, Virtual Reality, and more.

*   ![Image 21: android](https://engineering.fb.com/wp-content/themes/code-fb-com/img/android.png) ANDROID  
*   ![Image 22: ios](https://engineering.fb.com/wp-content/themes/code-fb-com/img/ios.png) iOS  
*   ![Image 23: web](https://engineering.fb.com/wp-content/themes/code-fb-com/img/web.png) WEB  
*   ![Image 24: backend](https://engineering.fb.com/wp-content/themes/code-fb-com/img/backend.png) BACKEND  
*   ![Image 25: hardware](https://engineering.fb.com/wp-content/themes/code-fb-com/img/hardware.png) HARDWARE  

 Learn More 

[![Image 26: Meta](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo_full.svg)](https://about.facebook.com/)

Engineering at Meta is a technical news resource for engineers interested in how we solve large-scale technical challenges at Meta.

*   [Home](https://engineering.fb.com/)
*   [Company Info](https://about.meta.com/)
*   [Careers](https://www.metacareers.com/?ref=engineering.fb.com)

 © 2026 Meta

*   [Terms](https://www.facebook.com/policies)
*   [Privacy](https://www.facebook.com/privacy/policy)
*   [Cookies](https://engineering.fb.com/privacy)
*   [Help](https://www.facebook.com/help)

To help personalize content, tailor and measure ads and provide a safer experience, we use cookies. By clicking or navigating the site, you agree to allow our collection of information on and off Facebook through cookies. Learn more, including about available controls: [Cookie Policy](https://engineering.fb.com/privacy)

Accept
