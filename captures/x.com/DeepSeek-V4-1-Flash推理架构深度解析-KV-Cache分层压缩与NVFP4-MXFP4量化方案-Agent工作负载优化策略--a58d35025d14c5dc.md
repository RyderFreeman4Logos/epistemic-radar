# Summary

本文解析DeepSeek V4.1 Flash推理架构，重点分析KV Cache优化。采用Local SWA与Global Main KV分层设计，利用NVFP4和MXFP4量化技术，实现每Token约890字节持久化存储。通过Layer维度压缩、Top-K索引及UVA大页读取Engram，优化Agent场景Prefill负载。作者建议基于Session感知缓存替代Request级缓存，以支持订阅

Source: https://x.com/soup233328077/status/2098027540845834574?s=12


---

# @soup233328077
**姓名姓名不能为姓名**

Source: https://x.com/soup233328077/status/2098027540845834574?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @SuJinYan123 (susun)

- ID: `2097987860305703271`
- URL: https://x.com/SuJinYan123/status/2097987860305703271

[推文 2097987860305703271 正文](../_tweets/71/2097987860305703271--5bd7ecae69033dc38bfe3437e8166b18c8d75f2520e70c60131f96de5aeb7490.md) <!-- radar-tweet lf -->

---

### T2 @soup233328077 (姓名姓名不能为姓名)

- ID: `2098027540845834574`
- URL: https://x.com/soup233328077/status/2098027540845834574

[推文 2098027540845834574 正文](../_tweets/74/2098027540845834574--cb01e75f01a6453e38d1f2776bfeda394d1fad2db02ab32e0f6be9e06cf3d936.md) <!-- radar-tweet lf -->
