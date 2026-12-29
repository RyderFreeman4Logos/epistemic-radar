# Summary

本文评测了多款模型在DGX Spark上的运行表现，涵盖Qwen3.6、Laguna-XS、GLM-5.2及DeepSeek V4 Flash。重点展示了单卡与双卡配置下的吞吐量、上下文长度及推测解码增益，所有数据均基于真实GB10硬件实测，旨在为不同场景提供最优模型选择依据。


---

# What’s the best model to run on a Spark?

Curated picks by goal · tap through for the full recipe

[Daily driver36*peak 36*/1141 Spark256K ctx106.5 tok/svia unsloth/Qwen3.6-35B-A3B-NVFP4-Fast](/recipes/qwen3-6-35b-a3b-nvfp4-fast)

### Qwen3.6 35B-A3B NVFP4 (Unsloth Fast) — Single DGX Spark, MTP k=3

Serve the full 262,144-token context of Qwen3.6 35B-A3B on ONE DGX Spark at 106 tok/s single-stream, using the checkpoint's own MTP head for speculative decode at k=3 — a 57% gain over the same config with no draft. Nothing needs patching and nothing is tight: the whole working set is 36 of 114 usable GiB.

[Coding42*peak 42*/1141 Spark256K ctx132.18 tok/svia poolside/Laguna-XS-2.1-NVFP4](/recipes/laguna-xs-2-1-nvfp4)

### Laguna-XS 2.1 NVFP4 — Single DGX Spark (DFlash, k=6)

Serve poolside's agentic-coding Laguna-XS 2.1 (33B MoE, ~3B active) on one DGX Spark with the NVFP4 experts and the checkpoint's own DFlash speculator: 132 tok/s single-stream on code — 3.17x the no-draft baseline — with the full 262K context still fitting 1.5x over. Needs vLLM 0.25.1 (the release where the Laguna DFlash draft landed) and one non-obvious tuning call: k=6, not k=1.

[Most capable109*109*peak 109*/1142 Sparks96K ctx21.6 tok/svia Sapid-Labs/vLLM-Moet (spark/RUNBOOK.md)](/recipes/glm-5-2-dual-spark-tp2)

### GLM-5.2 — Dual DGX Spark (TP2, 2-bit experts)

Run GLM-5.2 (753B MoE) across two DGX Sparks with vLLM-Moet's 2-bit expert kernels, expert-pruned planes, and NCCL-over-RoCE — ~15 tok/s single-stream, ~22 at 96K context with the fast build and its 4-bit speculator. Every number measured on real GB10 hardware.

[Long context111*108*peak 111*/1142 Sparks1M ctx44.2 tok/s](/recipes/deepseek-v4-flash-dspark-dual-spark-1m)

### DeepSeek V4 Flash DSpark — Dual DGX Spark (TP2, 1M context)

Serve the 284B/13B DeepSeek V4 Flash DSpark checkpoint across two DGX Sparks at its full 1M-token context, with FP4 experts, an NVFP4 MLA KV cache, and DSpark speculative decoding holding decode speed flat out to 275K tokens.