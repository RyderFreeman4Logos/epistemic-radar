# Summary

本文详解FlashAttention如何通过IO感知优化突破注意力内存墙。标准Attention因物化巨大中间矩阵导致O(N²)显存爆炸，长序列易OOM。FlashAttention利用分块、在线Softmax及重计算技术，将计算移至片上SRAM，减少HBM访问，使内存复杂度降至近线性。通过保存LSE值实现反向传播重算，在保持数学精确性的同时，显著提升长上下文训练效率。

Source: https://x.com/mylifcc/status/2074884850151301543?s=12


---

# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2074884850151301543?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2074884833210462503`
- URL: https://x.com/mylifcc/status/2074884833210462503

[推文 2074884833210462503 正文](../_tweets/03/2074884833210462503--519226d9c9bab15841aff5c6f353c744243fa202dc70ed2158d4a483feb0e92f.md) <!-- radar-tweet lf -->

---

### T2 @mylifcc (lifcc)

- ID: `2074884836117144022`
- URL: https://x.com/mylifcc/status/2074884836117144022

[推文 2074884836117144022 正文](../_tweets/22/2074884836117144022--a3334e99df72b41d813eebcbb5de353a058fa6e398b95f1c7466a4cd58938df0.md) <!-- radar-tweet lf -->

---

### T3 @mylifcc (lifcc)

- ID: `2074884838755307781`
- URL: https://x.com/mylifcc/status/2074884838755307781

[推文 2074884838755307781 正文](../_tweets/81/2074884838755307781--21a14781f1ff349fc64dcbdc85efd3896dacb4d56e6dbc9e6cd9fe48d30fb73d.md) <!-- radar-tweet lf -->

---

### T4 @mylifcc (lifcc)

- ID: `2074884841146122287`
- URL: https://x.com/mylifcc/status/2074884841146122287

[推文 2074884841146122287 正文](../_tweets/87/2074884841146122287--bb726e099c797516b0c6e42dec9e11fd6a77710eed683db7fa140964915d6fcb.md) <!-- radar-tweet lf -->

---

### T5 @mylifcc (lifcc)

- ID: `2074884843440386491`
- URL: https://x.com/mylifcc/status/2074884843440386491

[推文 2074884843440386491 正文](../_tweets/91/2074884843440386491--dc5206dc1132ab2d32ecb4f96f62ccc4ce9cf7b3aa7db1c79d7f776cc178d173.md) <!-- radar-tweet lf -->

---

### T6 @mylifcc (lifcc)

- ID: `2074884845776613706`
- URL: https://x.com/mylifcc/status/2074884845776613706

[推文 2074884845776613706 正文](../_tweets/06/2074884845776613706--40dbb59dcb1941306ca40cf52b287ae06b08b956756155131a256856dede8330.md) <!-- radar-tweet lf -->

---

### T7 @mylifcc (lifcc)

- ID: `2074884847949275469`
- URL: https://x.com/mylifcc/status/2074884847949275469

[推文 2074884847949275469 正文](../_tweets/69/2074884847949275469--151d8a7608977e22b69f89cda2f40b21e3305967cc6b4b6363ad895503b3318e.md) <!-- radar-tweet lf -->

---

### T8 @mylifcc (lifcc)

- ID: `2074884850151301543`
- URL: https://x.com/mylifcc/status/2074884850151301543

[推文 2074884850151301543 正文](../_tweets/43/2074884850151301543--15fefbbe5c3a0765fff1c47045eeebf17c004c91b23675d809f4cfc3258e1ddd.md) <!-- radar-tweet lf -->
