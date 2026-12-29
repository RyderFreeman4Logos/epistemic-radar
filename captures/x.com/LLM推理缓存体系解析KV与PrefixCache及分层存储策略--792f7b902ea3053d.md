# Summary

文章深入解析LLM推理中的缓存体系，指出其包含“缓存什么”与“缓存位置”两个维度。KV Cache通过复用历史计算加速单次生成，Prefix Cache复用相同前缀避免重复Prefill。现代系统采用GPU、CPU、SSD及远程存储的分层架构，平衡延迟与成本。结合RAG等应用层缓存，LLM缓存本质是在计算、容量、延迟和成本间进行动态调度与交换。

Source: https://x.com/mylifcc/status/2091042087894646938?s=12


---

# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2091042087894646938?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2091042034408939550`
- URL: https://x.com/mylifcc/status/2091042034408939550

[推文 2091042034408939550 正文](../_tweets/50/2091042034408939550--363717366b5bf931f187336dc5cdb30c82cf080d898d2a46008642109ff27c44.md) <!-- radar-tweet lf -->

---

### T2 @mylifcc (lifcc)

- ID: `2091042037621526774`
- URL: https://x.com/mylifcc/status/2091042037621526774

[推文 2091042037621526774 正文](../_tweets/74/2091042037621526774--5d6a0e9ae356d6075428681cb71b0eb07c6aa75775b8243a102773f403e0cc65.md) <!-- radar-tweet lf -->

---

### T3 @mylifcc (lifcc)

- ID: `2091042040553538015`
- URL: https://x.com/mylifcc/status/2091042040553538015

[推文 2091042040553538015 正文](../_tweets/15/2091042040553538015--49c067512ecc098d845583346b42b36f578bb922b7c7d910b1c61d247f40631f.md) <!-- radar-tweet lf -->

---

### T4 @mylifcc (lifcc)

- ID: `2091042044521410686`
- URL: https://x.com/mylifcc/status/2091042044521410686

[推文 2091042044521410686 正文](../_tweets/86/2091042044521410686--eccdefd838b221fbd202d90d52e6f47ac7dc5e31b9b10a81740cf410f292bf75.md) <!-- radar-tweet lf -->

---

### T5 @mylifcc (lifcc)

- ID: `2091042047155449979`
- URL: https://x.com/mylifcc/status/2091042047155449979

[推文 2091042047155449979 正文](../_tweets/79/2091042047155449979--e3a016bd843d3d3de6ad6258246c23f6d6eddc38548211cc0c0e76ea7d6a39d6.md) <!-- radar-tweet lf -->

---

### T6 @mylifcc (lifcc)

- ID: `2091042049827197422`
- URL: https://x.com/mylifcc/status/2091042049827197422

[推文 2091042049827197422 正文](../_tweets/22/2091042049827197422--a89c4539af004459a77a3daaae71c60aa8d6a0548405799286f6a73614ea1675.md) <!-- radar-tweet lf -->

---

### T7 @mylifcc (lifcc)

- ID: `2091042052226289786`
- URL: https://x.com/mylifcc/status/2091042052226289786

[推文 2091042052226289786 正文](../_tweets/86/2091042052226289786--5d8b2a623d9f9deb61505cc9b5d5f0ac81d145d82502d166eda35e6071f4fe2f.md) <!-- radar-tweet lf -->

---

### T8 @mylifcc (lifcc)

- ID: `2091042057779605809`
- URL: https://x.com/mylifcc/status/2091042057779605809

[推文 2091042057779605809 正文](../_tweets/09/2091042057779605809--5f81de425e9614cd352198c9515bb3f9344410d60d89ae319a52fa5372492733.md) <!-- radar-tweet lf -->

---

### T9 @mylifcc (lifcc)

- ID: `2091042062560809403`
- URL: https://x.com/mylifcc/status/2091042062560809403

[推文 2091042062560809403 正文](../_tweets/03/2091042062560809403--7f8c13ac850366586ac4d0915c2f7b7f3fb262f5a8c9b0945a0e85ed55bacb60.md) <!-- radar-tweet lf -->

---

### T10 @mylifcc (lifcc)

- ID: `2091042065258074395`
- URL: https://x.com/mylifcc/status/2091042065258074395

[推文 2091042065258074395 正文](../_tweets/95/2091042065258074395--696385298f98be6717f1e4339d4b69ea94d9ec47f841a1346cfc4ea7c5b49daa.md) <!-- radar-tweet lf -->

---

### T11 @mylifcc (lifcc)

- ID: `2091042067518800109`
- URL: https://x.com/mylifcc/status/2091042067518800109

[推文 2091042067518800109 正文](../_tweets/09/2091042067518800109--8eb1c553ffa19068568791e2fc086bbd7d655f7440c514657fd0c20e5e7710a1.md) <!-- radar-tweet lf -->

---

### T12 @mylifcc (lifcc)

- ID: `2091042071318872425`
- URL: https://x.com/mylifcc/status/2091042071318872425

[推文 2091042071318872425 正文](../_tweets/25/2091042071318872425--e625819d887dc9f9d28e7dc201f516f0be5a083d5477ee1251a02c0bfdca86fb.md) <!-- radar-tweet lf -->

---

### T13 @mylifcc (lifcc)

- ID: `2091042074552619184`
- URL: https://x.com/mylifcc/status/2091042074552619184

[推文 2091042074552619184 正文](../_tweets/84/2091042074552619184--b271b0499be4320a3f80bb7fc28eb8ebe0732689963e17b5bf87824a5a1c1345.md) <!-- radar-tweet lf -->

---

### T14 @mylifcc (lifcc)

- ID: `2091042080579784945`
- URL: https://x.com/mylifcc/status/2091042080579784945

[推文 2091042080579784945 正文](../_tweets/45/2091042080579784945--34beaa0ba6565e71d3c0a43d80dc16bce3b158436f2d9dfbe8488b99bd4dda59.md) <!-- radar-tweet lf -->

---

### T15 @mylifcc (lifcc)

- ID: `2091042083083821473`
- URL: https://x.com/mylifcc/status/2091042083083821473

[推文 2091042083083821473 正文](../_tweets/73/2091042083083821473--6a8fcfbf5cb3bb786691947a044dd4655f07aac4e6382650d408d5ee21ab7538.md) <!-- radar-tweet lf -->

---

### T16 @mylifcc (lifcc)

- ID: `2091042085352902675`
- URL: https://x.com/mylifcc/status/2091042085352902675

[推文 2091042085352902675 正文](../_tweets/75/2091042085352902675--624853ae8888688e676ab9ca55cfdcbd9b4a413705335c649889af1c9ecd86b2.md) <!-- radar-tweet lf -->

---

### T17 @mylifcc (lifcc)

- ID: `2091042087894646938`
- URL: https://x.com/mylifcc/status/2091042087894646938

[推文 2091042087894646938 正文](../_tweets/38/2091042087894646938--b844807b99278e3ca1551e353a1b1d018a8eb041f0bc5982a405cbf9baeef82d.md) <!-- radar-tweet lf -->
