# @SpaceTimeViking
**ÆON FORGE ✨**

Source: https://x.com/spacetimeviking/status/2072723080233787437?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2072723078363181072`
- URL: https://x.com/SpaceTimeViking/status/2072723078363181072

Hot off the press 🔥 AEON vLLM Ultimate → v0.24.0. Link below ⤵️

The ultimate container for AI on NVIDIA DGX Spark — vLLM compiled from source for GB10/sm_121a.

🔓 UNLOCKED (impossible until this release):
▸ DFlash + FP8 KV cache — 2× KV capacity, draft acceptance intact, measured on-device
▸ FP8 KV on vision models — the KV-bandwidth lever is back
▸ DFlash on FlashInfer & Triton backends (was FlashAttention-only)
🛠 Carried ahead of upstream (still-open PRs, merged + validated):
▸ Triton NVFP4 KV cache → up to 3× KV capacity
▸ DFlash sliding-window drafters + prefix-cache stability for DFlash
▸ High-concurrency DFlash — clean through c=64
🧰 Fixes stock v0.24.0 doesn't have:
▸ Gemma-4 tied embeddings (ModelOpt) — stock crashes at load, ours doesn't
▸ Tool calling out of the box (stock --no-deps builds 500)
▸ Unified-memory hardened — no silent KV overcommit on the 121 GB pool
📊 One image, the whole fleet: Gemma-4-26B-A4B · Qwen3.6-27B · Qwen3.6-35B-A3B (hybrid GDN)
536 tok/s @ c16 · 472 tok/s @ c12 · 262K context · image+video · tools + reasoning parsers · full CUDA-graph capture

🐳 docker pull http://ghcr.io/aeon-7/aeon-vllm-ultimate:latest

[video](https://video.twimg.com/amplify_video/2072722981810323456/vid/avc1/1280x720/5Df7iTjBUnku2bdi.mp4?tag=28)

---

### T2 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2072723080233787437`
- URL: https://x.com/SpaceTimeViking/status/2072723080233787437

https://github.com/AEON-7/vllm-ultimate-dgx-spark/pkgs/container/aeon-vllm-ultimate
