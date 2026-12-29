# Summary

本文基于vLLM 0.31.0在NVIDIA L4和DGX Spark上的实测，详解开源模型部署调优。核心观点：KV池决定并发上限而非参数量；需同时监控TTFT、TPOT、P99 ITL和吞吐四个指标；Chat流量应优先优化P99 ITL而非单纯追求吞吐；前缀缓存可显著降低首字延迟；FP8量化和投机解码能提升性能但需实测验证；vLLM与SGLang选择取决于流量形状，等长高并发选SGLang，混长

Source: https://x.com/shao__meng/status/2114338390225326148?a=376h14TsYs2CqiLVxhE&s=12


---

# @shao__meng
**meng shao**

Source: https://x.com/shao__meng/status/2114338390225326148?a=376h14TsYs2CqiLVxhE&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @shao__meng (meng shao)

- ID: `2114338390225326148`
- URL: https://x.com/shao__meng/status/2114338390225326148

[推文 2114338390225326148 正文](../_tweets/48/2114338390225326148--2a82a30effa4973f2171aec086bef2fa39896c5f10938473cad9068c310755f9.md) <!-- radar-tweet lf -->
