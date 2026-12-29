# Summary

针对NVIDIA DGX Spark，执行nvidia-smi -i 0 -lgc 0,2200将GPU频率上限设为2200MHz，可显著降低功耗与温度。实测显示，相比默认频率，GPU功耗下降约36%，峰温降低8-12°C。由于LLM解码主要受内存带宽限制，该操作对解码速度影响极小（噪声范围内），但冷启动预填充速度约慢3.9%。2200MHz是性能与能效的平衡拐点，再低则性能损失扩大，再高则发热增

Source: https://x.com/LotusDecoder/status/2091662020315922531


---

# @LotusDecoder
**LotusDecoder**

Source: https://x.com/LotusDecoder/status/2091662020315922531

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @LotusDecoder (LotusDecoder)

- ID: `2091661907023520238`
- URL: https://x.com/LotusDecoder/status/2091661907023520238

[推文 2091661907023520238 正文](../_tweets/38/2091661907023520238--02974ec618bf38445dc40918326911ef55ad0f672c99533db98a08c794a7afbb.md) <!-- radar-tweet lf -->

---

### T2 @LotusDecoder (LotusDecoder)

- ID: `2091661964703596549`
- URL: https://x.com/LotusDecoder/status/2091661964703596549

[推文 2091661964703596549 正文](../_tweets/49/2091661964703596549--779a13389b4a2da0c62c8404e3f6878bc99159b0fc16013f95f0d46d38d37461.md) <!-- radar-tweet lf -->

---

### T3 @LotusDecoder (LotusDecoder)

- ID: `2091662020315922531`
- URL: https://x.com/LotusDecoder/status/2091662020315922531

[推文 2091662020315922531 正文](../_tweets/31/2091662020315922531--1bec7b99c298c5c515f21f95a8305fea989ce1f87bf4b0ce6380af8bb24e3fcb.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @ivanfioravanti/2088730630875930639**
>
> #### Q1 @ivanfioravanti (Ivan Fioravanti ᯅ)
>
> - ID: `2088730630875930639`
> - URL: https://x.com/ivanfioravanti/status/2088730630875930639
>
> [推文 2088730630875930639 正文](../_tweets/39/2088730630875930639--be04473c65a904071057399943a59e62651b6858fcffc9641026eb445b56a8d0.md) <!-- radar-tweet lf -->
>
