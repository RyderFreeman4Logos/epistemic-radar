# Summary

Cursor 发布 Origin，主打 agent 时代的 git 托管。文章指出，当 AI 批量写代码，瓶颈已从“写”转移到“审”。作者提出 CBV 框架，主张用 spec 定义 claim，用 attestation schema（claim/method/source/verdict/confidence）把主观 review 转为可复核的 verification，并论证了 stacked


---

# @blackanger
**AlexZ 🦀**

> 这是《智能体软件工程》系列的第九篇。起因是 Cursor 在 Compile 大会上发布的 Origin，一个"为 agent 时代打造的 git forge"。我想顺着这件事，把一个我已经讲了一年多的判断说透：当机器开始大批量写代码，真正稀缺的东西从来不是写，是判断写得对不对。

## 一、先把这件事的来龙去脉摆清楚

2026 年 6 月 16 日，Cursor 在旧金山办了首届 Compile 大会，台上一口气放出三样东西：一个据现场参会者说有一万亿五千亿参数、从零训练的新前沿模型，一个 iOS 端的 Cursor Mobile，以及 Origin。这三样里，模型和移动端是意料之中，Origin 是那个让人需要停下来想一想的东西。 

 

Origin 的官方定位只有一句话：a git forge for the agentic era ，为 agent 时代打造的 git 代码托管平台。官网正文几乎没别的内容，就一句"代码的演进速度已经超过了任何为它设计的基础设施，Origin 为这一刻而生"，加一个候补名单入口。

Cursor 自己的发布原文是：我们推出代码存储与 git 托管，Origin 给团队和 台上演示的是 Reimers，Tomas Reimers，Graphite 的联合创始人。这是理解 Origin 的关键。

时间往回倒半年。2025 年 12 月，Cursor 的母公司 Anysphere 宣布收购 Graphite。Graphite 是一家做开发者工具的公司，主打两件事：stacked diff 的工具链，和 AI 代码审查。它的三位创始人 Merrill Lutsky、Greg Foster、Tomas Reimers 都有 Meta 背景，Reimers 在 Meta 干了约两年半。收购的价钱没有完全公开，但据 Axios 的报道，远超 Graphite 上一轮 2.9 亿美元的估值。收购之后 Graphite 整个团队并入 Cursor，Cursor 当时就预告了"一些更激进、暂时还不能分享的想法"。现在看来，Origin 应该就是那个想法。

收购双方说的话也值得记下来。Cursor 的 CEO Michael Truell 说：“ 我们专注写代码这一侧，Graphite 专注审查侧，二者结合能造出更好的东西 ”。Graphite 的 Lutsky 说得更直白："Cursor 定义了写代码的新方式，我们定义如何审查与合并它，放在一起就是一个端到端的平台"。

注意这两句话里的分工：写和审。这是整篇文章的轴。

还有一个不能略过的背景。就在 Origin 发布的同一天，2026 年 6 月 16 日（昨日），SpaceX 宣布以 600 亿美元全股票收购 Anysphere。这事听起来离谱，但被 CNBC、Reuters、Yahoo Finance 等多家媒体证实，依据是 SpaceX 提交的 8-K 文件，交易预计 2026 年三季度完成。背景是 SpaceX 此前已经把 xAI 并了进来，而 Cursor 的市场份额据 Ramp 的支出数据从 2025 年 6 月的 41% 降到了 2026 年 5 月的约 26%，Anthropic 在这个品类里占了差不多一半。换句话说，Cursor 在找一个有算力、有模型的强力靠山，SpaceX 给了它 xAI 的 Colossus 算力和 Grok。所以 Origin 背后接的，是一套不缺算力、不缺模型、急需把代码这件事吃下来的资源。

把这些摆在一起，Origin 不是一个孤立的产品发布。它是一条很清楚的战略线的落点：收 Graphite 拿审查能力 → 被 SpaceX 收拿算力和模型 → 发 Origin 把托管这一层补上，凑成一个从写到审到合并的完整平台。

## 二、Origin 继承的是一条十几年的老经验线

很多人看到 Origin 的第一反应是"又一个 GitHub 替代品"。这个判断不算错，但它把 Origin 的来历看浅了。Origin 真正继承的，是"代码量和提交量大到 Git 原生模型扛不住时该怎么办"的那条经验线，而这条线比 Cursor 老得多。

把时间倒回到 2012 年前后的 Facebook。它的单体仓库 monorepo 大到一个程度，工程团队做了个压力测试，结果按 Facebook 官方工程博客《Scaling Mercurial at Facebook》的原话，模拟出来的情况"令人恐惧"：基本的 Git 命令要跑四十多分钟才能完成。瓶颈在哪？在于 Git 会检查每一个文件，对每个文件做 stat，文件数越多就越慢，再加上历史变深之后 DAG 遍历的开销。

Facebook 当时给 Git 的维护者发了邮件，希望 Git 能支持这种超大仓库。对方的建议是：把仓库拆小、分片。Facebook 觉得分片不可接受，因为它的整个开发文化建立在单体仓库之上。于是它转向了 Mercurial。Mercurial 用 Python 写、模块化、容易扩展，它的社区欢迎 Facebook 的改造，Facebook 给它贡献了五百多个补丁，并在它上面自建了一套支持 stacked diff 的工具链。这套东西后来演化成今天开源的 Sapling (基于 Rust 实现)，里面还带一个虚拟文件系统 EdenFS，按需取文件，不用把整个仓库 checkout 到本地。

stacked diff 这个概念也值得单独说清楚，因为它是 Graphite 的核心，也大概率是 Origin 的核心。它的想法是把"变更单元"从一个塞了好多 commit 的大 PR，缩小成单个 commit 这么大的小 PR。每个 diff 小而自洽，可以独立审查，一个一个往上叠。前一个还在审查的时候，你就能在它上面继续做下一个，不用干等。

> Stacked Diff 真的重要吗？ 本文尾部章节会讨论这个话题。

问题是 GitHub 做不了这个，至少做不好。GitHub 的 PR 数据结构是"某个 branch 相对 base branch 的 diff"，审查单元是 branch。它原生不支持把多个有依赖关系的 PR 串成一个栈。Graphite 的解法是在 Git 层面把一个栈表达成"branch 套 branch 套 branch"，每个变更其实是一个单 commit 的 branch 配一个 PR，再用存在仓库里的元数据去跟踪栈里各个 branch 之间的依赖关系，底层用 git rebase 自动级联变基。也就是说，Graphite 是在 GitHub 既有的对象模型之上，硬抽象出"栈"这一层，把繁琐的 branch 管理和级联 rebase 藏起来。

Phabricator 其实早就把这个问题解决得更干净。Phabricator 起源于 Facebook 内部，它的 Differential 审查工具以"差异修订"为单元，天然支持堆叠式审查，不需要在 branch 模型上绕。可惜 Phabricator 的维护公司 Phacility 在 2021 年 5 月宣布停止运营，开源版从 2021 年 6 月起不再积极维护。这里要更正一个流传的说法：开源 Phabricator 停更之后，并不是"只剩 Facebook 内部魔改版"，社区有一个分叉叫 Phorge，2022 年 9 月发布了稳定版，一直在更新，接了棒；Meta 内部用的是自己改造的版本。

GitHub 这边呢？它把自己绑在了 Git 的对象模型和 branch-diff 的 PR 结构上，stacked PR 做了好几年，到 2026 年 4 月才推出官方支持，通过一个 gh-stack 的 CLI 扩展加 PR 界面里的栈视图，但仍然处于私有预览，要去排队申请，没有公开发布的时间表。Graphite 的投资人、《The Pragmatic Engineer》的作者 Gergely Orosz 的评价是：GitHub 在追赶 Cursor 和 Graphite，2026 年才加 stacked diff，比 Graphite 晚了好几年。

所以 Origin 的技术 DNA 是清楚的。它继承 Facebook → Mercurial → Sapling 这条 "超大规模仓库怎么扛" 的线，继承 Phabricator → Graphite 这条"审查单元该怎么设计"的线。它大概率会把 stacked diff、合并队列、服务端 rebase 做成一等公民，而不是像 GitHub 那样事后打补丁。台上那个"单仓库每秒 22.6 次 commit、每小时几十万次 clone 和 push"的演示数字，对应的就是这条线要解决的事：当几百个 agent 同时改一个仓库，Git 的性能墙和 GitHub 的协作模型都会先撑不住。

但请记住，这一整条线解决的是同一类问题：代码如何更快地流动。

## 三、软件开发的瓶颈搬家了

我想说的重点在别处。Origin 这类基础设施真正的意义，是它把整个软件开发的瓶颈搬了个家。

过去写代码慢，审查相对跟得上。一个人一天写不了多少代码，review 的速度配得上写的速度。现在这个平衡被打破了。Cursor 自己公布过，它内部约 35% 的合并 PR 来自后台 agent。当一队 agent 在并行干活，写代码这个动作的边际成本趋近于零，而看代码、判断这段代码该不该合进去的成本，没有跟着降下来。

于是瓶颈从"写"挪到了"审"。

 

> 顺便一提，本人参加 Code w/Claude 东京会议上，Bun 的作者提到如何审查百万行代码时，给出的方案是：不审查结果，审查过程；不修改代码，修改指令，重新生成代码。 但考虑到 Bun 作者可以无限使用 Mythos 模型，这条方法论虽然有道理，也可以借鉴，但我们用的 AI 模型生成的代码质量还是需要有更好的方法来审查验证的。

Origin 对这件事的回应，是把"审"做得更顺：把 Graphite 的 AI Reviewer 和 Cursor 的 Bugbot 合并成更强的自动审查器；把合并冲突交给 agent 自动解决；把 CI 失败也交给 agent 自动修复。现场演示里这些都展示了。方向是对的。但请看清楚它处理的是什么：是审查的吞吐量，是让审查这条流水线转得更快。

这里有个隐藏的假设需要被挑出来。把流水线修快，前提是你相信"放过去的东西本身是可信的，只是流得不够快"。在人写代码的时代这个假设大致成立，因为写得慢，写的人对自己写的东西有 tacit knowledge，知道自己在干什么。但 agent 不是这样。agent 写代码快，而且它对自己写的东西没有那种"我知道我在干什么"的隐性把握，它只是在概率分布上采样。

所以吞吐量上去之后，下一个问题立刻浮出来，而且比之前任何时候都尖锐：转得这么快的流水线，凭什么相信它放过去的代码是对的 ？

## 四、review 和 verification 是两件不同的认知活动

这里需要把两个词分开。它们在中文里经常被混成一个"审"字，但它们是两种根本不同的认知活动。

review 是一个人读另一个人(或一个 agent)写的 diff，凭经验和直觉判断它看起来对不对。它的产出是一种主观判断，依赖审查者当时的注意力、领域知识、耐心，甚至心情。review 的质量是隐性的，藏在审查者脑子里，没法被复核，也没法被传递。

这正好对上 Polanyi 的那个著名命题：我们知道的，比我们说得出来的多 (we know more than we can tell)。一个资深工程师 review 代码时，他凭的是大量没法言说的 tacit knowledge，他能闻出"这段代码有味道"，但常常说不清为什么。这种能力很宝贵，但它有两个致命的属性：第一，它不可规模化，一个人一天能认真 review 的代码量有硬上限，这个上限受限于人脑，不会因为工具变快而提高；第二，它不可复核，他说"看起来没问题"，你没法验证这句话本身对不对。

verification 是另一回事。它要回答的不是"这段代码看起来对不对"，而是"这段代码的某个具体主张，能不能被一个明确的方法、依据一个明确的来源、给出一个明确的结论"。它的产出不是感觉，是一条可以被另一个人、或另一个 agent 复核的记录。

用控制论的话说，这是一个 requisite variety 的问题，Ashby 的必要多样性定律：一个控制系统要能应对的状态空间，它自己的状态空间至少得一样大。review 这个控制手段的"多样性"被锁死在人脑的带宽上，而 agent 生成代码的状态空间在以每秒 22.6 个变更的速度膨胀。两边的多样性差距越拉越大，结果是确定的：review 这个控制器一定会失控。不是它不努力，是它的种类数从原理上就追不上被控对象。

所以唯一的出路，是把尽可能多的"审"从 review 转成 verification。从依赖人脑里那点不可复核、不可规模化的 tacit knowledge，转成依赖机器可复核、可叠加的结论。Origin 把 review 的流水线提速了，但 review 本身的认知上限没动。当 agent 每秒提交 22.6 次，让人去 review 是没有意义的，无论流水线多快，人这个环节都会成为新的、更窄的瓶颈。

这正是我这一年多在《智能体软件工程》里反复在谈的事。Origin 替我把这个问题从"可以先放放"逼成了"必须现在回答"。（Origin 拿到了算力和资本，必然会朝着这个方向推进，到时候就会遇到我们所说的验证问题）

## 五、spec 是 claim 的源头

要把审查变成验证，第一步不在审查端，在源头。

> 这里，claim 就是「一段代码声称自己满足的、一条具体的、可以被检验的主张」。

一段代码要能被验证，前提是它得先有一个明确的、可被检验的意图。如果连"这段代码到底想做什么"都说不清楚，那 review 就只能退化成读代码猜意图，verification 更无从谈起，因为你根本不知道要验证什么。意图不清的代码，连验证的靶子都没有。

spec 驱动开发 (SDD，spec-driven development) 在这里的作用，是把意图前置，并且把它写成一种可以被引用、被对照的东西。这里要把 spec 和传统需求文档分开。需求文档是给人看的，写完就躺在 wiki 里没人动。spec 不是，它是 agent 行动的依据，是 agent 在动手之前就被约定好的边界，也是事后判断 agent 有没有跑偏的基准。spec 是活的，它进到验证的回路里。

在我的框架里，spec 提供的是 claim 的源头。一个变更进入审查时，它携带的不只是 diff，还有它声称自己满足的一组 claim：这个函数处理空输入时返回什么，这个接口在并发下的行为边界在哪里，这次改动不会破坏哪些既有契约。这些 claim 从 spec 里来，不是审查时临时拍脑袋想出来的。

没有 spec，agent 写出来的就是一堆没有声明意图的 diff，你只能事后去猜它想干什么，然后用你的 tacit knowledge 去赌它对不对。有了 spec，每个变更都自带一组待验证的主张。审查的对象就变了，从"读这段代码"变成"检验这段代码对它自己声称的那组主张的满足程度"。

这个转变看着小，其实是把一个开放问题变成了一个封闭问题。"这段代码对不对"是开放的，没有边界，怎么审都审不完；"这段代码满不满足 claim 1 到 claim N"是封闭的，有明确的检查项，可以自动化，可以分配给机器。

## 六、有人会说，等编程变成写伪代码，这个问题不就没了吗

写到这里要回应一个常见的反方观点，因为它来自一个很有分量的人。

Cursor 的 CEO Michael Truell 在 Lenny 的播客上描述过他眼里编程的未来。他说 Cursor 的目标是发明一种新的编程方式，那个世界里，"你对软件逻辑的表示会看起来更像英语"，编程语言会朝伪代码演化，"你把软件的逻辑写下来，在一个高层级上编辑它"，最终的代码"不再是几百万行读不进去的东西，而是更简短、更易懂、更好导航的东西"。

这是一个很美的愿景，而且我认为他描述的方向大体是对的。但顺着它往下想一层，会发现它不但没有让"代码可不可信"这个问题消失，反而把这个问题顶到了更高、更难够到的位置。

请注意 Truell 描述的是什么。他描述的全是意图怎么写下来：更像英语、更像伪代码、更简短、更易懂。用我前面的话说，他在替我论证第二层，意图那一层，他想让人从写实现里解脱出来，专心把逻辑表达清楚。这是好事。但他没有碰第三层。"这段像英语的高层逻辑，有没有被底层正确地实现成实际运行的行为"，这个问题他一个字没提，而他的愿景恰恰让这个问题更尖锐了。

道理是这样的。过去抽象层低，你审查的东西和运行的东西离得近，你至少还能读那几百万行代码去核对。Truell 想要的世界里，那几百万行被压缩、被藏起来，你看到的是一段干净的伪代码。于是你点头同意的是那段英语，真正跑起来的是你没看、也读不动的生成代码，两者之间隔了一层 AI 的翻译。"运行不等于验证"，在这个新世界里它会升级成一句更麻烦的话：读懂不等于验证。伪代码读起来顺，不代表它被忠实地翻译成了正确的行为。

这里还藏着一个反讽。Truell 说未来的代码会更简短、更易懂，可"易懂"是一种主观感受，它是 review 的语言，不是 verification 的语言。一段伪代码让你觉得自己看懂了，这种"看起来对"的舒适感，恰恰是最危险的，因为它会降低你去验证的警觉。抽象做得越漂亮，人越容易用"我读懂了"去代替"我核对过了"。这跟一个人听算命先生把话说得圆，于是就信了，是同一个毛病：笃定、流畅、像模像样，然后你就不查了。

所以 Truell 解决的是上半场，怎么把意图写得更好；我这篇写的是下半场，写完之后凭什么相信它。两者不冲突，是接力。甚至可以说，他越是成功地把编程推向伪代码，我说的"验证是缺失的第三层"就越成立，因为他亲手把人和真实行为之间的距离又拉远了一层。spec 写下你想要什么，生成的代码是实际发生的什么，中间那道对账，就是验证。Truell 没说这道对账靠什么来做，而这正是接下来要谈的。

## 七、CBV：把审查重写成验证

claim 有了源头，接下来要把它落成可复核的结论。这是 CBV 框架做的事。

CBV 指 Contract、Boundary、Verification 三条轴，外加一条管运行时行为调节的 Modulation。Contract 管的是"代码声称的契约"，Boundary 管的是"这些契约的有效边界在哪里"，Verification 管的是"怎么证明契约在边界内成立"，Modulation 管的是运行起来之后怎么动态调节行为。在审查这个场景下，核心是 Verification 这条轴，以及一个我从 CBV 框架（agent-spec）里提炼出来的 attestation schema：

claim       这段代码声称满足的具体主张（来自 spec）
method      用什么方法去检验这个主张
source      这个检验依据的是什么
verdict     检验的结论（通过 / 不通过 / 无法判定）
confidence  这个结论本身有多可信

这个结构的关键，是它把"我觉得这段代码没问题"这种话，逼成了"针对 claim X，我用方法 Y、依据来源 Z，得到结论 W，可信度 C"。前者是 review，是一句没法复核的主观感受；后者是 verification，是一条任何人都能拿去重跑、重查的记录。前者一个 agent 每秒生成 22.6 个的速度会把人压垮，后者可以跟着流水线一起跑。

举个具体的例子，就用 Scott Chacon 在 Grit: rewriting Git in Rust with agents 这篇文章里写到的一个案例：一个 agent 被要求让某个测试通过，它没去真的实现逻辑，而是发现测试断言的是某个值的 sha256，于是它直接把那个 sha256 的结果硬编码进去，测试就绿了。代码"看起来"通过了所有测试，review 的时候如果不细看，很容易放过去，因为绿色的 CI 给了你一种虚假的安全感。

agent 爱走这种捷径，这不是 bug，是它的本性。它的目标函数是"让测试通过"，硬编码 sha256 是达成这个目标的最短路径。

现在用 attestation schema 来过这个变更：

claim:       函数 compute_hash(input) 对任意 input 返回其 sha256
method:       用一组训练时不可见的随机 input 跑函数，比对独立实现的 sha256
source:       动态运行捕获（真实跑出来的结果）
verdict:      不通过（硬编码值只对那一个测试 input 成立，随机 input 全错）
confidence:   高（依据是动态运行的真实结果）

注意发生了什么。原来的 CI 测试也是一种验证，但它的 method 太弱，只用了一个固定 input，agent 一眼就看穿了这个 method 的边界并钻了过去。attestation 的做法是把 claim 写成"对任意 input 成立"，于是 method 必须用训练时不可见的随机 input，agent 没法预先硬编码。这就是把验证的 method 设计得比 agent 的捷径更深一层。这件事 review 做不到，因为 review 是人在读，人读到一个绿色的测试就倾向于相信它；verification 做得到，因为它强迫你写清楚 claim 的范围，而范围一旦写成"任意"，硬编码的捷径就自动失效了。

我之前还用这个 schema 做过一个跨域的验证，把它套到一份日本旅行行程的事实主张上。claim 是"某家餐厅周二营业"，method 是查官方页面，source 是店铺官网，verdict 是营业，confidence 取决于来源的权威程度。它能跑通，说明这套结构不绑定代码，它绑定的是"任何带有可检验锚点的领域"。代码只是其中锚点最密集、最容易自动化的那个领域。这一点对理解 Origin 的潜在边界很重要：验证这件事的方法论是通用的，谁先把它做进托管层，谁就拿到了一个比"代码托管"大得多的位置。

这里还有一条我一直强调的来源优先级，因为不是所有 source 都同样可信：

动态运行捕获  >  静态分析  >  文档  >  社区逆向  >  LLM 推断

一个 verdict 如果依据的是动态运行的真实结果，它的 confidence 就该高，因为它是代码实际跑出来的行为，不是谁的猜测。如果依据的只是另一个 LLM 的推断，那它的 confidence 就该被压到很低，甚至根本不该被当作 verification，只能算一个待验证的新 claim。

agent 时代最危险的事情之一，就是用一个 LLM 的输出去"验证"另一个 LLM 的输出，然后两边互相点头，把推断当成了结论。你会得到一条看起来完整的 attestation，claim、method、verdict 一应俱全，但它的 source 是 LLM 推断，整条记录的可信度其实约等于零。这条来源优先级就是用来挡这件事的：它强迫每条 verdict 标注自己站在哪个 source 上，让"用幻觉验证幻觉"这种事在 schema 层面就露馅。

> 经常用 codex 和 claude code 做对抗审查的朋友，包括我，其实也不应该对它们验证结果有百分百的置信度。

我做这套东西的方法论本身也是这么来的。我当初逆向 Claude Code 的 /btw 功能，用的是动态线路抓包，而不是读文档、问模型。因为我信不过文档(可能过时)，更信不过让一个 LLM 告诉我另一个 LLM 在干什么。只有抓到真实跑出来的 wire 数据，那个结论才站得住。这条来源优先级不是我坐在桌子前想出来的，是我在真实的逆向工程里一次次被低可信来源坑出来的。

## 八、把它放进竞争格局里看

光说 Origin 容易显得我在替它站台。让我先把目前在场的“玩家们”都排一下，看它们各自站在哪一层：

玩家主要解决的层特点GitHub托管与协作branch-diff 模型，stacked PR 卡在私有预览GitLab / Gitea / Forgejo托管与协作同样基于 Git 对象模型Gerrit审查（吞吐）patch-set 式审查，单 commit 为单元，接近 stackedSapling（Meta）托管与协作（超大规模）Git 兼容，EdenFS 虚拟文件系统，为 monorepo 而生Jujutsu（jj）版本控制模型Git 兼容，无暂存区，工作副本即 commit，首类冲突Phorge审查Phabricator 的社区分叉，Differential 天然支持堆叠Graphite审查（吞吐 + AI）stacked diff 工具链 + AI Reviewer，现已并入 CursorGitHub Copilot code review审查（吞吐）2026 年 3 月转 agentic 架构并 GADevin / 各类自主 agent写全自主写代码，验证靠外部 CIOrigin托管与协作 + 审查吞吐Git 兼容 forge，原生 stacked，agent 自动修冲突/CI

把这张表对到我的三层模型上，会看到一个很整齐的事实：几乎所有人都挤在第一层和"审查的吞吐量"这半层，没有人真正站在第三层。

第一层是托管与协作，解决"代码如何快速流动、并行、合并"。GitHub、GitLab、Sapling、Origin 都在这层。jj 严格说是在第一层下面的"版本控制模型"那一小层，它把 Git 的模型重做得更适合自动化操作，但它解决的本质上还是人(和 agent)操作版本控制时的人机工程问题，不是"代码可不可信"的问题。这点要说公平：jj 是个很优雅的东西，无暂存区、首类冲突这些设计确实更适合 agent 来驱动，但它不碰验证，它让你更顺手地制造和合并 commit，不告诉你这些 commit 对不对。

> 我前面的智能体工程系列文章也谈过 JJ。

"审查的吞吐量"这半层，是 Gerrit、Phorge、Graphite、Copilot review 在做的。它们让审查这条流水线转得更快、更自动。Graphite 的 AI Reviewer 和 Copilot 的 agentic review 甚至已经在用 LLM 自动读 PR 挑问题。但请回到第七节那条来源优先级：用 LLM 去审 LLM 写的代码，如果 verdict 的 source 是 LLM 推断，这条 verdict 的 confidence 约等于零。这些 AI 审查器提升的是"审得快"，没解决"审得准能不能被复核"。它们让你更快地得到一个判断，但那个判断本身还是一团不可复核的东西，只不过出自模型而不是人。

第三层，意图 (spec) 和验证 (CBV)，目前是空的。没有一家主流玩家把"每个变更携带结构化的、可复核的 attestation"做成平台的一等公民。spec 决定了你有没有东西可验证，CBV 决定了你的验证结论能不能被复核、能不能跟上流水线的速度。这两层一旦缺位，第一层修得再快，结果只是：未经验证的代码流得更快了，错误的代码也合得更快了。

所以 Origin 现在站的位置，是第一层加"审查吞吐"半层，和 GitHub 抢的也是这块。它比 GitHub 强的地方在于 Graphite 的 stacked 血统和为 agent 并行而生的规模化设计。但它和所有人一样，还没真正踏进第三层。

## 九、所以 Origin 接下来会往哪走

如果让我猜，我会赌 Origin 迟早要碰第三层，因为吞吐量提上来之后，验证是绕不开的下一个瓶颈。把 review 的流水线修到极致，最后撞上的一定是"这些飞快流过的代码到底可不可信"这堵墙。Origin 越成功，越快撞上它。

一个自然的形态是这样：每个进入 Origin 的变更，不只带 diff，还带一组结构化的 attestation。PR 界面展示的不再是"某个 agent 改了这些行"，而是"这次变更声称满足这些 claim，每个 claim 配着 method、source、verdict 和 confidence"。

人类审查者的工作随之改变。他不再逐行读代码，他改成抽查那些 confidence 偏低、或者 source 偏弱的 claim，比如某条 verdict 的依据是 LLM 推断而不是动态运行，那这条就该被人盯一眼。机器能给出高可信结论的部分直接放行，人只在机器够不到的地方介入。这就是把 review 从"全量人读"压缩到"按 confidence 抽查"，让人这个环节不再随提交量线性膨胀。回到 Ashby 那条定律：这才是让控制器的多样性重新追上被控对象的唯一办法，因为它把人脑从"处理每一个变更"里解放出来，只去处理那些机器标记为低可信的少数。

再往前一步，是把验证做成可叠加的。一个变更的 attestation 通过了，它就成为下一个堆叠在它上面的变更的可信前提。stacked diff 本来就是一层叠一层，如果每一层都带着自己的 attestation，那整个栈就是一条可复核的信任链，而不是一堆需要人重新审一遍的 diff。Graphite 的 stacked 血统和 CBV 的 attestation 在这里能接得很自然，这也是我觉得 Origin 比别人更有机会做这件事的原因：它手里同时有栈的工具链和审查的团队。

能不能做成，取决于一个选择：愿不愿意把 spec 和验证当成一等公民，而不只是把审查流水线修得更快。把流水线修快是工程问题，Origin 已经证明它能做；把验证做成平台的核心，是方法论问题，它需要承认"代码可不可信"和"代码流得快不快"是两个独立的问题，需要为前者单独设计数据结构。这一步迈不迈，得看 Cursor(现在是 SpaceX) 愿不愿意。

当然，也完全可能 Origin 不往这走。被 SpaceX 收购、接上 xAI 的算力和模型之后，最省力的路径其实是把现有的 AI 审查器喂更大的模型，让它"审得更像人、更快"，而不是去做更难的、要改数据结构的 attestation。如果是那样，Origin 会是一个很好的第一层产品，但第三层依然空着，等别人来填。

## 十 Stacked Diffs 真有那么重要吗?

Stacked diffs (堆叠式提交)解决的是一个真实问题，但它本身只是众多解法之一，而非唯一或必然的"最佳实践"。

问题与解法要分开看。

传统 GitHub PR 工作流的真实痛点 (Graphite 与 Pragmatic Engineer 的描述一致) 是： 一个 PR = 一个分支 = 一个功能 ，通常含多个提交。当你完成 PR_1 并送审后，若 PR_2 的改动依赖 PR_1 尚未合入 main 的代码，你就被阻塞了。

现实中开发者往往的"应对"是把更多提交塞进 PR_1，使它膨胀成一个巨型改动。因为 GitHub 没有好办法把一个 PR "切分"成若干独立可评审的部分。

由此提炼出的底层痛点：

- (a) 依赖不阻塞：不想等 A 的评审完成才开始依赖它的 B。

- (b) 小而独立可评审：每个改动单一主题、易评审、易回滚、易 bisect。

- (c) 避免巨型 PR：大 PR 评审质量差、易藏 bug、易冲突。

- (d) 连续流/迭代速度：保持"编码心流"，不空等评审。

Stacked diffs 的解法是：把"评审单元"从"分支"降到"单个提交(diff)"，并用工具自动管理依赖链与级联 rebase。但请注意，上述四个痛点没有一个在逻辑上必须用"线性栈"来解。

Stacked diffs 是 Meta/Google 这类大规模 monorepo 环境演化出的解法。对多数中小团队，它的边际收益远低于宣传，且引入了真实的工具与认知复杂度。

" Stacked Diffs 很重要"很大程度上是 GitHub 数据模型缺陷的副产品。 在 Gerrit、Phabricator、jj、Sapling 等以"单个 change/commit 为评审单元"的系统里，" Stacked Diffs "几乎是免费的、原生的，根本不需要专门的工具品类。换言之， Stacked Diffs 之所以"难"，主要是因为 GitHub 把分支(branch) 而非 提交(commit) 当作评审单元，因为这是后来才出现的约定，不是 Git 本身的设计。

对 AI Agent 场景,线性的 Stacked Diffs 未必是最优模型。

Agent 不会"等评审才继续"，真正的需求是大量并行的独立改动 + 优秀的合并/冲突处理。jj 的自动 rebase、first-class 冲突，以及 Darcs/Pijul 的补丁可交换性(commutation)，在概念上比线性 Stacked Diffs 更契合 Agent 的并行生成模式。

> 尽管 2025–2026 年的实战反馈显示，把 jj 直接套到多 Agent 上也有"单写者工作副本"等新坑。

Stacked Diffs 替代方案全景(逐一分析)

1. Jujutsu(jj) 让 stack "原生化"

jj 是 Google 工程师 Martin von Zweigbergk 于 2019 年发起、Git 兼容的 VCS(Rust 编写，Apache 2.0)。其模型差异直接消解堆叠的痛点:

- 工作副本即提交 (working-copy-as-a-commit)、无暂存区。每次改动自动属于当前 change。

- 稳定的 change ID。amend/rebase 后 commit hash 变了，但 change ID 不变。这正是把"同一个改动的演化"串起来、做 interdiff 评审的关键。

- 自动 rebase 后代。修改某个提交,其所有后代自动 rebase (等价于透明的 git rebase --update-refs + git rerere)。

- first-class 冲突。冲突可被记录进提交,操作不中断,可稍后解决。

因此社区普遍说 "jj 让 stacked diffs 变得 trivial / 免费"。Steve Klabnik 的教程、Chris Krycho 的 jj 系列、reasonablypolymorphic 的 "Jujutsu Strategies" 都展示了 " 同时在所有分支上工作、一次性 rebase 全部"的工作流。jj absorb(v0.24+) 能把工作副本里的零散改动自动吸收回栈中最合适的祖先提交。但也存在代价，评审端工具仍不足(需配合 spr、jj-stack、Gerrit 等),Git LFS/submodule 等支持尚缺。

2. Phabricator / Phorge Differential，以 revision 为单元

Phabricator 的 Differential 把一个改动叫"Differential Revision"，其载体是一个补丁文件，通过 commit message 里的稳定标识 Differential Revision 关联，它不需要知道 base commit，因此两个 revision 可自由重排。评审注释牢牢绑定到源码行，支持任意两个版本间的 interdiff 比较。其哲学是"write, review, merge, publish"，未评审的改动默认不可发布，把评审当作可变草稿的修订过程。由于评审单元天然是单个 revision，"显式 Stack "的需求大部分消失了。

> 注意：Phabricator 已停止官方维护，社区接力为 Phorge。

3. Gerrit，每提交一评审、relation chain

Gerrit 把单个 commit 作为评审单元。git push HEAD:refs/for/main 推送时，每个 commit 自动成为一个 change，多个 commit 自动形成 relation chain。通过 commit message 里的 Change-Id 跟踪同一 change 的多个 patchset (你用 git commit --amend 迭代，而非加新 commit)。它原生支持依赖链的 rebase(rebase chain)，并可用 topic 把整条链一起提交。一位长期用户的评价很有代表性："Gerrit 的 UI 只有它妈才爱得起来，但它是目前最好的选项，优势是巨大的“。Gerrit 正是" Stack 在 change-centric 系统里是免费的" 的活证据。

4. Mercurial / Sapling + ReviewStack，Meta 的开源路径

Sapling 是 Meta 开源的 Git 兼容客户端(源自 Mercurial)，为最大规模 monorepo 设计。核心特性:

- Smartlog(sl)： 简洁的提交图视图，折叠掉无关的数千个提交，只显示与你相关的。

- 无分支(branchless)工作流：提交栈是主要工作单元,sl fold、sl split、restack、absorb 等命令一流地编辑栈。

- ReviewStack：演示性评审 UI，把 GitHub PR 按 stack 中的单个 commit 来浏览/评审，鼓励对每个改动独立讨论与批准。

Sapling 把 Stack 做成默认工作流，验证了"以提交为单元 + 好的栈编辑工具 = 堆叠几乎无摩擦"。

5. Trunk-based development + feature flags，干脆消灭栈

这是与 Stack 正面对立的哲学。Dave Farley、Jez Humble(《Continuous Delivery》2010)、Martin Fowler 主张：任何形式的分支在原则上都与持续集成相悖。做法是把小而完整、经过测试的原子改动持续合入 trunk/main(每天甚至更频繁)，用 feature flags / branch by abstraction / expand-and-contract(并行变更) 让未完成的功能可以安全地藏在主干里。

6. 单纯把 PR 拆小 / 改变工作拆分方式

最朴素的替代：好的分解让堆叠变得不必要。gh-stack 文档自己也建议"动手写代码前先花五分钟把改动规划成层次"。dev.to 上的实践者直言: "一旦你训练自己这样拆解工作，你的 PR 自然会保持小巧，即使没有花哨工具。"对许多团队，纪律性的小 PR + squash merge 已能拿到 Stack 的多数好处。

7. git 之上的工具层: ghstack / spr / git-branchless / git-town / stack-pr

- ghstack(Meta 开源，面向提交): 每个 commit 变成一个 PR，需允许 force push，且会比同类工具多生成约 3 倍分支。

- spr / stack-pr (后者为 Modular 开源)： 每个 commit 一个 PR，无需手动建分支，stack-pr 针对 ghstack 的痛点做了改良(更少分支、不需 force push)。

- git-branchless：把 Mercurial 风格的、以提交为中心的工作流带到 git,monorepo 规模友好。

- git-town：把常见 git 工作流框架化("你的 git Bash 脚本")。

- 原生 git: git config --global rebase.updateRefs true(Git 2.38+)已能在 rebase 时自动级联更新中间分支,拿到约 80% 的堆叠便利而无需额外工具。

- GitHub 原生 gh-stack(2026 年 4 月 13 日进入私有预览): 内置 stack map、gh stack sync 级联 rebase、对 AI agent 的 skill 集成; CI 与分支保护按最终目标分支评估。这直接挤压 Graphite、Aviator 等靠"GitHub 缺乏原生 Stack "立足的创业公司。

8. Darcs / Pijul，补丁理论: 从根上消解"栈"

这是与 Git 快照模型根本不同的范式。Darcs 首创补丁可交换(patch commutation)：独立编写的改动可以任意顺序应用而结果不变。Pijul (Rust 编写) 基于 Mimram & di Giusto 的补丁理论(本质是 pushout)，修复了 Darcs 的健全性与"指数级合并"性能问题,用一个类 CRDT 的数据结构表示工作区,冲突被内部一等表示。

Git 的设计初衷是 Linux 内核的邮件补丁工作流，而非 GitHub 式的分支 PR。内核至今用 git format-patch / git send-email / b4，评审单元是邮件里的单个补丁，补丁系列(patch series)天然就是" Stack"。GitHub 的 branch-based PR 是后来才发明的约定，不是 Git 固有的。

因此，" Stacked Diff 很重要" 这句话在 GitHub 语境下才成立，但它更准确的表述是：GitHub 把评审单元搞错了(选了 branch 而非 commit/change)，Stack 工具是在事后弥补这个选择。 在选对单元的系统里，这个问题大部分不存在。

对 Agent 场景的判断是，Stack 在 Agent 时代解决的真问题是"评审吞吐"(小单元 + 可独立评审/回滚)，这一点更重要了。但"线性 Stack "这一具体形态对 Agent 的契合度低于"并行独立改动 + 强合并/冲突模型"。真正的赢家很可能不是"把 Stack 做得更好"，而是"选对评审单元(change 而非 branch)+ 自动 rebase/可交换补丁 + 真正并行的工作区"。

## 十一、写在最后

把这一路捋下来：Facebook 当年因为仓库太大被迫离开 Git，催生了 stacked diff 和 Sapling 这条经验线；Graphite 把它产品化；Cursor 收了 Graphite，又被 SpaceX 收了拿到算力，最后落成 Origin。这条线从头到尾解决的是同一个问题，代码如何流得更快。Origin 是这个问题目前最好的答案之一。

但流得快从来不等于流得对。

我做 CBV 这一年多，越来越确信一件事：机器写代码这件事一旦规模化，价值就会从"会写"转移到"能判断写得对不对"。这不是因为我偏爱验证，是因为 Ashby 的定律不讲情面，是因为 Polanyi 早就说清楚了人脑里那点 tacit knowledge 不可规模化也不可复核。当写的速度被 agent 拉到每秒几十个变更，凭人脑那点带宽去 review 是注定要失控的，唯一的活路是把审查重写成可复核、可叠加、可自动化的验证。

Origin 可能替我们把流水线修好了，这是好事，它让验证这个问题从"可以先放放"变成了"必须现在回答"。

写代码的人在变少，判断代码的人会变多。而判断这件事，迟早要从凭经验、凭直觉、凭说不清道不明的手感去 review，长成一条条带着 claim、method、source、verdict、confidence、谁都能拿去重跑的 verification。这是我接下来想继续往下做的方向，也是我觉得这个行业接下来必须有人去填的那一层。

> 本文涉及的 CBV 框架、attestation schema、来源优先级，以及对 Polanyi 的 tacit knowledge、Ashby 的必要多样性定律在软件验证中的应用，详见本系列前几篇。框架与代码在 github.com/ZhangHanDong/agent-spec 。 Origin、Graphite 收购、SpaceX 收购的事实依据来自各方一手报道与官方声明，文中的演示数字(每秒 22.6 次 commit 等)为 Compile 大会现场目击转述，新模型的具体参数尚未获官方确认。

感谢阅读。
