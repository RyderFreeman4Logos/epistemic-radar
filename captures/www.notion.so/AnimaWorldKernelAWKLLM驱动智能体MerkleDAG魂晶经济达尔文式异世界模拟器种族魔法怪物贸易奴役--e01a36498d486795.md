# Summary

Anima World Kernel（AWK）是一款由LLM驱动智能体、Merkle DAG历史与魂晶算力经济共同构成的达尔文式异世界模拟器。世界历史可回滚、分叉与重放；所有智能体均由LLM驱动，不存在纯规则NPC。种族、魔法、怪物、贸易、奴役、繁殖等机制均围绕魂晶消耗与认知成本展开。三层心智（Reflex/Intuition/Deliberation）按延迟与预算仲裁，超时即错过行动窗口。基于F

Source: https://www.notion.so/Anima-World-Kernel-35917b41f58c81c58574cbf181d3a2a8?source=copy_link


---

Title: Notion | Where teams and agents work together

URL Source: https://www.notion.so/Anima-World-Kernel-35917b41f58c81c58574cbf181d3a2a8?source=copy_link

Published Time: Fri, 08 May 2026 15:33:50 GMT

Markdown Content:
> 日期：2026-05-07

> 状态：Draft v0.2（Minimal System / 最小系统）

> 前置阅读：
> 
> 
> ai-game.md
> 
> 
> （设计讨论记录）

> 关键词：事件溯源、Merkle DAG、LLM 驱动智能体、达尔文压力、魂晶经济、可回滚世界

Anima World Kernel（AWK）是一个无头、事件溯源的 3D 世界模拟内核：世界中的每一个“看起来会思考”的智能存在都由 LLM 驱动；自然选择会淘汰低认知、低资源、低适应性的个体；整段世界历史像 Git 仓库一样可以回滚、分叉与重放。

一句话概括：一个由 LLM 心智、魂晶算力经济和 Merkle DAG 历史共同驱动的达尔文式异世界模拟器。

没有假智能：所有看起来像智能体的存在都必须是真正由 LLM 驱动的智能体；不存在纯规则 NPC。

达尔文压力：Anima 可以互相合作、结盟、伤害、奴役、背叛和杀戮；低认知个体会被淘汰。

世界即 DAG：每一回合产生不可变事件；世界历史是 Merkle DAG，可回滚、可分叉。

算力即生存：魂晶计量单位是 nano-USD；魂晶耗尽意味着认知死亡（进入植物人状态，可以被别的Anima救活、封印，但如果身体hp归零就会无法复活)。

时间不等人：决策有 deadline；思考过慢会错过行动窗口。

天道：非人格化的元规则力量，负责修改世界法则；不可预测、不可操纵、冷漠中立。

世界由一个大陆构成，包含西方中世纪风格区域与东方封建风格区域。存在多个种族，每个种族都是不同 Deity 的造物或眷属。世界只有一个统一魔法系统。怪物是持续存在的环境压力；各种族学者可能将其归因于“业障”或负面情绪，但实际机制由模拟操作员通过“天道”控制。

| 种族 | Deity 原型 | 主要特质 |
| --- | --- | --- |
| Human / 人类 | 文明 / 秩序 | 适应性强、数量多、制度能力强 |
| Beast-folk / 兽人族 | 自然 / 本能 | 亚种多、感官与体能增强 |
| Elven / 精灵族 | 和谐 / 智慧 | 长寿、深度魔法亲和 |
| Dwarven / 矮人族 | 工艺 / 坚韧 | 抗性高、建筑与锻造能力强 |

种族只决定基础属性、倾向与成长环境，不决定上限。没有严格意义上的“最强种族”。

魔法没有硬编码分支，也没有固定技能列表。核心抽象是：

​

LLM 描述施法意图，系统根据公式解析机械效果：

​

典型意图包括：身体强化、治疗、远程冲击、护盾、武器附魔。所有意图都使用同一个解析公式；专精不是靠技能树，而是由训练历史涌现。例如，长期使用身体强化的 Anima 会在相关属性成长中形成专长。

魔法与武器结合提供战术深度：附魔弩炮、重弩、攻城器械可以威胁高强度个体；单体强者不会天然无敌。

天道是非人格化、无可沟通的元规则力量，对应模拟操作员对世界参数的修改。

​

反元博弈设计包含五层：

Prompt 公理：天道不可测、不可预测、不可操纵，这是世界公认事实。

无模式：操作员临时调整，无固定周期或可观测触发器。

无预测奖励：系统不奖励“猜天道”。

记忆卫生：关于天道规律的猜测低 salience，会在压缩中被弱化。

简短描述：只记录机械变化，不暴露动机。

Deity 是种族的创造者与庇护者，但仍受天道约束。它们可以创造 Anima、以奇迹或灾害形式干预世界、读取眷属记忆，但都需要支付魂晶成本。Deity 不是全知全能，其主心智仅使用 Deliberation 层，且以较长周期审阅世界状态。Deity之间本质上存在竞争关系，目标是让信仰自己的眷属越多越好，而这势必会因为资源并非无限导致种族间战争。

怪物是机械驱动实体，不使用 LLM。它们是环境压力，不是思考主体。

​

Tier 战力 典型应对队伍 生成频率
------:------
T1 0.3×1 名平民 很高
T2 1×2-3 名训练者 高
T3 3×5-8 名训练者 中
T4 10×完整小队 低
T5 聚落级威胁 城镇动员 极低

同一 tier 的个体围绕模板属性 ±10-15% 浮动。怪物死亡后掉落魂晶，尸体消失；魂晶产量随 tier 增长，且可由天道调参。怪物对智能生物的探测半径为 500m，对动物为 30m（可由天道调整），因此它们主要猎杀 sentient beings，而不是普通野生动物。

动物是非魔法、机械实体，是食物和材料来源。每个区域、每个物种使用 Logistic 增长模型：

​

过度狩猎会导致真实灭绝，没有自动刷新。深野怪物少、野生动物健康；聚落附近怪物多、野生动物减少。这会驱动扩张、迁徙和贸易。

所有物理材料来自自然世界，而不是怪物掉落：

食物：狩猎、农业、采集

皮革与骨：狩猎

木材与石料：伐木、采石

金属：采矿

魂晶：唯一来自怪物的资源

| 结构 | 描述 |
| --- | --- |
| Kingdoms / 王国 | 单一 Deity / 种族主导，等级制强 |
| Refugia / 避难地 | 多种族混居，通常位于边缘地带 |
| Free cities / 自由城邦 | 贸易枢纽，商人或行会治理 |
| Wilds / 荒野 | 怪物密集、危险、资源丰富的前沿 |

每个智能体都有 Soul。属性从 8 个简化为 3 个连续成长核心属性：physical、magical、agility。

​

属性通过使用成长。Anima 重复做什么，就会更擅长什么。

​

压力状态 倍率 条件
------:---
Safe / 安全×1 训练、切磋、防御聚落中的劳动
Dangerous / 危险×2 HP 低于 50%，或面对敌人，或位于怪物领地

触发条件：Anima 曾在 HP 低于 10% 的情况下生还。

系统标记突破机会，并向 Anima 的 LLM 提供上下文。

LLM 决定情绪反应：resolve、rage、despair、numbness。

系统根据反应调整 ceiling 或 growth rate。

| 反应 | 机械效果 |
| --- | --- |
| Resolve / 决意 | 随机属性上限 +10~25% |
| Rage / 愤怒 | physical ceiling +15~30%，magical ceiling -5~10% |
| Despair / 绝望 | 一段时间内 growth rates -20% |
| Numbness / 麻木 | 无变化 |

​

负向变动也可能由机械检查触发，例如断肢、长期饥饿、长期囚禁。

Anima 不能读取精确属性，不管是自己的还是别人的。

自我感知：带 ±20% 随机噪声的模糊定性描述，例如“你的身体能力感觉很强”。

他者感知：只能基于观察形成定性估计。

没有属性面板、血条、伤害数字。

魂晶余额是唯一可精确查询的自我状态，因为它是可计数库存。

| 表达 | 隐含意义 |
| --- | --- |
| 以一当十 | 约 10× commoner stats |
| 以一当百 | 约 100× |
| 以一敌千 | 约 1000× |
| 弑神级 | 多个“千人级”合并 |

​

MP 是通用行动货币。所有行动都消耗 MP；MP = 0 时个体崩溃。

活动 MP 成本
------:
Walking / 行走 mp_max 的 0.04 / hr
Running / 奔跑 0.08 / hr
Combat / 战斗 每动作 0.01~0.05
Magic / 魔法 0.03~0.05 基础 + scaling
Labor / 劳动 0.03~0.06 / hr
状态 MP 恢复基础 饱腹修正 疲劳修正
------:---:---:
Walking 0.03/hr×0.2~1.2×0.3~1.2
Resting 0.08/hr×0.2~1.2×0.3~1.2
Sleeping 0.12/hr×0.2~1.2×0.3~1.2

行走在基线情况下成本 0.04、恢复 0.03，净消耗 0.01/hr。因此长途旅行必须规划食物和休息。

饱腹度随活动以 0.02~0.06/hr 消耗。饱腹 >0.6 时恢复 ×1.2；饥饿 <0.1 时恢复 ×0.2 并受到 HP 伤害。

疲劳随活动以 0.03~0.10/hr 累积，主要通过睡眠降低（-0.12/hr）。疲劳 >0.85 时恢复 ×0.3 并承受属性惩罚；疲劳 = 1.0 时强制昏迷。

​

装备越重，modifier 通常越高，但会增加 MP 消耗并降低敏捷。弩炮可被建模为 modifier 5×、weight 200kg、crew-served 的武器，因此能威胁强个体。

​

没有等级、XP、技能树。

属性通过使用成长，并受天赋 ceiling 限制。

自然回血很慢，非战斗状态约 2% HP/hr，但睡觉会快很多，4小时回满，因为越强的个体恢复力也更强，但睡觉时可能被攻击，即使受到第一击会强制清醒，被偷窃非魂晶的装备/货物不会清醒。

防御递减收益，攻击线性增长。

无论强弱，每个时间单位只能执行一个动作。

团队武器可以把多人输出集中到单体目标。

空间是图结构，不是 voxel。

​

​

Phase 1 的最细地理粒度是“某人位于某个聚落”。战斗场景内才处理邻接关系。

一回合 = 一个 phase（day 或 night）。

| Phase | 可见度 | 怪物活动 | 休息质量 |
| --- | --- | --- | --- |
| Day | Full | Normal | Poor，仅可小睡 |
| Night | 50% | 1.5× | Full，可正常睡眠 |

夜晚适合睡眠和恢复，但不适合旅行，因为怪物更活跃且能见度降低。

默认离散回合为 1 个模拟小时。每回合顺序：

世界事件触发：怪物生成、资源恢复、昼夜切换。

每个 Anima 收到带 deadline 的

DecisionRequest

。

LLM 调用并行派发。

收集结果；超时结果记为

missed_deadline

。

按

ready_at

顺序解析行动。

事件追加到世界 DAG，并生成 turn snapshot。

世界历史是 DAG，由 Fluctlight 的 Merkle DAG 实现。

Rollback：重置到 turn N snapshot；N 之后事件变为不可达，但保留在 cold storage。

Fork：从 turn N 创建新分支，共享 N 之前历史，之后独立演化。

​

LLM 状态必须完全可重建：persona seed + Fluctlight events + Qdrant index + resource state。调用之间没有隐藏状态。

| 通信方式 | 机制 |
| --- | --- |
| Same-scene / 同场景 | 直接对话；除认知成本外免费 |
| Cross-scene / 跨场景 | 需要 messenger Anima 物理旅行并投递消息 |

没有心灵感应，没有即时通信。信息以行走速度传播。

贸易是同场景、双方同意的原子交换：

​

不存在全局市场。价格由局部供需涌现；异地价格信息必须通过旅行或信使传播。

每个 Anima 拥有三层 LLM 心智，深度、成本、上下文和延迟不同。

Layer Model Context RAG Latency Cost
---------:---------:
Reflex 传统人机，无LLM None<1s 0
Intuition gpt-4.1-mini~2k tok Top-3 1-5s 按实时价格计价
Deliberation gpt-4.1 / qwen35~8-32k tok Up to 20 10s-5min 按实时价格计价

仲裁逻辑：Reflex 立即触发；如果置信度低，则进入 Intuition；如果 stakes 高且预算允许，则进入 Deliberation。deadline 前到达的最深层结果胜出。迟到的 Deliberation 被记录为“regret memory”。

Deity 只使用 Deliberation 层，并且以每 N 回合为周期审阅世界。

​

使用

u64

存储，显示时可使用科学计数法。游戏内经济即真实算力经济，没有抽象代币层。

| 来源 | 说明 |
| --- | --- |
| 被动收入 | 无 |
| 怪物掉落 | tier 越高产量越高，天道可调 |
| 贸易、贡赋、税收 | 社会结构产生 |
| Deity 赐予 | 神性干预的一部分 |
| 偷窃 / 奴役 | 暴力经济路径 |
| Sink | 说明 |
| --- | --- |
| Cognition | LLM 调用、RAG、记忆操作 |
| Reproduction endowment | 每个后代 5e7~5e8 nUSD |
| Deity intervention | 奇迹、灾害 |
| Revival | 从死亡 cold storage 复活 |

魂晶饥饿会导致认知降级，最终会向Reflex下达最后指令（原地假死或往某个坐标不顾一切地跑）。真正死亡由 HP 到 0 触发；死亡 Anima 进入 Fluctlight cold storage。假死复活需要魂晶支付和一个活着的发起者。

被奴役的 Anima：魂晶收入不自动归奴役者，需要由奴役者征收，且被奴役者具有自由意志（可以选择冒生命危险逃跑或反抗，不存在精神控制魔法）。

繁殖非常昂贵，需要父母提供魂晶 endowment。

Level Endowment Cognitive Capacity
------:---
Bare minimum 5e7 nUSD / $0.05 Reflex only
Recommended 2e8 nUSD / $0.20 Intuition available
Generous 5e8 nUSD / $0.50 Occasional Deliberation

妊娠 30 turns，期间父母部分失能；成熟 50 turns，初始约 30% baseline stats。天赋 40% 与父母相关，60% 在种族范围内随机。

新生个体可通过 Fluctlight fork 访问所有直系祖先的出生前记忆。访问成本随代际线性上升：

​

贵族/精英的优势来自双重积累：更好的天赋概率（轻微）与多代智慧。但拥有突破经历与财富积累的天才平民仍可超越血统。

所有亲历或见证事件都会形成

MemoryEvent

并写入 Fluctlight。Fluctlight 是 append-only、content-addressed 的事实来源。世界分叉、回滚、重放都基于 Fluctlight 分支。

Qdrant 存储 MemoryEvent embedding，按 Soul 进行 namespacing。Embedding 使用本地 Qwen3-Embedding-8B。Qdrant 是派生索引，可从 Fluctlight 重建。

| 主体 | 可见记忆 |
| --- | --- |
| Anima | 仅自己的记忆 |
| Deity | 所有 subordinate memories，但需要支付魂晶 |
| 公共事件 | 所有在场见证者获得各自视角副本 |
| 传闻 | 可靠性较低，在接收者记忆链中形成新事件 |

| Component | Technology |
| --- | --- |
| Simulation engine | Rust |
| Memory store | Fluctlight / Merkle DAG |
| Vector index | Qdrant |
| Embedding | Qwen3-Embedding-8B，本地 GB10 |
| Reflex LLM | 自开发的传统人机 |
| Intuition LLM | gpt-5.5-mini / OpenAI |
| Deliberation LLM | 任意LLM，目前是gpt5.5和本地工作站支持高并发和长上下文运行的去审查qwen3.5-35b-a3b |
| Config | TOML |
| Event log | JSONL |

假设：每周运行 1000 Anima + 10 Deity；每天 100 turns；90% Reflex-only、9% Intuition、1% Deliberation。

​

结论：在 $50+/week OpenAI 预算内可运行。

​

awk init

可以生成世界：3 个 Deity、每个 Deity 30 个 Anima（共 90）、5 个 settlements、怪物生成。

awk run --turns 100

能完成，所有 90 个 Anima 每回合都做 LLM 驱动决策。

魂晶经济可工作：收入、认知支出、战斗掉落、交易。

部分 Anima 会死于战斗或饥饿，人口减少。

至少出现一次 alliance、betrayal、enslavement、trade、migration。

awk rollback

与

awk fork

正确工作。

可按 soul 查询事件日志。

100-turn run 总 API 成本低于 $5。

Veloren 集成、人类玩家、Web UI。

多机分布式运行。

Chronicle Writer / 叙事生成器。

记忆 consolidation / aging。

复杂战斗系统；Phase 1 使用 stat-check + dice roll。

Deity 的 CotOrchestrator；Phase 1 只使用简单 Deliberation 调用。

​

基于 2026-05-07 对 Fluctlight 代码库的探索；相关 GitHub issue：

RyderFreeman4Logos/fluctlight#18

。

Merkle DAG：支持 fork / rollback。

SoulId：UUIDv7。

Per-soul event chains。

QdrantIndexProvider：支持 soul namespacing。

Snapshot + replay。

Compaction tiers：D0 → D1 → D2。

Metadata event payload。

ReadOnlyStorage。

EventWatcherHub。

这些能力可直接使用，或仅需 AWK 侧编排。

当前 enum：

​

AWK 需要追加：

​

这是一个小型、单文件、向后兼容的 additive change；issue #18 已提交。

WorldBranch orchestration：原子世界分叉 = 逐个 soul 调用

fork_soul()

。

Per-participant event copies：每个见证者获得共享事件的个人视角副本。

Crystal tracking via Metadata events：使用现有 Metadata payload，无需改 core。

MindArbitrator：用 deadline-based arbitration 替代 Anima 的 CotOrchestrator。

高阶怪物，尤其 T5，是否也应该由 LLM 驱动？答：否

Anima 是否可以升格为 Deity？还是 Deity 固定于世界创建时？固定

Prompt 语言采用中文还是英文？中文更适合小说语感，英文更利于稳定结构化输出。答： 使用中文

非审查内容如何路由：哪些决策必须使用 qwen35，哪些可以使用 OpenAI？答：某些anima使用qwen，大部分使用openai

先做 deterministic world loop：turn、event、snapshot、rollback、fork。

再接 Soul 与资源模型：HP、MP、satiety、fatigue、crystal_balance。

补交易、战斗、死亡、迁徙：满足 Phase 1 emergent events。

接 Fluctlight + Qdrant：事件事实源与记忆检索分离。

最后加入三层心智仲裁：把 latency、deadline、cost 纳入生存压力。
