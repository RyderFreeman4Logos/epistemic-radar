# Summary

本文从第一性原理讲解LLM中的KV缓存机制。作者指出，自回归生成时，历史token的K和V向量不变，重复计算造成O(n²)冗余。KV缓存将已计算的K和V存入内存，新token仅需计算自身QKV并追加缓存，使推理速度提升约5倍。代价是显存占用激增，长上下文和并发场景下成为瓶颈，由此引出GQA/MQA等优化方案。

Source: https://x.com/akshay_pachaar/status/2020840784782913605?s=12


---

# @akshay_pachaar
**Akshay 🚀**

Source: https://x.com/akshay_pachaar/status/2020840784782913605?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @akshay_pachaar (Akshay 🚀)

- ID: `2020840784782913605`
- URL: https://x.com/akshay_pachaar/status/2020840784782913605

[推文 2020840784782913605 正文](../_tweets/05/2020840784782913605--5a73cdbd6c642127041a884ea88830a99f3d154bad7ce9405e0ccf5a226eda00.md) <!-- radar-tweet lf -->
