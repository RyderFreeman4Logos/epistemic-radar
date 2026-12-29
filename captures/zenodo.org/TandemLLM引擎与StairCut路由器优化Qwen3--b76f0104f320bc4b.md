# Summary

本文提出TandemLLM推理引擎与StairCut路由器，优化Qwen3.8-27B混合模型在统一内存GPU上的解码。通过块起草器和查找器生成令牌树，结合闭式状态提交机制，利用实测验证成本阶梯表动态裁剪树大小以最大化每秒提交令牌数。4位量化后，单请求解码达49.89令牌/秒，优于固定块长及纯贪心解码；缓存递归状态锚点将128k提示首字时间从208.3秒降至1.1秒，显著提升推理效率。

Source: https://zenodo.org/records/23045275


---

[Preprint](/search?q=&f=resource_type%3Apublication%2Binner%3Apublication-preprint)Open

# StairCut: sizing speculative draft trees on a measured verification-cost staircase

## Description

Decoding a dense 27-billion-parameter model on a unified-memory GPU is limited by the bytes each step reads, and speculative decoding is harder for hybrid models, because a recurrent state cannot be rolled back. This paper presents TandemLLM, an inference engine for Qwen3.8-27B (48 Gated DeltaNet layers, 16 attention layers) on one NVIDIA DGX Spark. It drafts a token tree from a block drafter and a lookup drafter, verifies it in one pass, and commits the accepted path's state in closed form. StairCut, a router, cuts the tree each round to the size with the highest expected committed tokens per millisecond on a measured, stepwise table of the verify cost. The model is quantised to 4-bit NVFP4 weights and published. On single-request decoding (256 prompt tokens, 256 new tokens, 50 requests, greedy), StairCut reaches 49.89 tokens per second against 47.13 and 44.80 for the same drafter family at fixed blocks of 8 and 16, and 13.69 for plain greedy decoding; on a teacher-forced bench of 25 workloads with identical committed text it is above the fixed block 16 on 23 and above block 8 on 22. Agreement with plain greedy decoding is reported as measured: of 30 outputs, 17 are identical up to the end of the answer and 13 diverge at a near-tie of the two best tokens (at most one unit in the last place), where the batched verify rounds differently. Cached recurrent-state anchors cut the time to first token of a repeated 128k-token prompt from 208.3 s to 1.1 s.

## Files

###
main_rev03.pdf

###
Files
(753.8 kB)

| Name | Size |
|
|---|

[Preview](/records/23045275/preview/main_rev03.pdf?include_deleted=0)[Download](/records/23045275/files/main_rev03.pdf?download=1)## Additional details

### Related works

- Is supplemented by
-
Software:
[https://github.com/0xBakeer/TandemLLM/tree/v0.2.0-staircut](https://github.com/0xBakeer/TandemLLM/tree/v0.2.0-staircut)(URL) -
Model:
[https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4](https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4)(URL) -
Model:
[https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b16](https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b16)(URL) -
Model:
[https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b8](https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-DFlash2-b8)(URL)