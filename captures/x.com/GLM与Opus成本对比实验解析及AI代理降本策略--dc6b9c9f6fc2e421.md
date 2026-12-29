# Summary

本文解析Snowflake CEO的GLM与Opus成本对比实验。GLM原始Token消耗约为Opus的2倍，主因是多轮上下文重发、工具调用粒度粗及缓存命中率低。分析显示，差距几乎全来自少数“螺旋失败”的尾部案例，正常任务下GLM仅多耗17%。若将缓存命中率统一归一化至90%，GLM实际成本反比Opus低约48%。文章指出，AI代理场景的成本优化应聚焦尾部稳定性与调用框架设计，而非单纯比较单价，分

Source: https://x.com/shao__meng/status/2070318876345475420?s=12


---

# @shao__meng
**meng shao**

Snowflake CEO @RamaswmySridhar 做了一个深度实验，对比 GLM vs Opus 成本，发现 GLM token 消耗是 Opus 的 2 倍？

先看看实验设计
· 任务集：103 个 dbt 任务，每模型跑 3 轮，同一 harness、同一任务集——变量控制扎实
· 原始 token：GLM 860M vs Opus 439M，约 2× 差距

Token 差距的三个原因
· 平均轮次/轮：99  vs.  80，多轮 = 每轮重发全量上下文，token 按轮次线性放大
· 工具调用粒度：一次一查  vs.  SQL批量，原子化调用产生大量重复上下文回传
· 缓存命中率：53%  vs.  96%，缓存未命中部分按全价计费，是成本杠杆最大的一环

关键洞察：尾部效应而非整体劣化
· 两个模型都能解决的任务上，GLM 只多用约 17% 的调用，远不到 2×
· 2× 的差距几乎全部来自尾部失败案例：GLM 在某些任务上陷入 400+ 次调用的"螺旋失败"
· 这说明 token 消耗是重尾分布：少数失控任务主导了整体均值。这同时也意味着——GLM 的稳定性/收敛性是比"单价"更值得关注的实际问题

成本重算的方法论
作者把两者统一归一化到 90% 缓存命中率后比较：
· GLM-5.2 (Fireworks)：$1.12/session
· Opus-4.7 (Anthropic)：$2.14/session
· → GLM 便宜约 48%

可以借鉴的三个点
· 指标要分层：token 量、调用次数、单价、缓存率、稳定性是五条独立的轴，混为一谈会得出错误结论
· 尾部决定均值：在 agentic 场景，少数失控会话主导成本与体验，优化应优先砍尾部而非压单价
· harness 即杠杆：缓存率、批量化、轮次控制都受调用框架影响——同一模型换个 harness，经济性可数量级变化。结尾的 coco harness 预告正是这个论点的延续。

> **sridhar** (@RamaswmySridhar):
> Follow-up to my GLM vs Opus thread: let's talk cost.
>
> We ran 103 dbt tasks x 3 trials on each model. Same harness, same tasks.
>
>  GLM: 860M tokens
>  Opus: 439M tokens
>
>  That's ~2x. But the "why" is more interesting than the number.

![image](https://pbs.twimg.com/media/HLtACDqaEAAoybJ.jpg?name=orig)
