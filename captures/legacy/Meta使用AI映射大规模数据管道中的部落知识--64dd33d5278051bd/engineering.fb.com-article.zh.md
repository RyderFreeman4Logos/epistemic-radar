Title: Meta 如何利用 AI 映射大规模数据管道中的隐性知识

URL Source: https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/

Published Time: 2026-04-06T16:00:50+00:00

Markdown Content:
# Meta 如何利用 AI 映射大规模数据管道中的隐性知识 - Engineering at Meta

[跳过内容](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/#content)

# [![图像 1：Engineering at Meta](https://engineering.fb.com/wp-content/themes/code-fb-com/img/logo-meta.svg)](https://engineering.fb.com/ "Engineering at Meta")

搜索本站 ![图像 2](https://engineering.fb.com/wp-content/themes/code-fb-com/img/icon-search.svg)

*   [开源](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Open Source")
    *   [开源](https://engineering.fb.com/category/open-source/ "Open Source")
    *   [Meta 开源](https://opensource.fb.com/ "Meta Open Source")

*   [平台](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Platforms")
    *   [Android](https://engineering.fb.com/category/android/ "Android")
    *   [iOS](https://engineering.fb.com/category/ios/ "iOS")
    *   [Web](https://engineering.fb.com/category/web/ "Web")

*   [基础设施系统](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Infrastructure Systems")
    *   [核心基础设施](https://engineering.fb.com/category/core-infra/ "Core Infra")
    *   [数据基础设施](https://engineering.fb.com/category/data-infrastructure/ "Data Infrastructure")
    *   [开发基础设施](https://engineering.fb.com/category/developer-tools/ "DevInfra")
    *   [生产工程](https://engineering.fb.com/category/production-engineering/ "Production Engineering")
    *   [安全与隐私](https://engineering.fb.com/category/security/ "Security & Privacy")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/systems-infrastructure/ "Research Publications")

*   [物理基础设施](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Physical Infrastructure")
    *   [连接性](https://engineering.fb.com/category/connectivity/ "Connectivity")
    *   [数据中心工程](https://engineering.fb.com/category/data-center-engineering/ "Data Center Engineering")
    *   [网络与流量](https://engineering.fb.com/category/networking-traffic/ "Networking & Traffic")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/networking-connectivity/ "Research Publications")

*   [视频工程与 AR/VR](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Video Engineering & AR/VR")
    *   [视频工程](https://engineering.fb.com/category/video-engineering/ "Video Engineering")
    *   [虚拟现实](https://engineering.fb.com/category/virtual-reality/ "Virtual Reality")
    *   [研究出版物](https://research.facebook.com/publications/research-areas/augmented-reality-virtual-reality/ "Research Publications")

*   [人工智能](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/# "Artificial Intelligence")
    *   [机器学习应用](https://engineering.fb.com/category/ml-applications/ "ML Applications")
    *   [AI 研究](https://engineering.fb.com/category/ai-research/ "AI Research")
    *   [研究出版物](https://ai.facebook.com/results/?content_types%5B0%5D=publication "Research Publications")

*   [观看视频](https://engineering.fb.com/videos "Watch Videos")

 发布于 2026 年 4 月 6 日，分类：[开发基础设施](https://engineering.fb.com/category/developer-tools/)、[机器学习应用](https://engineering.fb.com/category/ml-applications/)
# Meta 如何利用 AI 映射大规模数据管道中的隐性知识

![图像 3](https://engineering.fb.com/wp-content/uploads/2026/04/Compass-Not-Enclycopedia-Hero.png)

 作者：[Krishna Ganeriwal](https://engineering.fb.com/author/krishna-ganeriwal/ "Krishna Ganeriwal 的文章")、[Plawan Rath](https://engineering.fb.com/author/plawan-rath/ "Plawan Rath 的文章")、[Ashwini Verma](https://engineering.fb.com/author/ashwini-verma/ "Ashwini Verma 的文章")

AI 编程助手非常强大，但其效果取决于对代码库的理解程度。当我们让 AI 代理处理 Meta 的一个大规模数据处理管道（该管道跨越 4 个代码库、3 种语言和 4100 多个文件）时，我们很快发现它们无法足够快地做出有用的修改。

我们通过构建一个“预计算引擎”解决了这个问题：由 50 多个专门的 AI 代理组成的集群系统地阅读每个文件，并生成了 59 个简洁的上下文文件。这些文件编码了此前仅存在于工程师脑海中的“隐性知识”（tribal knowledge）。结果是：AI 代理现在拥有了 100% 代码模块的结构化导航指南（此前仅为 5%，覆盖了三个仓库中的全部 4100 多个文件）。我们还记录了 50 多个“非显性模式”（non-obvious patterns），即*隐藏在代码背后的、并非显而易见的设计选择和关系*。初步测试显示，每项任务的 AI 代理工具调用次数减少了 40%。由于知识层与模型无关，该系统适用于大多数领先的模型。

该系统还具备自我维护能力。每隔几周，自动化作业会定期验证文件路径、检测覆盖范围差距、重新运行质量审查，并自动修复陈旧的引用。AI 不仅仅是这一基础设施的消费者，更是运行它的引擎。

## 问题所在：没有地图的 AI 工具

我们的管道采用“配置即代码”（config-as-code）模式：Python 配置、C++ 服务和 Hack 自动化脚本在多个仓库中协同工作。一个数据字段的接入（onboarding）会触及配置注册表、路由逻辑、DAG 组合、验证规则、C++ 代码生成和自动化脚本——这六个子系统必须保持同步。

我们已经构建了用于运营任务、扫描仪表盘、针对历史事件进行模式匹配以及提出缓解建议的 AI 系统。但当我们尝试将其扩展到开发任务时，系统崩溃了。AI 没有“地图”。它不知道两种配置模式对同一操作使用不同的字段名称（如果混淆了，会导致无声的错误输出），也不知道几十个“已弃用”的枚举值绝不能删除，因为序列化兼容性依赖于它们。

缺乏这些背景信息，代理只能不断猜测和探索，往往会生成虽然能够编译但存在细微错误的代码。

## 方法：在代理探索前先进行“教学”

我们使用了一个大上下文窗口模型和任务编排，将工作分为几个阶段：

*   两名“探索者”代理映射代码库；
*   11 名“模块分析师”阅读每个文件并回答五个关键问题；
*   两名“作家”生成上下文文件；
*   10 多个“评论家”环节运行三轮独立的质量审查；
*   四名“修复者”应用更正；
*   八名“升级者”优化路由层；
*   三名“提示测试员”验证五个角色下的 55 多个查询；
*   四名“补缺者”覆盖剩余目录；
*   三名最终“评论家”运行集成测试——单次会话中编排了 50 多个专门任务。

每名分析师针对每个模块回答的五个问题：

1.  该模块配置什么？
2.  常见的修改模式有哪些？
3.  哪些会导致构建失败的非显性模式？
4.  跨模块的依赖关系是什么？
5.  代码注释中埋藏了哪些隐性知识？

第五个问题挖掘出了最深层的见解。我们发现了 50 多个非显性模式，例如隐藏的中间命名约定：管道的一个阶段输出一个临时字段名，而下游阶段会将其重命名（引用错误的名称会导致代码生成无声失败）；或者“仅限追加”的标识符规则：删除一个“已弃用”的值会破坏向后兼容性。这些此前从未被记录下来。

## 我们的成果：指南针，而非百科全书

![图像 4](https://engineering.fb.com/wp-content/uploads/2026/04/AI-Pre-Compute-Engine.png)

每个上下文文件都遵循我们所谓的“指南针而非百科全书”原则——包含 25-35 行（约 1000 个 token），分为四个部分：

1.  快速命令（可复制粘贴的操作）。
2.  关键文件（你真正需要的 3-5 个文件）。
3.  非显性模式。
4.  参见（交叉引用）。

没有任何冗余，每一行都有其价值。所有 59 个文件加起来占用的空间不到现代模型上下文窗口的 0.1%。

在此基础上，我们构建了一个编排层，根据自然语言自动将工程师路由到正确的工具。输入“管道是否健康？”，它会扫描仪表盘并与 85 多个历史事件模式匹配。输入“添加一个新的数据字段”，它会生成带有分阶段验证的配置。工程师描述问题，系统解决其余部分。

系统每隔几周自我刷新一次，验证文件路径、识别覆盖缺口、重新运行评论代理并自动修复问题。过时的上下文比没有上下文更糟糕。

除了单个上下文文件外，我们还生成了跨仓库的依赖索引和数据流图，显示更改如何在仓库间传播。这使得“X 依赖于什么？”从需要扫描多个文件的探索（约 6000 个 token）转变为单次图形查询（约 200 个 token）——在“配置即代码”中，一个字段的更改会波及六个子系统。

## 结果

**指标****之前****之后**
AI 上下文覆盖率~5% (5 个文件)**100% (59 个文件)**
带 AI 导航的代码库文件数~50**4,100+**
记录的隐性知识0**50+ 非显性模式**
测试的提示（核心通过率）0**55+ (100%)**

在针对我们管道的六项任务初步测试中，使用预计算上下文的代理在每项任务中使用的工具调用和 token 减少了约 40%。此前需要约两天研究并咨询工程师的复杂工作流指导，现在约 30 分钟即可完成。

质量是不可逾越的底线：三轮独立的评论代理将评分从 3.65 提高到了 4.20（满分 5.0），且所有引用的文件路径均经过验证，零幻觉。

## 挑战关于 AI 上下文文件的传统观点

最近的[学术研究](https://arxiv.org/abs/2602.11988)发现，AI 生成的上下文文件实际上降低了代理在知名开源 Python 代码库上的成功率。这一发现值得深思，但它有一个局限性：它是针对模型在预训练阶段已经“了解”的代码库（如 Django 和 matplotlib）进行评估的。在这种情况下，上下文文件是冗余的噪音。

我们的代码库则完全相反：它是私有的“配置即代码”，包含任何模型训练数据中都不存在的隐性知识。三项设计决策帮助我们避免了研究中指出的陷阱：文件简洁（约 1000 个 token，而非百科全书式的总结）、可选（仅在相关时加载，而非始终开启）以及质量把关（多轮评论代理审查加自动化自我升级）。

最有力的论据是：没有上下文，代理会耗费 15-25 次工具调用进行探索，遗漏命名模式，并产生细微错误的代码。不提供上下文的成本明显更高。

## 如何将其应用到你的代码库

这种方法并非仅适用于我们的管道。任何拥有大型私有代码库的团队都能从中受益：

1.  **识别你的隐性知识差距**。AI 代理在哪些地方最容易失败？答案通常是领域特定的约定和未记录的跨模块依赖。
2.  **使用“五个问题”框架**。让代理（或工程师）回答：它做什么、如何修改、什么会破坏它、它依赖什么以及有哪些未记录的信息？
3.  **遵循“指南针，而非百科全书”原则**。将上下文文件控制在 25-35 行。可执行的导航胜过详尽的文档。
4.  **构建质量门禁**。使用独立的评论代理对生成的上下文进行评分和改进。不要信任未经审查的 AI 输出。
5.  **自动化保持新鲜感**。过时的上下文害处比没有更大。建立定期验证和自我修复机制。

## 下一步计划

我们正在将上下文覆盖范围扩展到 Meta 数据基础设施的其他管道，并探索上下文文件与代码生成工作流之间的更紧密集成。我们还在研究自动化刷新机制是否不仅能检测过时的上下文，还能检测近期代码审查和提交中形成的新兴模式和新的隐性知识。

这种方法将未记录的隐性知识转化为结构化的、AI 可读的上下文，并且这种优势会随着之后的每一项任务而不断累积。
