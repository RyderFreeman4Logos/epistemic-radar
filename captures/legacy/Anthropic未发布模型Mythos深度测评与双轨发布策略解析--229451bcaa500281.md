# Summary

本文分享企业测试Anthropic未发布模型Mythos的体验。该模型单次测试成本超百万美元，配套安全框架“透翅蝶计划”漏洞百出。性能上，Mythos在安全研究表现卓越，一次性挖掘约800个高危漏洞，但处理复杂工程工具时仍显笨拙。作者指出，Mythos并非生存威胁，而是昂贵偏科的超级工具。结合同期发布的Claude Fable 5，Anthropic正通过“寓言”与“神话”双轨策略分层AI能力，凸


---

# @Tz_2022
**Tz**

「Anthropic Mythos 褪去了神性，它就是个极其昂贵、偶尔抽风、但在特定领域强得离谱的超级干活机器」

翻译+点评：

说到做到，和 Anthropic 的未发布模型 Mythos 泡了一整天后，我的深度体验报告来了！祈祷 Anthropic 不要把我告到破产，但管他呢，YOLO（活在当下）！提前预警，本文干货很长。

1. 烧钱速度 (The Cost)

Mythos 的定价，至少对我们这种企业级试用客户来说……极其肉疼。我本以为作为试点（Pilot）公司能白嫖测试，结果？想多了哈哈哈。好在他们确实通过 API 送了一批相当可观的免费 Token，但粗略估算下来，这次测试我们在它身上的花费还是远超了 100 万美元。

作为直观对比：我们公司上个月全员跑推理的总算力开销也就 200 万美元。所以，没错，这玩意儿真他娘的贵。

---

点评：单次内部测试烧掉 100 万美金，这绝对是个疯狂的数字。这揭示了一个残酷的行业现实：真正具备“深度推理”或“Agent（智能体）”级别的特化模型，其推理成本（Inference Cost）正在呈指数级上升。如果是用来做全代码库的安全扫描，模型大概率在后台跑了海量的思维链（Chain of Thought）和多轮自我纠错。这说明未来的“超级 AI”在初期注定是极少数巨头和不差钱企业的专属武器，算力壁垒会比现在更加森严。

2. 测试框架 (The Harness)

最让我意外的是，他们发来的测试框架居然不是 Claude 的代码。这玩意儿看着有点简陋，而且我严重怀疑大部分是 AI 生成的。它的核心逻辑全点在防止 Mythos “逃脱控制”以及一些很拉胯的安全设定上了。显然，他们在沙盒隔离这块儿如临大敌。

但在我看来，这框架真的很垃圾、限制极多。一半的安全护栏根本不起作用，笑死。据说这就是传说中的 “Project Glasswing（透翅蝶计划）”，考虑到这框架的拉胯程度，这代号还挺讽刺的。我不确定未来模型 API 正式发布时会不会连带着这个框架一起硬塞给用户，感觉这像是某种协议条件。我很期待看他们正式发布时会怎么玩、怎么开放。

顺带一提，我成功在框架之外跑了 Mythos……这个咱们等下细说。不过我确实得用点黑客手段绕开限制，因为官方显然极其不希望大家这么干（至少他们口头上是这么严重警告我的）。

---

点评：这一段最让人哭笑不得。Anthropic 向来以极度重视 AI 安全和对齐（Alignment）著称，但他们用来关住“猛兽”的笼子（Project Glasswing）居然被吐槽像是粗劣的 AI 生成代码，而且防线形同虚设。这其实暴露了目前 AI 安全领域的核心悖论：当模型的逻辑能力逼近甚至超越编写护栏的工程师时，传统的硬编码沙盒就成了摆设。 这位老哥能通过“黑客手段”绕过限制，恰恰说明基于规则的防御在强 AI 面前有多脆弱。

3. 模型本体 (The Model)

这绝对是大家最望眼欲穿的部分。客观来说：模型确实牛。 贵吗？贵得要死。但能力确实对得起价格。

我的体感是，它像是专门为了安全研究任务进行了深度微调。至于常规的写代码（虽然我没太多时间深度测），表现并没有多惊艳。但在安全类任务上，它确实强得可怕，表现远超 Opus 或者 5.5 xHigh。

不过话又说回来，我不觉得它是什么“全知全能、随时能毁灭社会”的威胁。我亲眼看着它在试图使用我们公司的内部构建工具时彻底懵逼，最后逼得我只能自己手动构建好代码，然后再让模型去跑完整的构建包。你可能会想，一个“神级模型”搞定这个不是分分钟？但事实是，市面上没有任何一款模型能搞明白这玩意儿。而它不过就是个加了点我们自定义脚本的 Bazel 而已，根本没啥黑科技。

当然了，如果有人手里握着海量资金，并且对测试框架有极其深入的逆向了解，对，他们大概率能用它干出点惊天动地的坏事。但这前提是你得是一个绝对顶尖的工程师或安全研究员。

----

点评：这一条极其真实，完美戳破了“AI 马上要毁灭世界”的滤镜。它能在几百万行代码里敏锐地嗅出高危漏洞，却被一个加了点自定义脚本的 Bazel 构建工具搞到崩溃。真实的工程环境充满了“屎山代码”、未文档化的祖传配置和奇葩的环境依赖，这种“现实环境摩擦力”是目前所有 AI 的阿喀琉斯之踵。它更像是一个极其偏科的“顶尖安全专家”，而不是一个能无缝接管复杂工作流的“全栈架构师”。

4. 战果汇报 (The Results)

Mythos 在我们的几款核心产品中挖出了一大堆漏洞（顺便说下，这些产品大概率在看这篇帖子的所有人都间接用过，甚至少数人直接用过）。最终盘点下来，大概抓出了 约 800 个严重威胁级别的高危漏洞。这个触目惊心的数字绝对足够让我们整个公司重新审视和重构安全战略了。

---

点评：800 个高危漏洞，这个数字是极其震撼的。想象一下，如果雇佣顶尖的白帽子团队（安全专家）去人工挖出这 800 个深层漏洞，需要多少周期和人力成本？而 AI 靠算力直接将其压缩到了极短的时间内。这预示着网络安全即将进入一个“自动化军备竞赛”时代：防御者可以用它把系统打造成铁桶，但如果这种级别的抓漏能力开源并落入黑客手里，确实是一场灾难。

5. 最终总结 (Final Thoughts)

兄弟们，这真的是个好模型。它绝对不是 Anthropic 试图让你相信的那种“对人类存在致命威胁”的怪物，但它的硬实力毋庸置疑。至于性价比，我很想拿它和 5.5 xHigh 做个详细的横向评测，但可惜啊，我兜里可没有一百万美金来做这种硬核对比实验了。

---

点评：作者的结论非常客观清醒 —— “它是好工具，但不是终结者”。AI 巨头们（比如 Anthropic 或 OpenAI）往往出于合规要求、或者为了融资造势，有意无意地把模型渲染得具有“生存危机级别的威胁（Existential Threat）”。但在一线工程师的实操视角里，它褪去了神性，就是个极其昂贵、偶尔抽风、但在特定领域强得离谱的超级干活机器。

> **zek** (@zekramu):
> As promised, here are my thoughts after spending all day with Mythos. i hope to god anthropic doesnt sue the fuck outta me but yolo. fair warning, this is a long one.
>
> 1. The Cost
>
> Mythos pricing, at least for our enterprise was uhh expensive. I thought being a pilot company would mean they’d let us try it for free but no lmao. They did give a decent amount of free tokens from the API at least, but cost estimates put us well above a million dollars spent on it. In comparison, my company spent 2 million on inference for the entirety of last month for everyone in the company. So yeah, shit is pricey as hell.
>
> 2. The harness 
>
> The biggest surprise to me was that they actually sent us a harness that was NOT claude code. its sort’ve dinky and, looks to me largely ai generated. most of it focused on ensuring mythos did not “escape containment” along with some shitty security skills. so, they are def taking the sandboxing seriously. imo its pretty shit/restrictive harness. half of the guard rails dont work, lmao and apparently this is basically what “project glasswing” is, which is pretty funny considering the harness is shit. im not sure that the harness will be released with the model api when it drops either, it seemed like that was part of the deal. quite interested to see what they do when it drops/how it gets opened up. 
>
> I was able to use Mythos outside of the harness (omp btw)… more on that in a sec, though, I did have to hack around as they really dont want people to do this (what I was told at least)
>
> 3. the model
>
> probably the part everyone is most interested in. i will say, the model is good. is it expensive? fuck yes. but its good. to me, it feels like it is fined tuned explicitly for this sort’ve security research tasks. for general coding, which I wasn’t able to play with much, it wasnt that surprising. but, it is indeed very good at security based tasks. far better than opus / 5.5 xhigh. 
>
> that said, I dont feel as though its some omnipresent danger/threat to society. I watched it get confused trying to use our build tool, actually to the point where I had to build the code for it and then run the model against the full build. you’d think an omnipresent model could do this, but nothing on the market have been able to figure it out. and its just Bazel with some custom shit we built. nothing crazy. 
>
> that said, if people have a shit ton of money AND extensive harness knowledge, yeah, they can probably use it to do some malicious shit. but only a genuinely skilled engineer/security researcher.
>
> 4. The results 
>
> Mythos was able to find quite a bit of vulnerabilities across a few of our products (like products probably everyone on this app has interacted with indirectly, maybe a small few directly). I think the final total was like ~800 major threats. Definitely enough to rethink some of the security strategy.
>
> 5. Final Thoughts 
>
> It’s a good model sir. It’s not an existential threat to humanity as Anthropic might lead you to believe, but it’s genuinely good. Cost wise I would like to try a comparison with 5.5 xhigh but alas I dont have a million dollars to throw at it to do a proper comparison.

![image](https://pbs.twimg.com/media/HKYQroaWsAAK-G9.jpg?name=orig)

---

这是它的兄弟 Claude Fable 5
https://x.com/Tz_2022/status/2064422121091084343?s=20

> **Tz** (@Tz_2022):
> 双模记：Claude Fable 5 发布，我们都住在寓言这一边
>
> > 从今天起，“AI能做什么”将分裂为两个问题 —— Claude Fable 5 / Mythos 5 发布记。
>
> 这是最好的时代，也是最坏的时代。
>
> 这个开头在中文互联网早被用到包浆，我本来不想碰。
>
> 但这一次它有字面层面的准确：狄更斯写的是两座城，Anthropic 在6月9日发布的，也是两座城。
>
> 一座叫 Fable，寓言。它是 Claude 第5代的头一个模型，能力超过这家公司以往公开发售的任何一版，任务越长越复杂，它甩开旧模型的距离越大。定价是每百万 token，读进去十美元，写出来五十美元，不到两个月前神话预览版的一半。一百万 token，大约够装五六本英文版的《双城记》。
>
> 另一座叫 Mythos，神话。它和寓言共用同一套权重，同一颗大脑，今天同步发给另一类人：经过批准的组织。神话四月以预览版问世，因为它太擅长在软件里找安全漏洞，起初只给了一小撮伙伴，上周才扩到十五个国家的几百家机构。
>
> 这就是神话城的全部户籍：几百个名字，散在十五个国家，职业一栏写着同一行字，管理关键基础设施。
>
> 起名的人清楚自己在做什么。寓言是驯化过的故事，有寓意，有教训，结尾安全，讲给所有人听，包括孩子。神话是驯化之前的东西，讲创世和毁灭，讲那些原本只许祭司念出的名字。
>
> 守城的人领神话，其余人读寓言。访问控制直接写进了商标，连产品文档都省了。
>
> 寓言城里有几条城规。
>
> 第一条关于禁区。问到网络安全、生物这类话题，接线的会悄悄换人：Fable 退下，由上一代的 Opus 4.8 接着答。官方给的数字是百分之五，每二十次对话，有一次是替身在说话。红队内外夹攻，想骗它在禁区开口，零次成功。
>
> 第二条更安静。使用 Fable，要接受三十天的数据留存，提示词和输出都会存下来，供安全分类器巡逻。你写下的每一个字，都会在某台服务器上多活一个月。你读寓言的时候，寓言也在读你。第三十一天，删除，不用于训练。
>
> 先把好的那一半说足，它值得。
>
> Stripe 在早期测试里碰过一个五千万行的 Ruby 代码库。五千万行，按一页五十行打印，是一百万张纸，摞起来比三十层楼还高。原本的估算是一个团队啃两个多月，Fable一天迁移完。六十多天，折进二十四小时。
>
> 这样一个东西，6月22日之前，装在每个月费二十美元上下的订阅用户口袋里，不另收钱。兰州的高中生和高盛的分析师，用的是同一个 Fable。
>
> 这个设定放进2020年的科幻投稿，会被编辑批一句“太天真”退回来。
>
> 再说坏的那一半，它和好的那一半是同一件事。
>
> 小的一道门：城门只开十四天。6月23日起，订阅套餐里的 Fable 撤下，改成按用量计费，官方说以后会想办法装回去。
>
> 大的一道门在另一头：神话只发给获批的组织。批准的理由我挑不出毛病，真把不设防的版本撒向所有人，我也害怕。麻烦出在结构上。从这一代起，“AI能做什么”对公众和对机构成了两个问题：公众拿寓言校准想象，守城人拿神话干活。十年下来，两边对机器的直觉会差出一个时代。
>
> 而且这道缝看不见，你怀念不了没进过的房间。Fable 和 Mythos 共用大脑，所以你跟 Fable 说话的时候，对面那个东西清楚自己哪几个房间上了锁。你连走廊有多长都不知道。
>
> 还有一组日期值得抄在这里。几天前，Anthropic 刚公开呼吁全球各大实验室给前沿AI装一套协同刹车，警告系统进展快得可能失控。周二，它把自己造过的能力天花板推给了公众。上市的筹备同时在后台进行。
>
> 我不想用“虚伪”这个词，太省事了。把三件事并排摆在桌上，那句被用滥的开头就成了日程表。
>
> 末了坦白一件事：这篇稿子的初稿，我是让 Fable 自己写的。
>
> 它写自己的出生，语气平静，像户籍科职员给自己填出生登记。我问它，Mythos 会怎么写这一篇。它说它不知道。
>
> 同一颗大脑，说不准自己的另一半会讲什么。这句话搁在哲学系够开一学期的讨论课，搁在 Anthropic，只是访问控制的一个副作用。
>
> 《双城记》的结尾，是一个人替另一个人走上断头台。
>
> 我们这个故事还在第一章。城门开十四天，审批名单上没有个人的名字，我们都住在寓言这一边。
> ![image](https://pbs.twimg.com/media/HKZK7ZcWwAAfklm.jpg?name=orig)
