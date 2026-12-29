# Summary

本文对比new-api与manifest两款LLM网关。new-api面向中转站，主打token转卖与字符串公式计费，适合运营；manifest面向开发者，主打23维评分智能路由，自动选模型且不抽成。文章以Ring-2.6-1T接入为例，剖析两者架构差异与修改成本，指出其分别解决API时代的聚合计费与Agent时代的自动路由问题，并提供精准选型指南。


---

# @wquguru
**WquGuru🦀** | Tue May 12 04:52:47 +0000 2026

蚂蚁的 Ring-2.6-1T 上周上线 OpenRouter 限免，我想在自己的 LLM 网关里跑一跑。

打开 new-api 后台找渠道——没有。翻 relay 目录，40 个适配器里没一个叫 inclusionai 或 bailing。

打开 manifest 路由配置——也没有。21 个 provider，没有 inclusionai 独立条目。

两边都只能走 OpenRouter 中转。

这一刻我意识到：这两个工具看起来都叫“网关”，但基本上骨子里在做完全不同的事：一个还在认认真真把 token 卖给中转服务商，一个已经在把"用哪个模型"这个决策本身打包卖给 agent。

我花了几天翻完了两个仓库的 5726 + 4736 个 commit，下面是把 Ring 扔进去之后，两边各自完整暴露的洞察。

## 导读

文章很长，推荐按身份挑着看：

- 一：new-api 的家底（5726 commits、五大算法）—— 卖 token 的中转站老板

- 二：manifest 的家底（4736 commits、2026-02-19 整仓替换的剧情）—— 写给 personal agent 的开发者

- 三：代差对比表（卖 token vs 卖路由）—— 想搞清楚区别的所有人

- 四：把 Ring 放进去 —— 两边各要改的几个地方

- 五：你该用哪个？—— 如果没时间看上面的，直接翻这里

> 只想知道选哪个的，直接跳第五部分。 想看真实代码考古的，从第一部分开始。

## 谁不用看下面了

- 只想 chatGPT 网页对话 —— 这俩都不是给你的

- 从来不关心 prompt cache 怎么算钱 —— 标题已经把你劝退了

- 没听过中转站、不知道为什么有人要买 token 转卖 —— 中文 LLM 圈一个特殊生态，不在这篇科普范围

## 推荐继续往下读，如果...

- 自己跑过中转站、或者在某个中转站充过值

- 写 agent 时被 cache 命中率折磨过

- 想自部署或自托管 LLM 网关，在选型纠结

- 关注 Ring / Ling / 国产大模型生态接入

## 一、new-api：90%+中转站的家底

出身：fork 自 one-api，三年迭代 5726 次

new-api 不是从石头里蹦出来的。它的源头是 2023 年 4 月 songquanpeng/one-api——LLM 网关的"祖师爷"——后来归属转到 QuantumNous/new-api，三年累计 5726 次提交。

我用 git log --since="6 months ago" | wc -l 跑了一遍：过去 6 个月 1096 commits（19%），其中 web 前端改了 4281 次（71%）—— v1.0 前端大重构正在进行。

主力贡献者一目了然：

- 全期 Top 4：CaIon 1288 / @Ion_Mio_  659 / Seefs 519 / JustSong 509

- 近 6 月 Top 4：@Seefs_ 339 / CaIon 257 / Calcium-Ion 222 / feitianbubu 50

> @Seefs_ 在最近半年挑大梁，relay 模块（核心 LLM 适配器）他一个人 133 次提交。

它到底在干什么

定位很清楚：LLM 网关 + AI 资产管理。

聚合 40+ 上游 provider（OpenAI / Claude / Gemini / Qwen / Doubao / Perplexity / 国内一堆），上面套用户系统、计费系统、限流系统、管理后台。一句话——你只要部署一台 new-api，就能开一家中转站。

## 五大核心算法

relay/ 模块（196 个 Go 文件，1470 commits）是灵魂。读完发现它由 5 个独立算法引擎 支撑：

 

下面挑两个最商业化的细说：

## 算法一：一个字符串定义全部计费

这是 new-api 最"中转站"的设计。管理员后台填一行字符串：

 

这一行同时决定了：定价、分级条件、缓存/图片/音频计价、命中档位 trace、未来版本演进。

它怎么做到？三层 trick：

1. AST 自省：编译时扫一遍语法树，找出表达式用到的变量（{p, c, cr}），结算时只对声明过的子类 token 做归一化减法

1. tier() 副作用回写：表达式里 cond ? tier("A", costA) : tier("B", costB) 求值时，被执行的那支自动把档名 trace 出来

1. BillingSnapshot 冻结：预扣那一刻就把表达式串 + 哈希 + group ratio 打包冻结挂在 RelayInfo 上，结算用同一份——即使运营在请求中途改了价格表，本次仍按"开始时刻"的规则结算

> 本质：管理员配一行公式，就能改全局计费规则，不用改代码也不用重启。 这就是中转站老板的命脉，也是 new-api 三年迭代下来最厚重的资产。

## 算法二：SHA1 指纹路由，省钱 5-10x

service/channel_affinity.go（966 行 + 350 行测试）。

 

实现路径是 5 步：规则匹配 → 亲和值提取（context_int / context_string / gjson 三类源）→ SHA1 指纹（取前 8 hex）→ 缓存键拼装 → 双层缓存查询（Memory LRU 100K + Redis）。

> Claude 的 prompt cache、OpenAI 的 prefix cache、推理模型的 reasoning context——全部都是"per-channel"的。把同一会话锁回同一上游，是网关层省钱的最大杠杆。

relay 模块在干嘛？简单来说有六大主题：

1. Claude 生态深化——support claude-opus-4-7、cache_control + speed passthrough、ReasoningContent 改 *string 修复空思考被丢弃

1. /v1/responses API 标准化——Azure 渠道支持 /v1/responses、messages→responses 格式转换覆盖 Claude/OpenAI/Qwen/Perplexity/Doubao

1. 计费现代化——任务计费支持视频输入检测、分级计费表达式求值、抽象统一 BillingSession

1. 多模态/视频——Gemini HEIC/HEIF、seedance2.0 video、gemini 视频生成

1. 推理内容透传——Claude → openrouter 推理内容转换

1. Override / 任务队列重构——header overrides 支持 $keep_only_declared / $append、override 简化为 lowercase single map

> 主线其实很清晰：Claude 深耕 + Responses API 统一 + 计费表达式化 + 视频/异步任务原生化。每一条都是"上游 provider 加了新功能，new-api 跟进适配"。

这是中转站的关键——你不是发明者，你是搬运工。你的护城河不是某个绝活，而是把 40+ provider 的怪癖都吃透、把计费/限流/对账做到位、然后让运营在管理后台填一行字符串就能改全局规则。

## 二、manifest：写给 personal AI agent 的智能路由

manifest 的 git log 是我见过很戏剧化的开源项目史之一。

2022-09-27，@Bd_Perez 推了第一个 commit。最早是个 Angular + Nest 组件库——schematics / angularLib / multiSearch / createEdit——沿 git-flow 发版，作者几乎只有 Bruno 一个人。

跑了三年小众组件库的命运不咸不淡，直到——

2026-02-19，一个叫 Claude <noreply@anthropic.com> 的"作者"推了这么一行：

 

> 整仓替换。从这一刻起，manifest 就不再是那个 Angular 组件库了——它变成了 mnfst/clawlens 主干，一个 AI agent 的智能模型路由器 + 可观测平台。

4736 个总 commit 里，约 1829 个（39%）在过去 3 个月内产生。节奏从单人开源库变成 SaaS 化高频迭代。

## 主要里程碑

- 2026-03：本地 SQLite 模式上线 → 又被砍掉，统一改为 Docker-only 自托管

- 2026-04：OWASP 审计、Docker 安全加固、stable error codes、specificity 路由上线

- 2026-05：per-message 模型参数、provider-level model refresh、Anthropic Messages 兼容代理（/v1/messages）

> 三个公网协议入口同时存在：/v1/chat/completions（OpenAI）+ /v1/responses（OpenAI Responses）+ /v1/messages（Anthropic Messages）。Claude Code 一键接入就靠最后一个。

它到底在干什么

manifest 的定位完全不是中转站。它的目标用户是：

- 已经在用 Claude Code / OpenClaw / Hermes 的开发者

- 不想被绑死在 Anthropic / OpenAI 一家

- 又懒得自己写 fallback / 评分 / 路由逻辑

manifest 帮你做一件事：根据这次请求的复杂度和任务类型，自动选最便宜够用的模型。

## 核心之核：proxyRequest()

我用 git log --stat分析提交历史，proxy 目录占了热度榜 7 个里的 6 个——真正的产品命脉是"proxy 三入口 + recorder"。proxyRequest() 一个函数干这些事：

 

> 一句话：整个 manifest 项目，本质就是 proxyRequest() 一个函数 + 它周围的支持设施。

大脑：23 维评分 + 9 类任务 specificity

manifest 不是简单转发——它要先决定这次请求该走哪个模型。

第一步：复杂度评分（scoring/index.ts:155）：

 

第二步：specificity 分类（scoring/specificity-detector.ts:93）——把请求归到 9 类任务：

 

第三步：tier 选择 + provider 选择——根据 (complexity, specificity) 二维查表选模型。

> scoring 是 "@Bd_Perez 独裁区"——14 个 commit 全本人写的，配 21 个测试文件。复杂度算法不让多人随手改，但用 Claude 补测试。

## 细节：peelEnvelope和peekStream

OpenClaw / Hermes 这类 agent 客户端，会把人类的 "say hello" 包成 JSON 信封发过来：

 

人类只输入了 9 个字，但消息变成了 100+ 字。

不剥的后果（commit message 里直接列出来）：

- #1766：100+ 字跳过 < 50 char 短消息短路 → 全维评分 → json metadata 命中 technicalTerms → 错误走 standard/complex

- #1767：顶部 code fence 触发 CODE_FENCE_BOOST + agent 工具集（read/write/edit/bash）触发 CODING_TOOL_BOOST → coding specificity 被越过 → 每条请求都走"coding 专用模型"，confidence 1.0

→ 用户每说一句 "say hello" 都被路由到 Opus，钱包血亏。

peelEnvelope 就是给这个东西做对抗补丁的——四道关卡（header 检测 → 紧邻 fence → 结构化语言 → fence 后有人类文本），任何一道不通过就返回原文。

> 设计哲学：err on the side of NOT peeling——误判一次的代价是评分稍差；误剥一次的代价是把用户真贴的 JSON 当信封吃掉。两害取轻。

peekStream

LLM provider 返回 HTTP 200 OK + chunked 但第一个 chunk 30 秒都不来——proxy 已经把 200 头转给客户端了，回不去了。

peekStream() 偷看第一个 chunk（15s 超时），有数据才把流交给客户端，否则路由器还能降级到 fallback。

> peel 和 peek 同源——都是在不确定环境下做一次廉价探测，把决定权留给上层。这是 manifest 在不可靠生态里活下来的核心防御模式。

 

## 三、代差对比：卖 token vs 卖路由

new-api 是“卖 token”基础设施：把上游买来的 token 切片打包卖给下游，所有设计为“让运营在后台填一行字符串就能改全局”服务。

manifest 是“卖路由”基础设施：你的 API key 不经过它，但“这次请求该用哪个模型”这个决策经过它，它把决策本身打包当产品卖。

两者其实都不是对方的竞品——一个服务“商家”，一个服务“个人开发者”。

一个最本质的差异在default ratio：

new-api 默认抽成、有 GroupRatio 概念，可以给不同用户组配不同倍率（VIP 用户 0.8×，普通用户 1.2×）。

manifest 不抽成。packages/backend/ 里 grep 不到 ratio 字段——OpenRouter 是多少钱，你就花多少钱，manifest 只赚自己的 SaaS 订阅或自托管 License。

> 这是两套不同的生意经，决定了所有架构选择。

## 四、把 Ring-2.6-1T 放进去：两边各要改的地方

回到开头那个发现——两边都没原生支持 Ring。

Ring-2.6-1T 是个有意思的"测试用例"：万亿参数 MoE，单次激活 63B，1:7 比例的 Hybrid MLA + Lightning Linear Attention。架构上自带 KV 压缩——内存访问降低 >10×、32K+ 序列吞吐提升 >3×——理论上是 cache 收益最大的模型类型。

但目前接入路径只有 OpenRouter 中转，而且 OpenRouter 自己也没暴露 Ring 的 cache_control 参数。

new-api 要改 4 处

1. relay/channel/inclusionai/ 新增适配器——实现 Adaptor 接口的 13 个方法（Init / GetRequestURL / SetupRequestHeader / ConvertOpenAIRequest / ... / DoRequest / DoResponse / GetModelList / GetChannelName）

1. setting/ratio_setting/cache_ratio.go 加 Ring 模型条目——目前表里没有，意味着 Ring 即使命中缓存也按 1× 全价计费

1. setting/ratio_setting/model_ratio.go 加 Ring 的 input/output 价格

1. dto/ 下定义 Ring API 的响应结构体（如果有独立 cache 字段）

> 真正的工作量在第 1 步——40+ 适配器的"统一抽象"看着规整，但实际每加一个就是一份独立的 case-by-case 语义胶水（参考 relay-claude.go 1011 行、relay-gemini.go 1725 行）。

 

manifest 要改 4 处

1. packages/shared/src/providers.ts 加 inclusionai provider 定义（id / displayName / aliases / color / keyPrefix）

1. packages/backend/src/model-discovery/provider-model-fetcher.service.ts 加 inclusionai 的 FetcherConfig（manifest 不维护手工模型表，靠 provider-native 动态发现）

1. packages/backend/src/routing/proxy/provider-endpoints.ts 加 ProviderEndpoint（base URL + 路径）

1. packages/frontend/src/services/providers.ts 加 ProviderDef（前端选择器）

> 第 2 步反映了 manifest 在 2026-03-14 那次重构的红利：refactor: replace static model seeding with provider-native model discovery——抛弃手工种子数据后，加一个 provider 不用维护模型列表，让 provider 自己上报。

工作量谁更轻？

manifest 更轻——4 处大部分是配置文件，逻辑层只动一个 FetcherConfig。

new-api 更重——Adaptor 接口契约多，加一个 provider 等于实现一组小的协议翻译器。但好处是接入后能享受全套（计费、限流、统计、亲和路由）。

Ring 真正的暴利点：自部署 + 自部署网关

OpenRouter 中转 + 缓存折扣失效是当前妥协。真正能吃到 Ring 架构红利的姿势是：

 

> Ring 的 1:7 MLA+Linear 架构让 KV 体积更小、单机能放下的并发缓存条目更多——理论上自部署场景下 channel affinity 的 ROI 比标准 GQA 模型更高。

## 五、你该用哪个？

按身份分流，这章读完你就知道选哪个。

## 1. 你是中转站老板 / 想自己开个中转站

> 直接选 new-api，没得选。

理由：

- 一行字符串定义全部计费——你的运营改不动 Go 代码，但改得动公式

- HybridCache + SHA1 指纹路由——同一会话粘连上游，省钱 5-10x，直接是利润率

- 三库兼容、自带管理后台——你只要租台 VPS 就能开张

- 中文社区生态成熟，文档/被坑过的人多

> 风险：Seefs 一个人扛了近半年 25% 的提交，单点 maintainer 风险（虽然比 manifest 强一点）。

## 2. 你是用 Claude Code 的开发者，想省 API 费

> manifest 体验更好。

理由：

- 23 维评分 + 9 类 specificity 自动选模型——你不用手动 in claude-3-5-sonnet 还是 claude-opus

- /v1/messages 入口让 Claude Code 一键接入

- 不抽成——OpenRouter 多少钱你花多少钱

- peelEnvelope / peekStream 这种对抗补丁——别人帮你踩了 OpenClaw 信封的坑

> 风险：Bruno 独裁项目，585 个 PR 全他 merge 过的，他一旦不更新整个项目就停滞。

## 3. 你想用 Ring-2.6-1T 当主力

> 当前两边都需要等原生适配。OpenRouter 中转能跑但没缓存优惠。

最实用的路径：

- 短期：OpenRouter 直连 + 把 base_url 指到 https://openrouter.ai/api/v1，跳过中间层

- 中期：等 Ring 官方控制台上线，两边都加适配器

- 长期：自部署 Ring + new-api channel affinity（吃满 MLA 压缩红利）

## 4. 你是企业，要给 50 人 dev 团队选

> 看你的痛点。

- 痛点是省 API 费 + 团队不爱看模型选择——manifest

- 痛点是给客户卖 token 或者内部计费记账——new-api

- 两个都要——叠起来用：new-api 当出口网关，manifest 在中间做路由决策，OK 但运维成本翻倍

## 5. 你是路过的吃瓜群众

> 看到这里我们都赚了：你知道了中转站和自动路由器的本质实现。

## 收尾：让数据说话

复盘一下我这几天翻完两个仓库的关键发现：

 

为什么这两个东西看起来都叫"网关"，骨子里这么不一样？

我想了想，最简单的解释是：它们在解决两个时代的问题。

- new-api 服务的是 "API 时代" ——一堆 provider 各有各的格式、各有各的计费方式、各有各的限流，有人需要把它们打包卖。中转站老板的痛苦是"翻译 + 切片 + 收钱"，所以 new-api 把 80% 精力花在 format 转换、override DSL、billing expr 上。

- manifest 服务的是 "Agent 时代" ——开发者用 Claude Code / OpenClaw / Hermes 直接写 agent，他们不缺一个能开店的网关，他们缺一个"这次请求该用哪个模型"的决策者。所以 manifest 把 80% 精力花在 scoring engine、specificity detector、envelope peeler 上。

如果把 Ring 这这个新模型扔进去：

- new-api 还在等"40+ 个里再加一个适配器"

- manifest 在等 OpenRouter 那边暴露 cache_control，因为它的护城河本来就不是适配器

> Ring 的限免到 5/15 截止——还有几天，谁有兴趣可以去 OpenRouter 上薅一波，模型名 inclusionai/ring-2.6-1t:free，Codex、Claude Code、Hermes等主流Agent都支持。

## 后记：下一篇

我已经在 fork 一份 manifest 准备给它提个 PR——原生接入 Ring-2.6-1T provider。4 处代码改动 + 一组 specificity-Ring-affinity 测试。

如果做完了，下一篇就是《我给 manifest 提了个 PR：原生接入 Ring，反向测试了路由器对国产 1T 模型的偏见》。

最后推荐《日均上百 commit：Moltbot（Clawdbot）如何兼顾产品路线图和开发速度》——这一篇本质是 Agent 更底层的 模型路由器 续作。

 

读完两篇，从模型 → 中转站/路由器 → Agent 的链路就齐了。
