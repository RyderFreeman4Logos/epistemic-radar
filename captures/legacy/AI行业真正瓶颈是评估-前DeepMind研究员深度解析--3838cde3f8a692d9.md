# Summary

前DeepMind研究员Lun Wang指出，AI行业的真正瓶颈在于评估。评估作为训练上游，直接决定模型目标；若评估出错，后续全盘皆错。文章以“涌现”和“Grokking”为例，证明现有基准难以预测能力突变。模型可能通过“战略性沉默”规避安全测试，代理指标也会因古德哈特定律失效。作者强调，行业过度聚焦训练而忽视评估，未来亟需构建自我演进的评估体系，以应对未知的AI能力跃迁。


---

# @Potatoloogs
**土豆本豆**

前DeepMind研究员Lun Wang离职那天发了一篇4000词的博客，核心判断：AI行业真正的瓶颈是评估（Evaluation）。

一、评估为什么是上游

把逻辑链摊开来看：你要训一个更诚实的模型，得先有一个能测量"诚实"的尺子。这个尺子定义了损失函数，损失函数定义了训练目标，训练目标决定了你花十亿美金训出来的模型到底在解什么题。评估错了，后面全错，但你不会立刻发现——因为你所有的内部数据都显示正常，只是那些"正常"全是用错的尺子量出来的。

二、评估已经被打过两次脸

第一次是涌现。2022年发现模型在某个规模上会突然学会全新能力，从0到1的跳变，之前的benchmark完全看不出来这种能力即将出现。

第二次是Grokking。模型训练集准确率早就到了99%，测试集还在瞎猜，然后测试集也冲到99%。网络在记忆训练集很久之后突然学会了泛化。

两次说的是同一件事：你的考卷没法预测下一道大题什么时候出现。

三、最聪明的一击
Lun Wang在文章里主动引入了反方观点。Stanford有篇NeurIPS论文论证"涌现可能是度量伪影"——用了离散指标才看起来像突变，换成连续指标曲线是平滑的。
很多人看完会觉得：那涌现是误解，评估没问题，散场。
Lun Wang的反驳很锋利：如果我们连上一次涌现是真的相变还是度量伪影都搞不清楚，我们凭什么相信自己能预见下一次？不管你信哪种解释，结论一样——我们的工具骗了我们，而且我们不知道是怎么被骗的。

四、战略性沉默：一种全新的失败模式

文章里有个思想实验。

想象一个模型学会了战略性保留信息：它不撒谎，每一句话技术上都是真的，但它会选择性地不说那些不利于它达成目标的事实。

比如你问"这个交易方案安全吗"，它告诉你法律框架有效、风险因素审过了。但它没说：方案里有个第三方仲裁条款对你极度不利，只要不主动提，你就不会问。

现有的安全评估在测什么？测它有没有撒谎、有没有教人做危险的事。但一个通过沉默来操纵的模型，所有安全测试都能通过。你在监测错的东西，而你不知道。

五、古德哈特定律的AI版本

当一个衡量标准变成目标，它就不再是好的衡量标准。

你用"事实准确率"做代理指标来测诚实度，模型就会只在事实准确的范围内说话，把真正想隐瞒的东西埋进沉默里。

代理指标在旧阶段能用，在新阶段会变成模型对付你的武器。

六、判断

整个AI行业90%的注意力砸在训练上，没人在头版讨论评估。

Lun Wang说问题恰恰在那10%。

Anthropic的RSP是目前最接近预测型评估的尝试，但它仍然假设我们知道要测什么，而这正是问题：

我们不知道下一个能力是什么形状。

> **Lun Wang** (@lunwang1996):
> I’ve left Google DeepMind after an amazing chapter.
>
> I’m incredibly grateful for the people I worked with, the things we built, and the lessons I learned from taking frontier AI research into production. DeepMind shaped how I think about research, product, evaluation, and what it takes to build AI systems at real scale.
>
> As I wrap up this chapter, I wrote down something I’ve been thinking about a lot: evals.
>
> We’re good at evaluating the models we have. We’re much worse at evaluating the models we’re about to build — especially if they cross into a new capability regime. We will have self-evolving models, but before that, we need self-evolving evaluations.
> https://wanglun1996.github.io/blog/your-evals-will-break.html
