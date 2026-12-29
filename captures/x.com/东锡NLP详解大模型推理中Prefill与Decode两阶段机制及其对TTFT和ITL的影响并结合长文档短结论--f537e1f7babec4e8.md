# Summary

本文详解大模型推理中Prefill与Decode两阶段机制。Prefill并行处理长输入，受计算能力影响；Decode逐token生成输出，受内存带宽限制。文章通过“读长文档给短结论”与“写长演讲稿”两个场景，解释TTFT和ITL差异，并介绍chunked prefill、prefill/decode分离及prefix caching等优化策略，帮助读者精准定位AI响应慢的瓶颈所在。

Source: https://x.com/dongxi_nlp/status/2099713825402425623?s=12


---

# @dongxi_nlp
**Dongxi 东锡 NLP**

Source: https://x.com/dongxi_nlp/status/2099713825402425623?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @dongxi_nlp (Dongxi 东锡 NLP)

- ID: `2099713825402425623`
- URL: https://x.com/dongxi_nlp/status/2099713825402425623

[推文 2099713825402425623 正文](../_tweets/23/2099713825402425623--4241f615a1bfe49ed088c0bc2505286f9eac2ad1335851bffc35643cb75979ad.md) <!-- radar-tweet lf -->
