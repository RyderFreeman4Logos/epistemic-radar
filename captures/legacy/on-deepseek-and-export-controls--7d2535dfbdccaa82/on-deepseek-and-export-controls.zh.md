# Dario Amodei — 关于 DeepSeek 和出口管制的看法

**原文链接**: [https://darioamodei.com/post/on-deepseek-and-export-controls](https://darioamodei.com/post/on-deepseek-and-export-controls)

2025年1月

几周前，我曾[发文论证](https://www.wsj.com/opinion/trump-can-keep-americas-ai-advantage-china-chips-data-eccdce91)美国应对中国实施更严格的芯片出口管制。自那以后，中国AI公司 DeepSeek 成功推出了一款模型，至少在某些方面，它以更低的成本[接近了](https://techcrunch.com/2025/01/27/deepseek-claims-its-reasoning-model-beats-openais-o1-on-certain-benchmarks/)美国前沿 AI 模型的性能。

在这里，我不打算讨论 DeepSeek 是否对像 Anthropic 这样的美国 AI 公司构成威胁（尽管我确实认为，关于它们对美国 AI 领导地位构成威胁的许多说法被大大夸大了）[**[1](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:1) 1 在本文中，我不会对有关从西方模型进行“蒸馏”（distillation）的报道发表任何立场。在这里，我将直接采信 DeepSeek 的说法，即他们是按照论文中所述的方式进行训练的。**](https://darioamodei.com/on-deepseek-and-export-controls#fn:1)。相反，我将重点关注 DeepSeek 的发布是否动摇了对芯片出口管制政策的支持。我不认为它们动摇了这一基础。事实上，**我认为它们使得出口管制政策比一周前更具有关乎存亡的重要性**[2](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:2)
2 顺便提一下，我认为 DeepSeek 模型的发布显然对英伟达（Nvidia）不是坏事，其股价因此出现两位数（约17%）的下跌令人费解。与其对 AI 公司的影响相比，这一发布对英伟达不是坏事的论据更为清晰。但我这篇文章的主要目的是捍卫出口管制政策。

。

出口管制服务于一个至关重要的目标：让民主国家处于 AI 开发的最前沿。需要明确的是，这并不是回避美中竞争的方式。最终，如果美国和其他民主国家的 AI 公司想要获胜，就必须拥有比中国更好的模型。但我们不应该在不必要的情况下，将技术优势拱手让给中国共产党。

## AI 开发的三种动态

在我提出政策论点之前，我将描述 AI 系统的三种基本动态，理解这些动态至关重要：

1. **扩展定律（Scaling laws）**。AI 的一个特性——我和我的联合创始人早在 OpenAI 工作时就率先[记录了这一点](https://arxiv.org/abs/2001.08361)——即*在其他条件相同的情况下，扩大 AI 系统的训练规模会在一系列认知任务中全面带来平滑提升的结果*。例如，一个 100 万美元成本的模型可能解决 20% 的重要编程任务，1000 万美元的模型可能解决 40%，1 亿美元的模型可能解决 60%，依此类推。这些差异在实践中往往具有巨大的影响——另一个 10 倍的因素可能对应于本科生和博士生技能水平之间的差异——因此，各公司都在投入巨资训练这些模型。
2. **曲线位移（Shifting the curve）**。该领域不断涌现出各种大小创意，使过程更有效或更高效：这可能是对模型*架构*的改进（对当今所有模型都在使用的基础 Transformer 架构的微调），或者仅仅是在底层硬件上更高效地运行模型的方法。新一代硬件也具有同样的效果。这通常会产生[“曲线位移”](https://arxiv.org/abs/2311.15377)的效果：如果创新是一个 2 倍的“算力乘数”（Compute Multiplier, CM），那么它允许你用 500 万美元而不是 1000 万美元就在编程任务上获得 40% 的得分；或者用 5000 万美元而不是 1 亿美元获得 60% 的得分，等等。每家前沿 AI 公司都会定期发现许多这类 CM：经常是小的（约 1.2 倍），有时是中等的（约 2 倍），偶尔会有非常大的（约 10 倍）。由于拥有更智能系统的价值如此之高，这种曲线位移通常会导致公司在训练模型上[投入更多](https://epoch.ai/blog/how-much-does-it-cost-to-train-frontier-ai-models#:~:text=The%20cost%20of%20training%20frontier,a%20billion%20dollars%20by%202027.)，而不是更少：成本效率的提高最终完全致力于训练更智能的模型，仅受限于公司的财务资源。人们自然会被“首先某样东西很贵，然后它变便宜了”的想法所吸引——好像 AI 是一个质量恒定的单一事物，当它变便宜时，我们会使用更少的芯片来训练它。但重要的是*扩展曲线*：当它位移时，我们只是在曲线上移动得更快，因为曲线尽头的价值太高了。2020 年，我的团队发表了[一篇论文](https://cdn.openai.com/papers/ai_and_efficiency.pdf)，建议由于算法进步带来的曲线位移约为每年 1.68 倍。现在这个速度可能已经显著加快；它还没有考虑到效率和硬件的进步。我猜今天的数字大概是每年 ~4 倍。另一个……
3. **范式转移（Shifting the paradigm）**。每隔一段时间，被扩展的基础事物会发生一些变化，或者在训练过程中增加一种新型的扩展。从 2020 年到 2023 年，扩展的主要对象是*预训练模型*：在越来越多的互联网文本上训练的模型，上面仅覆盖极少量的其他训练。在 2024 年，使用*强化学习*（RL）来训练模型生成思维链（chains of thought）已成为扩展的新焦点。Anthropic、DeepSeek 和许多其他公司（也许最著名的是 OpenAI 在 9 月发布的 o1-preview 模型）发现，这种训练极大地提高了模型在某些特定的、可客观衡量的任务上的表现，如数学、编程竞赛，以及类似于这些任务的推理。这种新范式包括*首先*从普通类型的预训练模型开始，然后作为第二阶段使用 RL 来添加推理技能。重要的是，由于这种类型的 RL 是全新的，我们仍然处于扩展曲线的非常早期：所有参与者在第二阶段（RL 阶段）的投入金额都很小。投入 100 万美元而不是 10 万美元就足以获得巨大的收益。各公司现在正非常迅速地努力将第二阶段扩展到数亿和数十亿美元的规模，但至关重要的一点是，我们要理解我们正处于一个独特的“交叉点”，这里有一种处于扩展曲线早期的强大新范式，因此可以迅速获得巨大收益。

## DeepSeek 的模型

上述三种动态可以帮助我们理解 DeepSeek 最近发布的产品。大约一个月前，DeepSeek 发布了一个名为“[DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)”的模型，它是一个纯粹的*预训练模型*[3](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:3)
3 准确地说，它是一个预训练模型，带有在推理范式转移之前典型的极少量 RL 训练。

——即上述第 3 点中描述的第一阶段。然后上周，他们发布了“[R1](https://github.com/deepseek-ai/DeepSeek-R1)”，增加了第二阶段。虽然无法从外部确定这些模型的所有细节，但以下是我对这两次发布的最佳理解。

**DeepSeek-V3** 实际上是真正的创新，也是一个月前*本应*引起人们注意的东西（我们确实注意到了）。作为一个预训练模型，它在某些重要任务上的表现似乎[接近了](https://github.com/deepseek-ai/DeepSeek-V3)[4](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:4)
4 在一些非常狭窄的任务上它更强。

美国最先进模型的水平，同时训练成本大幅降低（尽管我们发现 Claude 3.5 Sonnet 尤其在其他一些关键任务上，如实际编程，仍然好得多）。DeepSeek 团队通过一些真正且令人印象深刻的创新实现了这一点，这些创新主要集中在工程效率上。在名为“键值缓存”（Key-Value cache）的管理方面，以及在使“混合专家模型”（mixture of experts）比以往推得更远方面，有着特别创新的改进。

然而，近距离观察是很重要的：

* DeepSeek 并没有“用 600 万美元[5](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:5)
5 这是 [DeepSeek 论文](https://arxiv.org/html/2412.19437v1)中引用的数字——我采信这一数字，并不怀疑这一部分，我质疑的是与美国公司模型训练成本的比较，以及训练特定模型的成本（即 600 万美元）与研发总成本（后者要高得多）之间的区别。然而，我们也无法完全确定这 600 万美元——模型大小是可验证的，但其他方面如 token 数量则不可验证。

 做了美国 AI 公司花费数十亿美元才做成的事”。我只能代表 Anthropic 发言，但 Claude 3.5 Sonnet 是一个中型模型，训练成本为几千万美元（我不会给出确切数字）。此外，3.5 Sonnet 的训练*并没有*以任何方式涉及更大或更昂贵模型（与某些传闻相反）。Sonnet 的训练是在 9-12 个月前进行的，而 DeepSeek 的模型是在 11/12 月训练的，虽然 Sonnet 在许多内部和外部评估中仍然显著领先。因此，我认为一个公平的说法是：“**DeepSeek 生产出了一个性能接近于比其早 7-10 个月的美国模型的模型，且成本降低了不少（但远没有人们暗示的那种比例）**”。
* 如果成本曲线下降的历史趋势是每年约 4 倍，这意味着在正常的业务过程中——在像 2023 年和 2024 年发生的那种历史成本下降的正常趋势中——我们预计现在会出现比 3.5 Sonnet/GPT-4o 便宜 3-4 倍的模型。既然 DeepSeek-V3 比那些美国前沿模型稍逊一筹——假设在扩展曲线上落后约 2 倍（我认为这对 DeepSeek-V3 相当慷慨了）——这意味着如果 DeepSeek-V3 的训练成本比一年前开发的当前美国模型低约 8 倍，那是完全正常的，完全符合“趋势”的。我不会给出一个具体数字，但从前一个小节可以清楚地看出，即使你采信 DeepSeek 的训练成本，他们充其量也只是符合趋势，甚至可能还没达到。例如，这还没达到最初 GPT-4 到 Claude 3.5 Sonnet 的推理价格差异（10 倍）那么陡峭，而 3.5 Sonnet 是比 GPT-4 更好的模型。**所有这一切都是为了说明 DeepSeek-V3 并不是一个独特的突破，也不是从根本上改变了 LLM 经济学的东西；它是持续成本降低曲线上的一个预期节点。这次的不同之处在于，第一家展示预期成本降低的公司是中国公司。** 这在以前从未发生过，具有地缘政治意义。然而，美国公司很快就会效仿——他们这样做并不是通过模仿 DeepSeek，而是因为他们也在实现通常的成本降低趋势。
* 无论是 DeepSeek 还是美国 AI 公司，拥有的资金和芯片都比他们用来训练旗舰模型的要多得多。额外的芯片被用于研发以产生模型背后的创意，有时也被用于训练尚未准备好（或需要尝试多次才能做对）的更大模型。据报道——我们无法确定是否属实——DeepSeek 实际上拥有 [50,000 块 Hopper](https://x.com/dylan522p/status/1859302712803807696) 代芯片[6](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:6)
6 在一些[采访](https://www.youtube.com/watch?v=uvMolVW_2v0&t=637s)中我曾说他们拥有“50,000 块 H100”，那是对报道的一个略微不准确的总结，我想在这里予以纠正。到目前为止最著名的“Hopper 芯片”是 H100（这是我当时假设所指的），但 Hopper 系列也包括 H800 和 H20，据报道 DeepSeek 拥有这三者的混合体，总计 50,000 块。这并不会改变太多的情况，但值得纠正。在讨论出口管制时，我会进一步讨论 H800 和 H20。

，我猜这在主要美国 AI 公司所拥有的数量级约 2-3 倍范围内（例如，这比 xAI 的“[Colossus](https://www.tomshardware.com/desktops/servers/first-in-depth-look-at-elon-musks-100-000-gpu-ai-cluster-xai-colossus-reveals-its-secrets)”集群少 2-3 倍）[7](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:7)
7 注：我预计随着出口管制的实施，下一代集群的这一差距将会大大增加。

。这 50,000 块 Hopper 芯片的成本约为 10 亿美元量级。**因此，DeepSeek 作为一个公司的总支出（不同于训练单个模型的支出）与美国 AI 实验室并没有巨大的差别。**
* 值得注意的是，“扩展曲线”分析有点过于简化了，因为模型在某种程度上是差异化的，具有不同的长处和短处；扩展曲线数字是一个粗略的平均值，忽略了许多细节。我只能谈论 Anthropic 的模型，但正如我上面暗示的那样，Claude 在编程和与人互动的精心设计风格方面表现极其出色（许多人将其用于个人建议或支持）。在这些以及一些其他任务上，DeepSeek 根本无法与之相比。这些因素并未出现在扩展数字中。

[**R1**](https://github.com/deepseek-ai/DeepSeek-R1) 是上周发布并引发公众极大关注的模型（包括英伟达股价约 [17% 的下跌](https://www.reuters.com/technology/chinas-deepseek-sets-off-ai-market-rout-2025-01-27/)），从创新或工程角度来看，它远不如 V3 有趣。它增加了训练的第二阶段——前一节第 3 点描述的强化学习——本质上是复制了 OpenAI 用 o1 所做的工作（它们似乎处于相似的规模并有相似的结果）[8](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:8)
8 我怀疑 R1 引起如此多关注的主要原因之一是，它是第一个向用户展示模型所表现出的思维链推理过程的模型（OpenAI 的 o1 只显示最终答案）。DeepSeek 证明了用户发现这很有趣。需要明确的是，这是一种用户界面的选择，与模型本身无关。

。然而，由于我们处于扩展曲线的早期部分，几家公司只要从一个强大的预训练模型开始，就有可能生产出这种类型的模型。在拥有 V3 的情况下生产 R1 可能是非常廉价的。因此，我们处于一个有趣的“交叉点”，这里暂时出现了几家公司都能生产出好的推理模型的情况。随着每个人在这些模型上进一步沿着扩展曲线向上移动，这种情况将迅速消失。

## 出口管制

所有这些都只是我主要关注话题的序幕：对华芯片出口管制。鉴于上述事实，我对局势的看法如下：

* 趋势正在持续，即公司在训练强大的 AI 模型上[投入越来越多](https://epoch.ai/blog/how-much-does-it-cost-to-train-frontier-ai-models#:~:text=The%20cost%20of%20training%20frontier,a%20billion%20dollars%20by%202027.)，即使曲线会周期性位移，且训练给定智能水平模型的成本迅速下降。只是训练越来越智能的模型所带来的经济价值是如此之大，以至于任何成本收益几乎立即就被*吞噬殆尽*——它们被重新投入到以同样的巨大预期成本制造更智能的模型中。如果美国实验室尚未发现 DeepSeek 开发的效率创新，它们很快就会被美国和中国的实验室应用，用以训练数十亿美元规模的模型。这些模型的表现将优于他们此前计划训练的数十亿美元模型——但他们仍然会投入数十亿美元。这个数字将继续上升，直到我们达到在几乎所有事情上都比几乎所有人类更聪明的 AI。
* 制造在几乎所有事情上都比几乎所有人类更聪明的 AI 将需要数百万块芯片，数百亿美元（至少），且最有可能发生在 2026-2027 年。DeepSeek 的发布并没有改变这一点，因为它们大致处于预期的成本降低曲线上，而这早已被计入这些计算中。
* 这意味着在 2026-2027 年，我们可能会进入两个截然不同的世界。在美国，多家公司肯定会拥有所需的数百万块芯片（成本为数百亿美元）。问题是中国是否也能获得数百万块芯片[9](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:9)
9 注意，中国自己的芯片在短时间内无法与美国制造的芯片竞争。正如我在[最近的评论文章](https://www.wsj.com/opinion/trump-can-keep-americas-ai-advantage-china-chips-data-eccdce91)中与 Matt Pottinger 共同撰写的：“中国最好的 AI 芯片——华为昇腾（Ascend）系列，性能显著低于美国英伟达公司生产的领先芯片。中国也可能没有足够的生产能力来跟上日益增长的需求。今天在中国境外没有一个值得注意的华为昇腾芯片集群，这表明中国正在努力满足其国内需求……”。

。
    * 如果他们能，我们将生活在一个*两极（bipolar）*世界，美中两国都拥有强大的 AI 模型，这将导致科学技术的极快进步——我称之为[“数据中心里的天才国家”](https://darioamodei.com/machines-of-loving-grace)。两极世界不一定能无限期地保持平衡。即使美中在 AI 系统上势均力敌，中国似乎也可能将更多的人才、资本和焦点转向该技术的军事应用。结合其庞大的工业基础和军事战略优势，这可能有助于中国在全球舞台上占据领先地位，不仅仅是在 AI 领域，而是各行各业。
    * 如果中国*不能*获得数百万块芯片，我们将（至少暂时）生活在一个*单极（unipolar）*世界，只有美国及其盟友拥有这些模型。目前尚不清楚单极世界是否会持久，但至少存在这样一种可能性：**因为 AI 系统最终可以帮助制造更智能的 AI 系统，暂时的领先地位可以转化为持久的优势**[10](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:10)
10 需要明确的是，这里的目标并不是剥夺中国或任何其他威权国家从非常强大的 AI 系统中获得的在科学、医学、生活质量等方面巨大的利益。每个人都应该能够从 AI 中受益。其目标是防止他们获得军事优势。

。因此，在这个世界上，美国及其盟友可能会在全球舞台上占据领先且长期的优势。

* 执行良好的出口管制[11](https://darioamodei.com/post/on-deepseek-and-export-controls#fn:11)
11 包含多个链接，因为已经进行了几轮。涵盖一些主要的行动：[一](https://www.reuters.com/article/technology/us-restricts-exports-to-chinese-semiconductor-firm-fujian-jinhua-idUSKCN1N328E/)，[二](https://www.federalregister.gov/documents/2022/10/13/2022-21658/implementation-of-additional-export-controls-certain-advanced-computing-and-semiconductor)，[三](https://www.axios.com/2023/10/17/biden-export-restrictions-ai-chips-china)，[四](https://www.bis.gov/press-release/biden-harris-administration-announces-regulatory-framework-responsible-diffusion)。

 是防止中国获得数百万块芯片的唯一手段，因此也是决定我们最终进入单极还是两极世界的最重要因素。
* DeepSeek 的表现并不意味着出口管制的失败。如上所述，DeepSeek 拥有中到大数量的芯片，因此他们能够开发并训练出强大的模型并不奇怪。他们在资源限制上并没有显著多于美国 AI 公司，出口管制也不是促使他们“创新”的主要因素。他们只是非常有才华的工程师，并展示了为什么中国是美国的重要竞争对手。
* DeepSeek 也不代表中国总是能通过走私获得所需的芯片，或者管制总是存在漏洞。我不认为出口管制的初衷是阻止中国获得几万块芯片。10 亿美元规模的经济活动可以被隐藏，但 1000 亿甚至 100 亿美元很难隐藏。一百万块芯片在物理上也可能难以走私。观察 DeepSeek 目前被报道拥有的芯片也很有启发性。根据 [SemiAnalysis](https://x.com/dylan522p/status/1883934275516654060) 的说法，这是 H100、H800 和 H20 的混合体，总计 5 万块。H100 自发布以来就已被出口管制禁止，所以如果 DeepSeek 拥有的话，一定是走私来的（注意英伟达[已声明](https://www.axios.com/2025/01/27/nvidia-shares-deepseek-china-ai) DeepSeek 的进步“完全符合出口管制”）。H800 在 [2022 年的第一轮出口管制](https://www.federalregister.gov/documents/2022/10/13/2022-21658/implementation-of-additional-export-controls-certain-advanced-computing-and-semiconductor)中是被允许的，但在 2023 年 10 月管制[更新](https://www.axios.com/2023/10/17/biden-export-restrictions-ai-chips-china)时被禁，因此这些很可能是在禁令前出货的。H20 在训练上效率较低，而在采样上效率较高——目前仍然被允许，尽管我认为它们应该被禁。所有这些都说明，出口管制实际上正在发挥作用并不断调整：漏洞正在被堵上；否则，他们很可能会拥有一个全由顶级的 H100 组成的集群。如果我们能足够快地堵住漏洞，我们或许能阻止中国获得数百万块芯片……

鉴于我对出口管制和美国国家安全的关注，我想澄清一点。我不把 DeepSeek 本身视为对手，目的也不是特别针对他们。在他们所做的采访中，他们看起来像是一群聪明、好奇的研究人员，只是想制造有用的技术。

但他们受制于一个犯有人权侵害、在全球舞台上表现激进的威权政府，如果他们能与美国在 AI 领域并驾齐驱，他们在这些行动中将更加无所顾忌。出口管制是我们防止这种情况发生的[最强大工具之一](https://www.rand.org/pubs/perspectives/PEA3776-1.html)，而认为技术变得*更强大*、*性价比更高*就是取消出口管制的理由，这种观点完全没有道理。

## 脚注

1. 1 在本文中，我不会对有关从西方模型进行“蒸馏”（distillation）的报道发表任何立场。在这里，我将直接采信 DeepSeek 的说法，即他们是按照论文中所述的方式进行训练的。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:1)
2. 2 顺便提一下，我认为 DeepSeek 模型的发布显然对英伟达（Nvidia）不是坏事，其股价因此出现两位数（约17%）的下跌令人费解。与其对 AI 公司的影响相比，这一发布对英伟达不是坏事的论据更为清晰。但我这篇文章的主要目的是捍卫出口管制政策。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:2)
3. 3 准确地说，它是一个预训练模型，带有在推理范式转移之前典型的极少量 RL 训练。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:3)
4. 4 在一些非常狭窄的任务上它更强。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:4)
5. 5 这是 [DeepSeek 论文](https://arxiv.org/html/2412.19437v1)中引用的数字——我采信这一数字，并不怀疑这一部分，我质疑的是与美国公司模型训练成本的比较，以及训练特定模型的成本（即 600 万美元）与研发总成本（后者要高得多）之间的区别。然而，我们也无法完全确定这 600 万美元——模型大小是可验证的，但其他方面如 token 数量则不可验证。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:5)
6. 6 在一些[采访](https://www.youtube.com/watch?v=uvMolVW_2v0&t=637s)中我曾说他们拥有“50,000 块 H100”，那是对报道的一个略微不准确的总结，我想在这里予以纠正。到目前为止最著名的“Hopper 芯片”是 H100（这是我当时假设所指的），但 Hopper 系列也包括 H800 和 H20，据报道 DeepSeek 拥有这三者的混合体，总计 50,000 块。这并不会改变太多的情况，但值得纠正。在讨论出口管制时，我会进一步讨论 H800 和 H20。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:6)
7. 7 注：我预计随着出口管制的实施，下一代集群的这一差距将会大大增加。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:7)
8. 8 我怀疑 R1 引起如此多关注的主要原因之一是，它是第一个向用户展示模型所表现出的思维链推理过程的模型（OpenAI 的 o1 只显示最终答案）。DeepSeek 证明了用户发现这很有趣。需要明确的是，这是一种用户界面的选择，与模型本身无关。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:8)
9. 9 注意，中国自己的芯片在短时间内无法与美国制造的芯片竞争。正如我在[最近的评论文章](https://www.wsj.com/opinion/trump-can-keep-americas-ai-advantage-china-chips-data-eccdce91)中与 Matt Pottinger 共同撰写的：“中国最好的 AI 芯片——华为昇腾（Ascend）系列，性能显著低于美国英伟达公司生产的领先芯片。中国也可能没有足够的生产能力来跟上日益增长的需求。今天在中国境外没有一个值得注意的华为昇腾芯片集群，这表明中国正在努力满足其国内需求……”。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:9)
10. 10 需要明确的是，这里的目标并不是剥夺中国或任何其他威权国家从非常强大的 AI 系统中获得的在科学、医学、生活质量等方面巨大的利益。每个人都应该能够从 AI 中受益。其目标是防止他们获得军事优势。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:10)
11. 11 包含多个链接，因为已经进行了几轮。涵盖一些主要的行动：[一](https://www.reuters.com/article/technology/us-restricts-exports-to-chinese-semiconductor-firm-fujian-jinhua-idUSKCN1N328E/)，[二](https://www.federalregister.gov/documents/2022/10/13/2022-21658/implementation-of-additional-export-controls-certain-advanced-computing-and-semiconductor)，[三](https://www.axios.com/2023/10/17/biden-export-restrictions-ai-chips-china)，[四](https://www.bis.gov/press-release/biden-harris-administration-announces-regulatory-framework-responsible-diffusion)。[↩](https://darioamodei.com/post/on-deepseek-and-export-controls#fnref:11)
