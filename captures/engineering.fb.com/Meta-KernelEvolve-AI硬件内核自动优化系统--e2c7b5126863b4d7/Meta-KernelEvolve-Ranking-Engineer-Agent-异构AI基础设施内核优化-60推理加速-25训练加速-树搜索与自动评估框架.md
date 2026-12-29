Title: KernelEvolve：Meta 的 Ranking Engineer Agent 如何优化 AI 基础设施

URL Source: https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/

Published Time: 2026-04-02T19:59:46+00:00

Markdown Content:
# KernelEvolve：Meta 的 Ranking Engineer Agent 如何优化 AI 基础设施 - Engineering at Meta

[跳过内容](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/#content)

# [![图像 1：Engineering at Meta](https://engineering.fb.com/wp-content/themes/code-fb-com/img/logo-meta.svg)](https://engineering.fb.com/ "Engineering at Meta")

搜索本站 ![图像 2](https://engineering.fb.com/wp-content/themes/code-fb-com/img/icon-search.svg)

*   [开源](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Open Source")
    *   [开源](https://engineering.fb.com/category/open-source/ "Open Source")
    *   [Meta 开源](https://opensource.fb.com/ "Meta Open Source")

*   [平台](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Platforms")
    *   [Android](https://engineering.fb.com/category/android/ "Android")
    *   [iOS](https://engineering.fb.com/category/ios/ "iOS")
    *   [Web](https://engineering.fb.com/category/web/ "Web")

*   [基础设施系统](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Infrastructure Systems")
    *   [核心基础架构](https://engineering.fb.com/category/core-infra/ "Core Infra")
    *   [数据基础设施](https://engineering.fb.com/category/data-infrastructure/ "Data Infrastructure")
    *   [开发者基础架构 (DevInfra)](https://engineering.fb.com/category/developer-tools/ "DevInfra")
    *   [生产工程](https://engineering.fb.com/category/production-engineering/ "Production Engineering")
    *   [安全与隐私](https://engineering.fb.com/category/security/ "Security & Privacy")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/systems-infrastructure/ "Research Publications")

*   [物理基础设施](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Physical Infrastructure")
    *   [连接性](https://engineering.fb.com/category/connectivity/ "Connectivity")
    *   [数据中心工程](https://engineering.fb.com/category/data-center-engineering/ "Data Center Engineering")
    *   [网络与流量](https://engineering.fb.com/category/networking-traffic/ "Networking & Traffic")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/networking-connectivity/ "Research Publications")

*   [视频工程与 AR/VR](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Video Engineering & AR/VR")
    *   [视频工程](https://engineering.fb.com/category/video-engineering/ "Video Engineering")
    *   [虚拟现实](https://engineering.fb.com/category/virtual-reality/ "Virtual Reality")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/augmented-reality-virtual-reality/ "Research Publications")

*   [人工智能](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/# "Artificial Intelligence")
    *   [机器学习应用](https://engineering.fb.com/category/ml-applications/ "ML Applications")
    *   [AI 研究](https://engineering.fb.com/category/ai-research/ "AI Research")
    *   [研究出版物](https://ai.facebook.com/results/?content_types%5B0%5D=publication "Research Publications")

*   [观看视频](https://engineering.fb.com/videos "Watch Videos")

 发布于 2026 年 4 月 2 日，归类于 [DevInfra](https://engineering.fb.com/category/developer-tools/), [ML Applications](https://engineering.fb.com/category/ml-applications/)
# KernelEvolve：Meta 的 Ranking Engineer Agent 如何优化 AI 基础设施

![图像 3](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-Hero.png)

 作者：[Gang Liao](https://engineering.fb.com/author/gang-liao/ "Gang Liao 的文章"), [Yavuz Yetim](https://engineering.fb.com/author/yavuz-yetim/ "Yavuz Yetim 的文章"), [Ruichao Xiao](https://engineering.fb.com/author/ruichao-xiao/ "Ruichao Xiao 的文章"), [Zewei Jiang](https://engineering.fb.com/author/zewei-jiang/ "Zewei Jiang 的文章"), [Raghav Boinepalli](https://engineering.fb.com/author/raghav-boinepalli/ "Raghav Boinepalli 的文章"), [Sheela Yadawad](https://engineering.fb.com/author/sheela-yadawad/ "Sheela Yadawad 的文章"), [Liyuan Li](https://engineering.fb.com/author/liyuan-li/ "Liyuan Li 的文章"), [Nathan Yan](https://engineering.fb.com/author/nathan-yan/ "Nathan Yan 的文章"), [Ajit Mathews](https://engineering.fb.com/author/ajit-mathews/ "Ajit Mathews 的文章"), [Chunqiang (CQ) Tang](https://engineering.fb.com/author/chunqiang-cq-tang/ "Chunqiang (CQ) Tang 的文章"), [Carole-Jean Wu](https://engineering.fb.com/author/carole-jean-wu/ "Carole-Jean Wu 的文章"), [Gaoxiang Liu](https://engineering.fb.com/author/gaoxiang-liu/ "Gaoxiang Liu 的文章")

_这是“Ranking Engineer Agent”博客系列的第二篇文章，该系列探讨了加速 Meta 广告排名创新的自主 AI 能力。 [上一篇文章](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)介绍了 Ranking Engineer Agent 的机器学习探索能力，该能力可自主设计、执行和分析排名模型实验。本文介绍了如何优化使这些模型大规模高效运行的底层基础设施。我们推出了 KernelEvolve，这是一个由 Ranking Engineer Agent 使用的代理式内核编写系统，通常适用于广告排名之外的一系列 AI 模型。_

## 摘要

*   Meta 运营着庞大的异构硬件集群——NVIDIA GPU、AMD GPU、Meta 定制的 MTIA 芯片和 CPU。为了有效且高效地使用这些硬件，需要开发将高级模型操作转换为高效的、特定于芯片的指令（称为优化内核）的软件。必须为每个新的芯片代次和机器学习模型架构编写和优化内核。除了供应商库涵盖的通用矩阵乘法 (GEMM) 和卷积等标准内核算子外，生产工作负载还需要跨排名模型的许多定制算子。随着模型数量、硬件类型和代次的增加，由内核专家进行手动调优已经无法扩展。
*   为了应对模型数量乘以硬件类型和代次不断增加所带来的巨大性能优化工作量，我们构建了 [KernelEvolve](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta)，这是一个由 [Meta 的 Ranking Engineer Agent](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/) 使用的性能优化代理。它实现了：
    *   **更快的开发速度**：将专家工程师优化内核（包括性能分析、优化和跨硬件调试）所需的数周时间压缩为数小时的自动化搜索和评估，从而使工程师能够腾出时间从事其他工作。
    *   **更好的性能**：在 NVIDIA GPU 上，[Andromeda](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/) 广告模型的推理吞吐量提高了 60% 以上；在 Meta 定制的 MTIA 芯片上，某广告模型的训练吞吐量提高了 25% 以上。
    *   **广泛的适用性**：跨公共和专有硬件（包括 NVIDIA GPU、AMD GPU、[MTIA](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/) 芯片和 CPU）进行优化，在 Triton、Cute DSL 和 FlyDSL 等高级 DSL 以及 CUDA、HIP 和 MTIA C++ 等低级语言中生成内核。

*   KernelEvolve 将内核优化视为一个搜索问题：专用作业工具评估每个候选内核，将诊断结果反馈给 LLM，并推动对数百种替代方案进行持续搜索，其性能超过了人类专家生成的内核。
*   更多详情请参阅论文“[KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta)”，该论文将发表在 [2026 年第 53 届国际计算机体系结构研讨会 (ISCA)](https://iscaconf.org/isca2026/) 上。

* * *

每天，Meta 都在全球基础设施上提供数十亿次由 AI 驱动的体验，从个性化推荐到生成式 AI 助手，其中包括来自 NVIDIA、AMD 和 Meta 定制 MTIA 芯片的多样化硬件。在每一次训练或推理请求背后，都隐藏着一层高度优化的底层硬件内核：这些小程序将高级模型操作转换为特定芯片可以高效执行的指令。随着 AI 模型变得越来越复杂，硬件格局日益多样化，内核数量跨硬件平台、模型架构和算子类型扩展，导致产生了数千种配置，人类专家已经无法现实地对其进行调优，从而形成了一个关键瓶颈，延迟了硬件启用和性能调优，并减缓了驱动机器学习技术及其应用关键进步的模型迭代周期。

今天，我们将分享 [KernelEvolve](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta)，这是一个代理式 AI 系统，它通过数小时的实验将广告模型推理吞吐量提高了 60%，而这项任务以往需要人类专家花费数周时间。KernelEvolve 自主生成并优化用于训练和推理的异构硬件生产级内核，包括 NVIDIA GPU、AMD GPU、Meta 定制的 MTIA 芯片和 CPU。与通常执行一次性代码生成的基于大语言模型 (LLM) 的代理不同，KernelEvolve 将内核优化视为一个搜索问题。它探索数百种替代内核实现，以确定通常达到或超过人类专家性能的解决方案，并且只需数小时而非数周。在 Meta 的生产环境中，KernelEvolve 正在优化服务于每日数万亿次推理请求的代码。

KernelEvolve 代表了我们思考 AI 软件与硬件关系的根本转变。内核开发曾经是一个由专家驱动的手动过程，难以跟上硬件和模型演进的步伐，而 KernelEvolve 使其变得持续且自动化——随着每种因素的变化而进行调整。随着 Meta 继续多样化其 AI 硬件组合，快速为新芯片生成优化内核的能力大大减少了集成用于训练和推理的异构硬件所需的工程工作。

## 挑战：内核爆炸式增长的瓶颈

我们之所以看到内核爆炸式增长，是因为内核总数随着三个因素的乘积而扩展：{硬件类型和代次 X 模型架构 X 算子数量}。这种乘积产生了数千种必须编写、测试和维护的独特内核配置。手动调优每个内核无法扩展，内核专家单独一人无法跟上节奏。

### 硬件异构性

Meta 的加速器集群现在涵盖了 NVIDIA GPU、AMD GPU 和 Meta 定制的 [MTIA](https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/) 芯片，每种芯片都具有根本不同的内存架构和层次结构、指令集和执行模型。在一个平台上运行最佳的内核在另一个平台上可能表现不佳或完全失败。复杂性并不止于供应商边界。即使在同一个硬件系列中，连续的代次也会引入需要不同优化策略的架构变化。Meta 的 MTIA 路线图在两年内跨越了四个芯片代次（[MTIA 300 到 500](https://ai.meta.com/blog/meta-mtia-scale-ai-chips-for-billions/)），每一代都引入了新的计算能力、内存带宽特性和针对不断发展的工作负载优化的数值数据类型。为一代芯片优化的内核在同一硬件架构的下一代芯片上运行时会表现欠佳。

### 模型架构变化

Meta 的推荐模型经历了三个主要阶段的演变：从早期基于嵌入的深度学习推荐模型，到利用注意力机制处理参与历史的[序列学习模型](https://engineering.fb.com/2024/11/19/data-infrastructure/sequence-learning-personalized-ads-recommendations/)，到 Meta 的[生成式广告推荐模型 (GEM)](https://engineering.fb.com/2025/11/10/ml-applications/metas-generative-ads-model-gem-the-central-brain-accelerating-ads-recommendation-ai-innovation/)，以及最近将 LLM 规模引入广告领域的 Meta 基础推理模型（[Meta 自适应排名模型](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)）。每一代都会引入上一代从未需要的算子类型。除了这些代际转变之外，Meta 的生产栈同时服务于根本不同的模型系列，每个系列都有其独特的算子，单个广告请求可能会在一次服务调用中遍历多个系列。随着生产中不同模型数量庞大且不断增长，每一个新架构都扩展了必须跨硬件优化的算子矩阵。

### 超出标准库的内核多样性

cuBLAS 和 cuDNN 等供应商库涵盖了一系列通用操作——GEMM、卷积、标准激活——但即使是这些标准算子也难以实现万能的解决方案。矩阵乘法等单个算子在不同背景下的表现也不同：训练批处理的最佳内核与推理服务请求的最佳内核不同，张量形状在排名阶段和排名模型之间差异很大，从而形成了一个组合配置空间，目前的人类专家和当今基于编译器的自动调优及融合技术都无法在大规模下完全覆盖。除了标准算子外，生产工作负载主要受库覆盖范围之外的长尾算子的支配。这些包括为模型推理准备原始输入的数据预处理转换（如特征哈希、分桶和序列截断），以及 Meta 架构独有的定制模型算子（如融合特征交互层和专门的注意力变体）。

供应商库中没有这些定制算子，而且许多算子过于特定于工作负载，不值得在库中实现。如果没有原生的加速器实现，这些算子要么回退到 CPU（迫使解耦服务架构产生显著的延迟开销），要么通过利用率不足的硬件运行未经优化的代码路径。

随着硬件的多样化，问题变得更加复杂。手动调优的 NVIDIA 内核无法简单地针对 AMD GPU 或 MTIA 重新编译。每个新的模型架构都会进一步延长长尾算子，每种新芯片都会成倍增加覆盖它所需的工作量。

## KernelEvolve 如何应对这些挑战

每个挑战都映射到一个特定的架构决策：

| 挑战 | KernelEvolve 如何应对 |
| :--- | :--- |
| **硬件异构性** | 检索增强知识库将平台特定的文档（包括架构手册、指令集和/或优化模式）注入生成上下文中。LLM 在推理时对这些文档进行推理——无需事先对目标硬件进行培训。统一的通用提示接口消除了每个平台的提示模板。 |
| **模型架构变化** | 树搜索探索任何算子（包括新颖算子）的实现替代方案。成功的优化被提炼成可在模型系列之间转移的可重用模式——为一个架构发现的优化可以加速未来类似架构中的算子。 |
| **内核多样性 / 长尾算子** | 自动评估并行验证数百个候选方案。基于搜索的优化取代了手动调优的需求，使得在其他情况下不值得花费数周手动调优的算子变得可行。 |

## KernelEvolve：搜索最优内核

KernelEvolve 处理这一挑战的方法与标准 AI 编码助手不同。该系统没有提示 LLM 生成单个内核并进行测试，而是将内核优化形式化为在可能实现空间中的结构化搜索问题。在底层，专用且长时间运行的作业工具驱动每次迭代——编译候选方案、评估正确性和性能、分析硬件利用率并生成分析报告——同时处理数分钟的构建周期和基础设施故障，这些故障使得原生方法变得不切实际。

![图像 4](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image1.png)

图 1：内核优化请求如何流经 KernelEvolve 的六个组件。

### LLM 合成器 (Synthesizer)

LLM 生成跨多种编程语言和硬件目标的候选内核——从 Triton、[TLX](https://github.com/facebookexperimental/triton)、CuTe DSL 和 FlyDSL 等高级 DSL，到包含 CUDA、HIP 和 MTIA C++ 在内的低级后端。

合成器不是使用静态提示，而是构建**动态的、上下文感知的提示**，这些提示不断充实运行时诊断、硬件约束以及先前候选优化评估的历史信号。这取代了维护单独的提示模板进行调试、性能调优和正确性验证的传统方法，用一个统一的自适应接口将这些工作流整合到一个持续的、反馈驱动的优化循环中。

### 树搜索引擎 (Tree Search Engine)

该系统使用基于图的搜索算法（包括蒙特卡洛树搜索和进化策略）来探索优化空间。每个内核候选方案都成为搜索树中的一个节点。引擎选择有前途的候选方案，应用转换，评估结果，并决定是进一步探索还是回溯——在利用已知良好策略与探索新颖方法之间取得平衡。

至关重要的是，节点并非孤立演化。每个节点都携带一个可配置的记忆算子，该算子决定了在生成下一轮候选方案时如何从搜索树中获取上下文。一个节点可能会继承其父节点的优化轨迹以改进有前途的方向，与同级节点进行比较以了解高执行力变体的区别，结合来自父节点和同级节点历史的见解，或者从头开始以跳出局部最优解。这种选择性记忆机制允许树搜索超越简单的独立采样——同级节点通过浮现互补策略进行协作，父子链保留并加深成功的优化路径，无记忆重启在搜索停滞时注入多样性。

![图像 5](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-KernalEvolve-REA-image2.png)

图 2：树搜索引擎如何导航优化空间以找到高性能内核。

### 检索增强知识库 (Retrieval-Augmented Knowledge Base)

为了针对底层 LLM 未曾培训过的硬件生成优化代码，KernelEvolve 维护了一个按三类组织的层次化知识库：强制执行有效内核实现的正确性约束、涵盖调试和调优策略的平台无关优化指南，以及包含每个加速器平台架构细节的硬件特定文档。系统根据运行时信号动态检索相关知识。例如，内存带宽瓶颈会触发内存层次结构文档的检索；编译错误会激活调试指南。

这个知识库不是静态的。随着系统解决新的优化问题，它会将成功的策略提炼成可重用的技能——紧凑的优化模式和调试启发式方法——并不断写回知识库。这个自我演进的技能库充当了**上下文强化学习**的一种形式：每次成功的探索都会丰富未来会话可用的上下文，使系统能够以更少的搜索步骤更快地解决类似问题，而无需重新训练模型。

### 自动评估框架 (Automated Evaluation Framework)

每个生成的内核都通过严格的验证流水线，检查其正确性（与参考实现进行逐位精确对比）和性能。而且评估远不止是一个运行数值。

KernelEvolve 利用一堆性能分析工具，每个工具针对不同级别的分析。 [TritonBench](https://github.com/meta-pytorch/tritonbench) 根据 PyTorch 基准验证数值正确性，并测量跨生产输入形状的端到端加速。PyTorch Profiler 捕获系统级执行时间表，包括内核启动开销和主机设备同步。对于 GPU 目标，[NCU](https://developer.nvidia.com/nsight-compute) 等工具提供内核级硬件指标——占用率、内存吞吐量、指令组合——而 [Proton](https://ieeexplore.ieee.org/document/11395207) 提供内核内指令级延迟和流水线行为。对于 MTIA 目标，MTIA Insight 提供全面的加速器专用检测：PE 利用率、固定功能引擎指标（DPE、SFU、MLU 利用率和停滞周期）、缓存行为和每 PE 内存带宽计数器。

KernelEvolve 没有将这些工具视为独立的步骤，而是通过以编译器为中心的抽象将它们统一起来。该框架通过作业图组成分析：编译器转换插入 MLIR 级检测，性能分析传递收集指标，轨迹合成生成结构化输出。这意味着搜索引擎不仅看到“内核 A 比内核 B 快 1.2 倍”，它还能看到原因：瓶颈是受内存限制、受计算限制还是受占用率限制——并将该诊断信号反馈给 LLM 合成器，以指导下一轮候选方案。

### 共享数据基础 (Shared Data Foundation)

每个优化会话都为共享数据基础做出贡献。当一名工程师的探索发现了一类算子的有效平铺 (tiling) 策略时，该见解将对未来针对类似工作负载的每个会话可用——产生复合效应，使系统随着每次使用而变得更加强大。早期采用者执行最困难的探索；随后的用户继承更接近最优的起点并在此基础上进行改进。

### 代理强化学习 (Agentic Reinforcement Learning)

每个优化会话自然会产生结构化培训数据作为副产品：捕获高性能内核背后的推理、代码转换和评估反馈的代理轨迹。**这种特定领域的数据非常罕见且有价值**。它编码了任何公共数据集都不包含的优化直觉。

我们使用这些数据通过代理强化学习来后期培训更小的专业模型，其中的奖励信号直接来自测量的内核性能。结果是一个良性循环，其中更好的模型以更少的推理令牌和更少的搜索步骤产生更好的内核，这反过来又产生更高质量的培训数据。通过连续的迭代，这种复合飞轮使我们能够自行托管日益高效的模型，这些模型足够紧凑，可以以成本效益的方式大规模运行，同时保留大得多的前沿模型的优化能力。

## 启用专有 AI 芯片

这种架构最重大的能力之一是它能够为任何公共培训数据集中都不存在的硬件生成优化代码。

Meta 定制的 MTIA 芯片提出了独特的编程挑战。由于这些芯片是专有的，因此没有任何公共 LLM 接受过 MTIA 代码的培训。标准的编码助手缺乏编写优化 MTIA 内核的上下文，因为它从未见过 MTIA 文档、指令集详情或编程习惯。

KernelEvolve 通过系统性的知识注入解决了这个问题。我们将 MTIA 专用的文档（架构手册、指令集参考、内存层次结构规范和优化模式）直接编码到检索增强知识库中。当系统以 MTIA 为目标时，它检索这些专有知识并将其纳入其推理中，从而实时有效地“学习”硬件。

这种方法扩展到任何新的加速器。当新芯片到来时，工程成本从手动编写数千个内核转向策划一组硬件文档并将其注入知识库。然后，系统自主为新平台生成优化内核，确保软件栈以硬件部署的速度而非手动工程的速度做好准备。

## KernelEvolve 在基准测试和生产中的影响

KernelEvolve 在标准化基准测试和生产工作负载中都取得了显著成果。

**基准测试性能**：在 KernelBench（一个来自斯坦福大学、包含 250 个内核优化问题的基准测试套件，跨越三个难度级别）上，KernelEvolve 实现了 **100% 的通过率**——所有生成的内核在功能上都是正确的，并且比其 PyTorch 参考实现更快。该系统还在三个硬件平台上以 100% 的正确性验证了 160 个 PyTorch ATen 算子（共 480 个配置）。

**生产加速**：在 Meta 的 MTIA 芯片上，KernelEvolve 生成的内核（涵盖计算受限、内存受限和定制操作）在某广告模型上实现了超过 25% 的训练吞吐量提升。在 NVIDIA GPU 上，与包含 torch.compile 和供应商库的高度优化内核的模型相比，它实现了超过 60% 的推理吞吐量提升——这些性能增益直接转化为服务能力和基础设施效率。

**硬件覆盖范围**：该系统在统一框架下为 NVIDIA GPU、AMD GPU、Meta 定制的 MTIA 芯片和 CPU 生成优化内核。系统动态检索特定于硬件的约束和优化模式，而不是为每个平台维护单独的提示模板，通过检索增强而非手动提示工程来适应每个目标。

### 开发速度

以前需要专家花费数周时间进行的内核开发（包括性能分析、平铺策略迭代、跨硬件调试边缘情况）现在通过自动搜索和评估在数小时内即可完成。这使工程师的时间从编写底层代码转向更高价值的工作，例如设计模型架构、改进培训技术和定义优化目标。

## 这一切是如何协同工作的

工程师指定目标算子、硬件平台和性能目标。然后，系统自主完成：

1.  从知识库中**检索**相关的硬件文档和优化知识。
2.  使用具有上下文感知提示的 LLM 合成器**生成**初始内核候选方案集。
3.  使用分布式基准测试基础设施**评估**每个候选方案的正确性和性能。
4.  将结果**反馈**给搜索引擎，搜索引擎选择最有前途的候选方案并应用进一步的优化。
5.  **迭代**步骤 1-4，探索搜索树，直到满足终止条件——要么达到性能目标，要么耗尽搜索预算，要么进度停滞。
6.  **输出**性能最佳、经过充分验证的内核，准备好投入生产部署。

该过程在 Meta 的分布式基础设施上运行，并行评估数千个候选方案。搜索树和实现的持久存储使系统在针对新的模型变体或硬件代次时能够基于先前的结果进行构建。

## 展望未来

支撑 KernelEvolve 的同样代理技术——结构化推理、检索增强知识、闭环评估——可以应用于混合模型搜索、编译器优化、内存管理和系统配置。KernelEvolve 代表了迈向 **Ranking Engineer Agent 能持续优化其自身性能关键基础设施**这一愿景的早期一步。

在 REA 中，[机器学习探索](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)发现更好的模型。KernelEvolve 使它们达到生产就绪状态。它们共同加速了排名改进到达广告商的速度。

在 REA 系列的下一篇文章中，我们将探索其他代理式机器学习优化。

## 阅读论文

_欲了解更多技术细节，请阅读我们在 [ISCA 2026](https://l.facebook.com/l.php?u=https%3A%2F%2Fiscaconf.org%2Fisca2026%2F&h=AT6o7XjmZSqYeW-QgDv4XMP9GbMJJH8lPHUB4HrtNY-d6NJXb5GyVAtBYpMy4txe5quxmT90eh0th-fCanDvWg4tUHd265rq_J0f-eFMd8LhAxP9ajSh2KMh2uAwyAap8UXgWo6B) 上发表的论文“[KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/abs/2512.23236?ref=engineeringatmeta)”。_

## 致谢

_我们要感谢 Ying Wang, Hongsen Qin, Tao Yang, Jia Jiunn Ang, Yujia He, Alicia Golden, Michael Kuchnik, Wei Guo, Yihan He, Jiangyuan Li, Dianshi Li, Chao Xie, Adele Sun, Richard Li, Alec Hammond, Roman Levenstein, Hongtao Yu, Yuanwei (Kevin) Fang, Kunming Ho, Haishan Zhu, Site Cao, Abdullah Ozturk, Jort Gemmeke, Daniel Wang, Juan Angeles Acuna, Yoram Bachrach, Ming Chen, Terry Chen, Jake Cheng, Wayne Chiang, Wenyuan Chi, Rick Chang, Wyatt Cook, Tri Dao, Barry Dong, Liubov Dmitrieva, Derek Dunfield, Zhou Fang, Rob Fergus, Maxwell Harrison Fisch, Zacharias Fisches, Zach Freeman, Chunli Fu, Vishal Gandhi, Kaustubh Gondkar, Wentian Guo, Han Guo, William Hanwei Liang, Samuel Hsia, Barney Huang, Nicholas Hungria, Martin Josifoski, Jacob Kahn, Shobhit Kanaujia, Drew Lackman, Marek Latuskiewicz, Kristin Lauter, Matan Levi, Evan Li, Yiting Li, Jiang Liu, Alexey Loginov, Yining Lu, Anuj Madan, John Martabano, Anna Mcburney, Keyur Muzumdar, Kelvin Niu, Sandeep Pandey, Uladzimir Pashkevich, Dmitrii Pedchenko, Pedro Pedreira, Varna Puvvada, Preyas Janak Shah, Bidit Sharma, Feng Shi, Stanley Shi, Ketan Singh, Vibha Sinha, Matt Steiner, Gabriel Synnaeve, Oleksandr Stashuk, Jim Tao, Ritwik Tewari, Chris Wiltz, Yao Xuan, Tak Yan, Bill Yoshimi, Xiayu Yu, Abdul Zainul-Abedin, Qing Zhang 和 Mingjie Zhu。_

### 分享：

*   [在 Facebook 上分享（在新窗口中打开）Facebook](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=facebook)
*   [在 Threads 上分享（在新窗口中打开）Threads](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=threads)
*   [在 WhatsApp 上分享（在新窗口中打开）WhatsApp](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=jetpack-whatsapp)
*   [在 LinkedIn 上分享（在新窗口中打开）LinkedIn](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=linkedin)
*   [在 Reddit 上分享（在新窗口中打开）Reddit](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=reddit)
*   [在 X 上分享（在新窗口中打开）X](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=x)
*   [在 Bluesky 上分享（在新窗口中打开）Bluesky](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=bluesky)
*   [在 Mastodon 上分享（在新窗口中打开）Mastodon](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=mastodon)
*   [在 Hacker News 上分享（在新窗口中打开）Hacker News](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/?share=custom-1699562127)
*   [通过电子邮件发送链接给朋友（在新窗口中打开）电子邮件](mailto:?subject=%5BShared%20Post%5D%20KernelEvolve%3A%20How%20Meta%E2%80%99s%20Ranking%20Engineer%20Agent%20Optimizes%20AI%20Infrastructure&body=https%3A%2F%2Fengineering.fb.com%2F2026%2F04%2F02%2Fdeveloper-tools%2Fkernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure%2F&share=email)

### 阅读更多关于 DevInfra 的内容

[查看全部](https://engineering.fb.com/category/developer-tools/)

![图像 6](https://engineering.fb.com/wp-content/uploads/2026/04/capacity_efficiency_hero_white_option_5_1775676974.png?w=580&h=326&crop=1)

 2026 年 4 月 16 日

[Meta 的容量效率：统一 AI 代理如何在超大规模下优化性能](https://engineering.fb.com/2026/04/16/developer-tools/capacity-efficiency-at-meta-how-unified-ai-agents-optimize-performance-at-hyperscale/)

![图像 7](https://engineering.fb.com/wp-content/uploads/2026/04/Escaping-the-Fork-Hero-2.png?w=580&h=326&crop=1)

 2026 年 4 月 9 日

[摆脱分叉：Meta 如何在 50 多个用例中现代化 WebRTC](https://engineering.fb.com/2026/04/09/developer-tools/escaping-the-fork-how-meta-modernized-webrtc-across-50-use-cases/)

![图像 8](https://engineering.fb.com/wp-content/uploads/2026/04/Meta-Tech-Podcast-episode-84-Configuration-Safety-at-Scale.webp?w=580&h=326&crop=1)

 2026 年 4 月 8 日

[信任但要金丝雀测试：大规模配置安全](https://engineering.fb.com/2026/04/08/security/trust-but-canary-configuration-safety-at-scale-meta-tech-podcast/)

![图像 9](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png?w=580&h=326&crop=1)

 2026 年 3 月 17 日

[Ranking Engineer Agent (REA)：加速 Meta 广告排名创新的自主 AI 代理](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)

![图像 10](https://engineering.fb.com/wp-content/uploads/2021/03/RiB_LightNavy.jpg?w=580&h=326&crop=1)

 2026 年 2 月 11 日

[传统测试的终结：代理式开发打破了已有 50 年历史的领域，JiTTesting 可以复兴它](https://engineering.fb.com/2026/02/11/developer-tools/the-death-of-traditional-testing-agentic-development-jit-testing-revival/)

![图像 11](https://engineering.fb.com/wp-content/uploads/2025/12/Python-Typing-Survey-Meta.png?w=580&h=326&crop=1)

 2025 年 12 月 22 日

[2025 年 Python 类型调查：代码质量和灵活性是采用类型的主要原因](https://engineering.fb.com/2025/12/22/developer-tools/python-typing-survey-2025-code-quality-flexibility-typing-adoption/)

### 相关文章

* * *

[![图像 12](https://engineering.fb.com/wp-content/uploads/2027/03/Meta-Ranking-Engineer-Agent-REA.png?w=580&h=326&crop=1)2026 年 3 月 17 日 #### Ranking Engineer Agent (REA)：加速 Meta 广告排名创新的自主 AI 代理](https://engineering.fb.com/2026/03/17/developer-tools/ranking-engineer-agent-rea-autonomous-ai-system-accelerating-meta-ads-ranking-innovation/)

[![图像 13](https://engineering.fb.com/wp-content/uploads/2026/03/Meta-Adaptive-Ranking-Model.webp?w=580&h=326&crop=1)2026 年 3 月 31 日 #### Meta 自适应排名模型：弯曲推理扩展曲线，为广告提供 LLM 规模的模型](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)

[![图像 14](https://engineering.fb.com/wp-content/uploads/2024/12/Andromeda-Blog-Hero_small.png?w=580&h=326&crop=1)2024 年 12 月 2 日 #### Meta Andromeda：利用下一代个性化广告检索引擎超级充电 Advantage+ 自动化](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/)

### 相关职位

* * *

*   [软件工程师，产品 SUNNYVALE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 LOS ANGELES, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 BELLEVUE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 MENLO PARK, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 SEATTLE, US](https://www.metacareers.com/jobs/1079158160340219/)

[查看所有职位](https://www.metacareers.com/)

### 可用职位

* * *

*   [软件工程师，产品 SUNNYVALE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 LOS ANGELES, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 BELLEVUE, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 MENLO PARK, US](https://www.metacareers.com/jobs/1079158160340219/)
*   [软件工程师，产品 SEATTLE, US](https://www.metacareers.com/jobs/1079158160340219/)

[查看所有职位](https://www.metacareers.com/)

### Meta 的技术

*   ![图像 15：footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Engineering at Meta - X  [关注](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/) 
*   ![图像 16：footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) AI at Meta  [阅读](https://ai.meta.com/blog/) 
*   ![图像 17：footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta Quest 博客  [阅读](https://www.meta.com/blog/quest/) 
*   ![图像 18：footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta for Developers  [阅读](https://developers.facebook.com/) 
*   ![图像 19：footer-bug-bounty](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo.png) Meta 漏洞赏金  [了解更多](https://bugbounty.meta.com/) 
*   ![图像 20：footer-rss](https://engineering.fb.com/wp-content/themes/code-fb-com/img/rss.png) RSS  [订阅](https://code.facebook.com/posts/rss/) 

### 开源

Meta 相信通过开源技术建立社区。探索我们在人工智能、数据基础设施、开发工具、前端、语言、平台、安全、虚拟现实等领域的最新项目。

*   ![图像 21：android](https://engineering.fb.com/wp-content/themes/code-fb-com/img/android.png) ANDROID  
*   ![图像 22：ios](https://engineering.fb.com/wp-content/themes/code-fb-com/img/ios.png) iOS  
*   ![图像 23：web](https://engineering.fb.com/wp-content/themes/code-fb-com/img/web.png) WEB  
*   ![图像 24：backend](https://engineering.fb.com/wp-content/themes/code-fb-com/img/backend.png) BACKEND  
*   ![图像 25：hardware](https://engineering.fb.com/wp-content/themes/code-fb-com/img/hardware.png) HARDWARE  

 了解更多 

[![图像 26：Meta](https://engineering.fb.com/wp-content/themes/code-fb-com/img/meta_logo_full.svg)](https://about.facebook.com/)

Engineering at Meta 是一个技术新闻资源，面向对我们如何解决 Meta 大规模技术挑战感兴趣的工程师。

*   [主页](https://engineering.fb.com/)
*   [公司信息](https://about.meta.com/)
*   [职业生涯](https://www.metacareers.com/?ref=engineering.fb.com)

 © 2026 Meta

*   [条款](https://www.facebook.com/policies)
*   [隐私](https://www.facebook.com/privacy/policy)
*   [Cookie](https://engineering.fb.com/privacy)
*   [帮助](https://www.facebook.com/help)

为了帮助个性化内容、定制和衡量广告并提供更安全的体验，我们使用 Cookie。通过点击或导航该网站，您同意允许我们在 Facebook 及其外部通过 Cookie 收集信息。了解更多信息，包括可用的控制措施：[Cookie 政策](https://engineering.fb.com/privacy)

接受
