# Summary

本文详解从GPT-2到KimiK3的架构演进。KimiK3参数为GPT-2的22580倍，但核心在于架构创新：采用线性注意力与DeltaNet解决KV缓存瓶颈，引入Gated Delta实现自适应记忆衰减，结合MLA与MoE提升效率。AttnRes机制通过选择性检索早期表征优化残差流。总结指出，模型进步不仅靠规模，更依赖针对记忆管理、状态更新和检索机制的精准架构改进。

Source: https://x.com/waterloo_intern/status/2081762065392541951?s=12


---

# @waterloo_intern
**ali**

Source: https://x.com/waterloo_intern/status/2081762065392541951?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @waterloo_intern (ali)

- ID: `2081762065392541951`
- URL: https://x.com/waterloo_intern/status/2081762065392541951

[推文 2081762065392541951 正文](../_tweets/51/2081762065392541951--099511e4d19686d0419a4a0a03cbbb6bc6c32b8adf3c10aa86a5dd5a4a169c07.md) <!-- radar-tweet lf -->
