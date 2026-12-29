# Summary

本文解析MiroThinker 1.5的Agent上下文压缩技术。该方法在256K上下文中塞入400次工具调用，核心是对历史Observation进行物理掩码，仅保留最近K轮原文，其余替换为占位符，但完整保留所有Thought。其反直觉之处在于：密集的Thought链本身已提取了Observation的关键信息，相当于模型对每次工具返回的“信息切片”。因此，保留的Thought链自然形成了一份高保

Source: https://x.com/yan5xu/status/2010986304050503728?s=12


---

# @yan5xu
**yan5xu**

刚深扒了一下 MiroThinker 1.5，他们这套 Agent 压缩方式有点邪门，但看懂了觉得确实有用。
核心解决的是「怎么在 256K 上下文里塞进去 400 次 Tool Use」的问题。
他们做了一个极其大胆的操作：对ReAct历史上 think-action-observation 中的的 Observation（工具返回结果）进行物理掩码。
除了最近 K 轮保留原文，之前的几百轮 Tool Result 全部替换成一句 "Tool result is omitted to save tokens"。但是完整保留了所有的 <thought>。
这里面有一个非常反直觉的地方，这个 agent 本身就是在做 deep research，那他只留最近 K 轮，也就是 5 轮的原文，前面都没有了，还怎么能回答问题。
这就有一个非常隐晦但关键的前提：只要 Thought 足够密，它其实就是在无限逼近 Summary。
每一次 Thought 的生成，本质上都是模型对当前 Observation 的一次信息切片。T1 产生时已经把 O1 里的关键数据“吃”进脑子了。

虽然 O1 被替换成了占位符，但 T1 还在。T1 就成了 O1 的“信息压缩包”。不需要额外挂一个 Summary Agent，这条完整的 Thought 链，本身就是一份不断增量更新的、高保真的「动态摘要」。

![image](https://pbs.twimg.com/media/G-h0jnUa0AAvBom.jpg?name=orig)

---

对照可以看看这个压缩办法，也是保留 tao 过程
https://x.com/yan5xu/status/2007982011433296005?s=20

> **yan5xu** (@yan5xu):
> @xDinoDeer 我想到一个很棒的低成本压缩方式，agentic loop 里面每个 fc 有结果之后，拿到小模型总结这次调用做了什么，形成一个 log，因为缓存命中了，所以成本不会太高；到达上下文阈值之后，就可以通过 log+summary，开新 session；上下文最大限度保留
