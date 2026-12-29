# Summary

本文发布Qwen3.6-27B AEON DFlash v4容器，专为DGX Spark/GB10优化。支持256K长上下文与DFlash推测解码，提升交互速度与准确性；深度适配Blackwell架构，集成NVFP4与FlashInfer；提供开箱即用的OpenAI兼容服务，全面支持工具调用、推理分离与流式传输，旨在实现规模化本地智能的持续稳定运行。


---

# @SpaceTimeViking
**ÆON FORGE ✨** | Sun May 10 10:03:04 +0000 2026

🚀 Qwen3.6-27B AEON Ultimate DFlash v4 is live for DGX Spark / GB10

The new container is now published on GHCR:

http://ghcr.io/aeon-7/vllm-aeon-ultimate-dflash:qwen36-v4

This release is all about making local intelligence feel usable at scale:

✅ Sustained long-context intelligence
Built for 256K-context agent workflows with prefix caching and Qwen3.6 hybrid-state support.
✅ Faster decode where it matters
DFlash speculative decoding stays live with k=15, giving much stronger interactive performance than stock eager vLLM.

✅ Higher DFlash correctness + acceptance path
Includes the latest DFlash sliding-window attention fix for Qwen3.6, so the drafter follows the model’s real hybrid attention layout instead of treating every layer like full attention.
✅ True Blackwell GB10 optimization
Compiled for DGX Spark with CUTLASS NVFP4, FlashInfer 0.6.11, CUDA graphs, FlashInfer sampler, and tool/reasoning parsers enabled.

✅ Drop-in OpenAI-compatible serving
Tool calling, reasoning separation, vision, streaming, and long-context agent gateway workflows are all supported out of the box.
From “it runs” to it sustains intelligence.

qwen36-v4 is now the recommended DGX Spark container.