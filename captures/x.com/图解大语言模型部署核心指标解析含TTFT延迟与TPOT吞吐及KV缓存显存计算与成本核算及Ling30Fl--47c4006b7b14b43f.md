# Summary

本文系统讲解大语言模型自部署的核心指标与优化策略。涵盖延迟（TTFT、TPOT）、吞吐（QPS、连续批处理）、资源（显存、KV Cache）及成本核算方法。以Ling-3.0-Flash在DGX Spark上的实测为例，深入剖析了并发扩展中的假性断崖、KV Cache超配陷阱、长上下文解码降速规律及投机采样统计误区。文章还对比了不同硬件选型建议，并推荐了vLLM压测、Prometheus监控等实用

Source: https://x.com/wquguru/status/2093634146082152683?s=12


---

# @wquguru
**WquGuru**

Source: https://x.com/wquguru/status/2093634146082152683?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @wquguru (WquGuru)

- ID: `2093634146082152683`
- URL: https://x.com/wquguru/status/2093634146082152683

[推文 2093634146082152683 正文](../_tweets/83/2093634146082152683--fc93939317ba57c7e1cd36bc8af2ab79744cea466a1046667482908629b1ab8f.md) <!-- radar-tweet lf -->
