# Summary

本文深入解析LLM中KV缓存机制。首先解释为何生成token时保留K/V而通常不缓存Q，因历史Q已完成计算且因果注意力下旧状态有效。接着分析前缀缓存如何复用相同文档前缀以节省预填充开销，并讨论序列增长带来的显存压力。最后结合DeepSeek-V4.1-Flash架构，探讨跨层共享KV表示及编码器-解码器结构对全局KV来源的影响，展示不同场景下缓存策略的优化与局限。

Source: https://x.com/dongxi_nlp/status/2098945504289669481?s=12


---

# @dongxi_nlp
**Dongxi 东锡 NLP**

Source: https://x.com/dongxi_nlp/status/2098945504289669481?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @dongxi_nlp (Dongxi 东锡 NLP)

- ID: `2098945504289669481`
- URL: https://x.com/dongxi_nlp/status/2098945504289669481

[推文 2098945504289669481 正文](../_tweets/81/2098945504289669481--c93e09404862e4aa6d8084cbbca9b099ef4f71480861df9ffb309737204a3b25.md) <!-- radar-tweet lf -->
