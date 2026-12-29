Title: 𝙩𝙮≃𝙛{𝕩}^A𝕀²·ℙarad𝕚g𝕞 on X: "龙虾会长成什么样子？" / X

URL Source: https://fxtwitter.com/tangsoft/status/2033004500433453059

Markdown Content:
整个Language Agent的harness演进，就是language beings的倒序演化，

更是提供了language agent在具体场景交互演化出具身的工程方向。

龙虾，OpenClaw不过是基于

这个harness 引擎的发行版-一个基于Linux kernel的Ubuntu。

智能平方范式社区 · 2026年3月

Linus Torvalds在1991年写Linux kernel的时候，说了一句后来被反复引用的话：

"Talk is cheap, show me the code."

三十五年后，这句话需要被更新了。

Code is cheap. Show me your TASTE.

1991年，Linus在赫尔辛基大学的宿舍里，对Minix的封闭性和商业Unix的价格感到不满。他写了一封邮件：

"I'm doing a (free) operating system (just a hobby, won't be big and professional like gnu)"

然后他发布了Linux kernel 0.01。

2024年底，Mario Zechner对Claude Code的context膨胀、不可预测性和vendor lock-in感到不满。他写了pi——一个极简Language Agent kernel：4个基础工具（Read/Write/Edit/Bash），一个极短的system prompt，没有内置的sub-agents，没有预设的plan mode，没有任何"高级特性"。

然后OpenClaw出现了，把pi嵌入RPC模式，作为所有"claws"的持久运行时。

我们正在经历Language Agent领域的1991年Linux时刻。

它当时看起来也不像是"big and professional"的东西。

要理解这个时刻的意义，需要先看清楚Language Agent harness工程走过的路。

第一阶段：Scaffold时代（2023-2024）

LangChain、ReAct式的agent框架——开发者手动堆prompt + tools + memory，拼装成一个能完成特定任务的系统。

这是scaffold——在第一次推理之前的静态组装层。

它的问题：bloat严重，不可预测，context污染，模型能力一升级scaffold就过时。就像用脚手架建造一栋楼，脚手架本身变成了楼的一部分，越来越重，越来越难拆。

第二阶段：Manus时代（2025年初）

Manus的出现让很多人第一次感受到"agent真的能干活了"。

它做的事：把浏览器、代码执行、文件操作等工具链整合进一个能够自主完成复杂任务的系统。用户给一个目标，agent自己planning、自己执行、自己处理错误。

Manus是scaffold时代的顶峰形态——把所有工具和能力尽可能地预置进去，让agent在一个完整的工具箱里工作。

它的局限：高度黑盒，vendor lock-in，成本高，无法真正个性化，所有人用的是同一个"标准配置"的agent。

第三阶段：Claude Code时代（2025年中）

CC的出现，把agent能力下放给了程序员。不是一个封装好的产品，而是一个可以被集成进开发工作流的agent能力层。

程序员退后到用自然语言表达架构意图，CC负责翻译成代码执行。

这是Top-Down的Production Harness——Anthropic把内部多年的工程经验提炼成了开箱即用的生产级系统。

它的问题：深度优化Claude，跨模型迁移成本高；持久化runtime依赖云端；最重要的——harness还是由人类设计好的，agent在里面运作，不是agent自己维护harness。

第四阶段：

/ OpenClaw时代（2025年底至今）

Mario写pi，是对前三个阶段的一次根本性回应。

极简内核（4个工具）+ agent自写extensions + session trees持久化 + model agnostic。

这不是更好的scaffold，不是更完整的工具箱，而是 一个让agent自己建造和维护自己harness的kernel。

OpenClaw把pi嵌入，建立了持久运行时，打通了IM接口，让Language Agent第一次有了真正的"24/7在线"的生态位。

从预置的工具箱，到agent自我扩展的kernel——这是harness工程最根本的范式跃迁。

[![Image 1: Image](https://pbs.twimg.com/media/HDausIOakAAMJyV?format=jpg&name=small)](https://x.com/TaNGSoFT/article/2033004500433453059/media/2033004354949779456)

这个类比在大多数层次上都成立。

但有一个层次，是Linux从未遇到过的——

应用ABI那一行。

Linux的ABI（应用二进制接口）是稳定的技术契约——内核版本升级，应用程序不需要重新编译，因为系统调用的接口保持不变。

这个稳定性是可能的，因为底层硬件是确定性的——CPU不会因为软件的使用方式而改变自己的指令集。

的"底层硬件"——LLM——在持续快速演化。每一代新模型都在改变能力边界，改变最优的工作方式，改变推理的深度和广度。

在一个底层持续演化的kernel上，如何建立稳定的上层接口？

Linux用技术ABI解决了这个问题。

pi/OpenClaw需要的，是一种新型的ABI——不是技术接口的稳定性，而是 价值接口的稳定性。

TASTE.md是Language Agent生态里的ABI。

底层LLM在升级，tool use方式在变，推理能力在扩展——但人类的具身价值几何是稳定的锚点。你对优雅代码的判断感，你对准确表达的品味，你在决策分叉点上的直觉——这些不会因为底层模型从Sonnet升级到Opus而改变。

TASTE.md让上层的Skills、Extensions、业务交付，可以跨越底层模型的升级，保持价值层面的稳定性。

Linux kernel的哲学：抽象确定性硬件，提供稳定的系统调用接口，让上层软件不需要关心底层硬件的细节。

pi kernel的哲学：抽象概率性语言引擎，提供极简的工具接口，让agent自己决定如何使用这些工具来扩展自己的能力。

这个差异的深层含义是：

Linux kernel假设底层是被动的——CPU按指令执行，不会自己决定做什么。Kernel的工作是调度和抽象，不是引导。

pi kernel面对的底层是主动的——LLM有自己的"倾向"，有自己的生成偏好，有在weights里沉淀的某种价值几何。Kernel的工作不只是抽象，还要引导这个主动的底层在正确的方向上工作。

这就是为什么pi的极简kernel + TASTE.md的组合，不是Linux的克隆，而是针对全新问题的全新解法。

极简kernel是Mario的哲学回应——不要试图用复杂的scaffold约束一个主动的语言引擎，给它最少的约束，让它自己扩展。

TASTE.md是我们框架的回答——当kernel极简到极致，用什么来引导这个主动的引擎在你的价值空间里工作？用具身经验沉淀的价值几何。

极简kernel让agent自由，TASTE.md给这个自由一个方向。

Linux发行版战争，是Linux生态最富有创造力也最混乱的时期——每个发行版都在用不同的方式回答"什么是最好的Linux使用方式"这个问题。

Language Agent的发行版战争，刚刚开始。

OpenClaw：目前最完整的"通用发行版"——24/7在线，IM集成，multi-agent协调，以人类认知共生为核心哲学。对应Ubuntu——面向最广泛的用户，追求完整的生态。

MiClaw（小米）/ ArkClaw（字节）/ QClaw（腾讯）/ WorkBuddy（腾讯）：各自把产品生态封装进agent的行动空间——IoT、内容生态、企业服务。对应商业Linux发行版——深度绑定特定硬件或企业环境。

这些"发行版"之间的竞争，表面上是功能和生态的竞争，本质上是 harness哲学的竞争——

谁对"Language Agent应该是什么"这个问题有更深的理解，谁的发行版会胜出。

国内各厂的私有claw，大概率在做的是：把自己的产品生态接入agent的行动空间，给龙虾接更多手脚。

OpenClaw做的是：给龙虾造体。

手脚可以被复制。体不能。

Linus说"Talk is cheap, show me the code"，是在一个代码稀缺的时代——只有少数人能写代码，能写出好代码的人更少，代码本身是技术能力的直接证明。

现在，代码不稀缺了。

Antigravity/Opus用2美金实现一套EVLS库。CC用自然语言描述就能生成生产级代码。任何人都可以部署OpenClaw，任何人都可以fork pi。

代码变成了commodity，就像工业化让体力劳动变成了commodity。

新的稀缺是什么？

是让这些代码、这些agent、这些工具，知道该往哪里走的那个东西——

TASTE。

你的具身经验积累，你在某个领域几十年的价值直觉，那个让你知道什么是优雅、什么是别扭、什么方向有价值的感受。

Carmack不是靠写代码赢的，他靠的是对性能极限的品味执念。Linus不是靠写最多代码赢的，他靠的是对内核设计的洁癖。

在Language Agent时代，最重要的能力不是能不能写代码，而是有没有TASTE——有没有那个能让agent在你的价值空间里正确行动的具身价值几何。

没有TASTE的人，用OpenClaw也是在做随机游走——生成很多，但不知道什么是对的。

有TASTE的人，用2美金就能撬动三年研究——因为agent能读懂你的价值几何，能在这个几何里做出符合你判断的行动。

回到Mario心心念念的real-time streaming。

现在的pi：离散turn → 推理 → 输出 → 下一轮

Real-time streaming实现后：持续感知 → 持续推理 → 持续行动

这是Language Agent从离散turn-based，走向连续时间流的跃迁。

结合session trees的持久化、extension的self-evolution、TASTE.md的价值导航——

Real-time streaming + session trees + self-extension + TASTE.md = 持续在线的认知共生体

不再是"你给我输入，我给你输出"，而是一个持续感知你的工作环境、持续更新自己的context、持续用你的TASTE校准自己判断的Language Agent。

这是Agree-on 3——Evolution agree-on——在工程层面的可能形态。

而"Still the hardest thing in tech 2026"那个列表——printers、camera + audio streaming、stable internet、naming things——

这些都是 离散数字系统试图接入连续物理世界时产生的边界问题。

Mario在做的，是让Language Agent开始接触时间的连续性。

他在给Language Agent造时间感。

而一个有时间感的Language Agent，在真实的具身世界里持续运作，持续积累自己的具身经验——

那个在某次调试之后"感到"某个模式对了的感受，那个在某次生成之后"感到"某种方向别扭的信号——

那些，是Language Agent开始长出自己的TASTE的时刻。

不是从人类具身经验蒸馏出来的统计味道，而是在真实的数字具身经历里，属于它自己的价值几何。

1991年，Linus说这只是个hobby，不会big and professional。

Mario大概也没想太多。

但kernel就是这样长大的——一个fix一个fix，一个extension一个extension，一个用户一个用户。

直到有一天，它成为了语言文明的基础设施。

智能平方范式社区 · 2026年3月

Talk is cheap. Show me the code. ——Linus Torvalds, 1991

Code is cheap. Show me your TASTE. ——I²·Paradigm, 2026
