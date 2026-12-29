# Summary

SkyRL团队通过四类系统优化，将GLM-5.3-Flash在B200上的单序列训练上下文扩展至100万token，峰值显存约144.5GiB，较Megatron基线提升64倍。核心优化包括：让稀疏注意力真正运行在稀疏核上并分片indexer；实施激活重算与CPU offload以平衡显存与速度；引入上下文并行（CP）支持KDA和DSA；以及去除不必要的fp32升精度。实验表明，真实文本数据比随机

Source: https://x.com/shao__meng/status/2113456593681756491?a=MIATiE0FQcIHA4_kVIo&s=12


---

# @shao__meng
**meng shao**

Source: https://x.com/shao__meng/status/2113456593681756491?a=MIATiE0FQcIHA4_kVIo&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @shao__meng (meng shao)

- ID: `2113456593681756491`
- URL: https://x.com/shao__meng/status/2113456593681756491

[推文 2113456593681756491 正文](../_tweets/91/2113456593681756491--9a9ee1e814d95dbd702aef7f0ff2e6f99cdc0ed30b9c5c2557e2b11b26ef5772.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @avigyabasnet/2113302662104170922**
>
> #### Q1 @avigyabasnet (avi basnet)
>
> - ID: `2113302662104170922`
> - URL: https://x.com/avigyabasnet/status/2113302662104170922
>
> [推文 2113302662104170922 正文](../_tweets/22/2113302662104170922--3fc1f15c25ed5fbe6383e100044e133fa0ac4e6b2df8f2347be60e9ef06e51f6.md) <!-- radar-tweet lf -->
>
