# Summary

本文系统讲解本地大模型推理的显存估算方法。核心公式为：显存GB≈参数量B×(有效位宽÷8)。FP16约2GB/B，FP8约1GB/B，4-bit约0.5GB/B。强调权重只是显存消耗的一部分，KV缓存、激活值、批处理并发和框架开销会额外占用10%-30%显存。MoE模型需区分总参数量与激活参数量。GGUF格式仅在llama.cpp等特定运行时有效，换用其他框架可能因反量化导致显存激增。结论：不要问


---

# @TheAhmadOsman
**Ahmad**

Local AI hardware = capacity X bandwidth X software stack

- Capacity tells you what fits
- Bandwidth tells you how hard the box can breathe
- The software stack tells you how much of the spec sheet you can actually cash out.

Hardware by Memory Bandwidth
- Mac Studio M3 Ultra: up to 512GB @ 819 GB/s
- RTX PRO 6000 Blackwell: 96GB @ 1792 GB/s
- RTX 5090: 32GB @ 1792 GB/s
- RTX 4090: 24GB @ 1008 GB/s
- RX 7900 XTX: 24GB @ 960 GB/s
- Radeon PRO W7900: 48GB @ 864 GB/s
- AMD Radeon AI PRO R9700: 32GB @ 640 GB/s
- Intel Arc Pro B65: 32GB @ ~608 GB/s
- Tenstorrent Wormhole n300: 24GB @ 576 GB/s
- Tenstorrent Blackhole p150: 32GB @ 512 GB/s + 800G
- MacBook Pro M5 Max: 460-614 GB/s
- MacBook Pro M5 Pro: 307 GB/s
- DGX Spark: 128GB @ 273 GB/s (coherent + CUDA)
- Mac mini M4 Pro: 273 GB/s
- Ryzen AI Max / Strix Halo: ~256 GB/s (~96GB usable GPU)
- MacBook Air M5: 153 GB/s
- Snapdragon X2 Elite: 152-228 GB/s
- Intel Lunar Lake: 136 GB/s
- Snapdragon X Elite: 135 GB/s
- Mac mini M4: 120 GB/s
- Arc Pro B60: 24GB @ ~456 GB/s

Verdict

- GPUs are still the bandwidth kings

- Apple wins: stupid amounts of memory, don't want to shard across GPUs
- Apple loses: when raw tokens/sec & concurrency matter more

- DGX Spark: coherent memory + NVIDIA stack

- Strix Halo / Ryzen AI Max: first real x86 unified-memory contender

- Tenstorrent: fully OSS stack, excited to see this mature

Fitting != serving

Even if it fits, you still pay for
- bandwidth during decode
- KV cache growth
- dequantization
- batching + concurrency
- scheduler quality
- framework overhead

The only mental model that matters:

1. What must fit?
2. What bandwidth tier do I need?
3. What software stack can actually deliver it?

In short:
- NVIDIA -> fastest raw speed
- Apple Studio M3 Ultra -> biggest one-box memory
- Strix Halo -> first real x86 unified
- DGX Spark -> coherent NVIDIA dev appliance
- AMD / Intel Arc -> rising alternatives
- Tenstorrent -> fully opensource stack

Do ask: "which bottleneck am I buying?"

Not: "which hardware is best?"

> **Ahmad** (@TheAhmadOsman):
> ## GPU Memory Math for LLMs (2026 Edition)
>
> If you’re running models locally, thinking “model → VRAM” falls apart once you account for how the weights were trained and quantized in the first place.
>
> There’s a better way to think about it:
>
> > VRAM (in GB) ≈ Parameters (in billions) x (effective bits per weight ÷ 8)
>
> That’s it.
>
> This one formula explains everything across:
>
> - FP16 / BF16
>
> - FP8 / INT8
>
> - GPTQ / AWQ / NF4
>
> - GGUF variants
>
> - basically every format you’ll use
>
> ## The Only Conversion You Actually Need
>
> Here’s the core intuition:
>
> - FP16 / BF16 → 16 bits → ~2 GB per 1B params
>
> - FP8 / INT8 → 8 bits → ~1 GB per 1B params
>
> - 4-bit quants → ~4 bits → ~0.5 GB per 1B params
>
> GGUF formats sit in between depending on the exact scheme:
>
> - Q6_K → ~0.82 GB per 1B
>
> - Q5_K → ~0.69 GB per 1B
>
> - Q4_K → ~0.56 GB per 1B
>
> - Q3_K → ~0.43 GB per 1B
>
> - Q2_K → ~0.33 GB per 1B
>
> Ultra-aggressive quants go even lower, but at a cost.
>
> If you remember nothing else, remember this:
>
> - FP16 = 2x model size
>
> - FP8 = 1x model size
>
> - 4-bit = 0.5x model size
>
> Everything else is just variations on that theme.
>
> ## Side Note: The VRAM Tax Nobody Talks About
>
>
>
> Before you even think about weights, understand this: the model itself is only part of your VRAM bill. The real killer is everything around it. KV cache grows with context length and will quietly eat your memory alive at 32K, 128K, or higher. Activations vary by runtime and optimization level but can spike under certain execution paths. Batching and concurrency multiply memory usage fast, especially in agent-style workloads. Framework overhead adds its own tax depending on whether you’re using Transformers, vLLM, TensorRT-LLM, or llama.cpp. And then there’s CUDA Graphs, which trade extra reserved memory for much better latency and throughput stability. Bottom line: if you only budget for weights, you’re already out of memory.
>
> ## What This Looks Like in Practice
>
> Let’s translate that into real model sizes.
>
> A 7B model:
>
> - FP16 → ~14 GB
>
> - FP8 → ~7 GB
>
> - 4-bit → ~3.5–4 GB
>
> A 13B model:
>
> - FP16 → ~26 GB
>
> - FP8 → ~13 GB
>
> - 4-bit → ~6–7 GB
>
> A 70B model:
>
> - FP16 → ~140 GB
>
> - FP8 → ~70 GB
>
> - 4-bit → ~35–40 GB
>
> A 405B model:
>
> - FP16 → ~810 GB
>
> - FP8 → ~405 GB
>
> - 4-bit → ~200+ GB
>
> Now you understand why people either:
>
> - quantize aggressively
>
> - shard across GPUs (e.g. Tensor Parallelism)
>
> - or just give up and say “cloud it is”
>
> ## GPU Reality: What Actually Fits
>
> Here’s the practical translation into GPUs people actually own.
>
> 8 GB VRAM:
>
> - ~3B in FP16
>
> - ~6–7B in FP8
>
> - ~12–13B in 4-bit
>
> 12 GB VRAM:
>
> - ~5B FP16
>
> - ~10B FP8
>
> - ~18–20B 4-bit
>
> 16 GB VRAM:
>
> - ~7B FP16
>
> - ~13B FP8
>
> - ~25B 4-bit
>
> 24 GB VRAM:
>
> - ~10–12B FP16
>
> - ~20B FP8
>
> - ~35–40B 4-bit
>
> 48 GB VRAM:
>
> - ~20–24B FP16
>
> - ~40B FP8
>
> - ~70–80B 4-bit
>
> 80 GB VRAM:
>
> - ~35–40B FP16
>
> - ~70B FP8
>
> - ~140B-class 4-bit
>
> This is the “what actually fits” version for model weights.
>
> ## Why Your Model Still Crashes
>
> As we said earlier, even if the math says it fits, you can still run out of memory.
>
> Because weights are only part of the story.
>
> You also need memory for:
>
> - KV cache (this explodes with long context)
>
> - activations (depending on runtime)
>
> - batching / concurrency
>
> - framework overhead
>
> Rule of thumb:
>
> Add 10–30% extra VRAM for a safe run.
>
> If you’re doing:
>
> - long context (32K, 128K, etc)
>
> - high concurrency
>
> - agent workflows
>
> …you’ll need even more.
>
> ## The MoE Trap
>
> Mixture-of-Experts models confuse people.
>
> Example:
>
> - “8x7B” sounds like 56B
>
> - but only a subset of experts run per token
>
> So compute cost ≠ memory cost.
>
> What matters:
>
> - total parameters → affects memory footprint
>
> - active parameters → affects speed
>
> Depending on how the model is loaded:
>
> - you may still need memory for all experts
>
> - or you can shard them across GPUs
>
> If you treat MoE like dense, you’ll either overestimate or underestimate badly.
>
> ## GGUF Is Not Magic
>
> GGUF gets treated like a cheat code.
>
> It’s not.
>
> It’s a container + quantization strategy optimized for:
>
> - llama.cpp-style inference
>
> - CPU + GPU hybrid setups
>
> - ultra-efficient memory usage
>
> But:
>
> Those memory numbers only apply in that runtime.
>
> The moment you move into other frameworks:
>
> - weights may be dequantized
>
> - memory usage can jump dramatically
>
> So “it fits in 6 GB” is not universal truth. It’s runtime-specific truth.
>
> ## The Only Mental Model That Matters
>
> There isn’t a giant compatibility matrix you need to memorize.
>
> There’s just this:
>
> VRAM ≈ B x (bits ÷ 8)
>
> Then adjust for:
>
> - runtime overhead
>
> - KV cache
>
> - concurrency
>
> That’s it.
>
> Once you internalize this, you stop guessing.
>
> You start designing systems.
>
> And more importantly, you stop asking: “Can I run this?”
>
> You start asking: “How do I want to run this?”
>
> That’s when things get interesting.
>
> Until next time.
>
> Source: https://x.com/TheAhmadOsman/status/2040103488714068245

![image](https://pbs.twimg.com/media/HL3J5CPaYAAf1V2.jpg?name=orig)
