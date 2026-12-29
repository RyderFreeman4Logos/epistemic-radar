# Summary

Light Foundry在8x GB10集群上成功运行NVFP4 KV缓存，实现1M上下文、44 tok/s吞吐量。分析发现DGX Spark禁用FP4因稳定性问题，而CUDA 13.x的架构列表缺失导致SM121内核未被正确编译。测试验证了KV池大小与性能，并排查了因推测解码配置不当导致的节点停滞问题。

Source: https://x.com/light_foundry/status/2082434460616929460?s=12


---

# @light_foundry
**Light Foundry Notes**

Source: https://x.com/light_foundry/status/2082434460616929460?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @light_foundry (Light Foundry Notes)

- ID: `2082302264480579891`
- URL: https://x.com/light_foundry/status/2082302264480579891

TL;DR

• Final result: GLM 5.2-Vision at 1M context, 1.26M-token KV pool, ~44 tok/s.
• NVFP4 KV cache is working on my 8× GB10 cluster.
• The stability concern behind disabling it was real (vLLM #43562).
• Under my workload it held up—with one unexplained stall I couldn't reproduce.
• The remaining CUDA 13.x gap appears to be a build configuration issue rather than the SM121 kernel guards themselves.

Everything below is the evidence.

---

Got NVFP4 KV cache running on an 8× GB10 cluster.

Final result:

• 1M context
• 1.26M-token KV pool
• ~44 tok/s single stream
• 118 tok/s aggregate @ 8 concurrent

GLM-5.2-Vision · 8× GB10 · TP=8

Int4-Int8Mix weights, NVFP4 KV cache.

The interesting part wasn't making it work.

It was figuring out why several DGX Spark builds had it disabled.

The answer wasn't "everyone missed an optimization."

There was a legitimate stability concern.

So before benchmarking anything, I spent a day trying to make it fail.

Here's what I found.

---

## Why FP4 was disabled

Several DGX Spark forks intentionally disable the SM12x FP4 path.

nologik's DGX Spark patch removes SM12.0/12.1 from the FP4 and scaled_mm kernel guards ("restricts problematic FP4 kernels").

The fork I build on also hardcodes:

FP4_SM120_ARCHS = "99.0f"

...an architecture that doesn't exist, so the entire block is skipped.

There wasn't any comment explaining why, and my image ships without git history, so I don't know the original reasoning.

That caution turns out to have a real basis.

vLLM issue #43562 reports SM120 crashing on the first request with:

--kv-cache-dtype nvfp4

The report specifically says the weights are fine—the failure is in the NVFP4 KV-cache attention path.

That's exactly the layer I'm exercising.

---

## What actually blocks native SM121

This wasn't what I originally expected.

Upstream doesn't use "99.0f".

It uses "12.0f", which already family-matches SM121.

From cmake/utils.cmake:

> For 'f' (family) suffix: if no exact/cross match, fall back to major-version match. SRC='12.0f' matches TGT='12.1a' since SM121 belongs to the SM12x family.

johnnynunez fixed the silently-skipped SM121 kernel guards in PR #38126.

As far as I can tell, the remaining gap is here:

# CUDA >= 13.0

CUDA_SUPPORTED_ARCHS

"7.5;8.0;8.6;8.7;8.9;9.0;10.0;11.0;12.0"
                                     ↑ no 12.1

The CUDA 12.8/12.9 branch already includes 12.1.

PR #38126 fixed the kernel guards and the architecture intersection logic, but not this list.

So on CUDA 13.x, 12.1a gets clamped to 12.0 before the family match even has a chance to happen.

Before

-- CUDA target architectures: 12.1a
-- CUDA supported: 12.0

After

-- Building SM12x NVFP4 for archs: 12.1a

The same list still exists on main today.

I'd therefore expect similar behavior on any CUDA 13.x build, although I've only validated my own environment.

If you're on upstream + CUDA 13,

cuobjdump --list-elf _C.abi3.so

answers it immediately.

Two caveats.

I reverted my fork's "99.0f" change at the same time, so I didn't isolate whether adding ";12.1" alone is sufficient.

Also, before patching my cubin contained sm_120 but no sm_121, yet the engine had already been running successfully for weeks.

Whether that was native sm_120 SASS execution or PTX JIT fallback, I didn't investigate.

---

## What it buys

kv_gmem_stride

FP8      656
NVFP4    432

That's about 1.52× higher KV density—or roughly 1.52× more tokens per GiB of KV memory—not 2×.

The 128-byte BF16 RoPE block remains uncompressed, so assuming FP4 halves KV memory overestimates the achievable pool.

Resulting pool:

GPU KV cache size:
1,264,256 tokens

Maximum concurrency for a 1,000,000-token request:
1.26×

That figure is simply

KV pool ÷ maximum sequence length

—not a throughput metric.

---

## Verification

Compiling proves almost nothing.

The write kernel only proves the packing instruction exists.

The read path is what matters.

A broken quantized KV cache can silently produce incorrect output instead of crashing.

Everything below used the same image and the same NVFP4 path, varying only GMU and KV pool size.

The final 1.26M pool was validated with the 50K cold run and the concurrency sweep.

Validation:

• deterministic text: 4/4
• needle-in-a-haystack at 50K / 200K / 500K (front / middle / end): 3/3 every run
• 60-minute mixed load with six injected deep-context requests
• prompt_tokens verified for every injected request
• cold prefill unchanged after increasing the KV pool by 8.6% (52s → 51s @ 50K)
• concurrency c1 → c8 with no failures or cache-dropper events
• vision output verified using pixel coordinates rather than visual inspection

One caveat I don't want to leave out.

On an earlier configuration I hit one permanent stall around 50K context.

One node dropped to 0% GPU while every other node sat in NCCL waiting indefinitely.

I never reproduced it across four cold runs and never captured a useful stack trace.

The signature doesn't match #43562.

That issue crashes on the first request.

Mine completed warmup, deterministic validation and benchmark runs before hanging.

The stalled node also wasn't executing kernels at all, which argues against the KV kernel itself.

I'm mentioning it only for completeness.

---

## About the benchmark

Three clean runs:

43.75
44.35
44.67 tok/s

That's only a 2.1% spread.

Acceptance rate fluctuates much more.

I've observed accepted tokens ranging from 3.71 to 4.53 with nothing else changed.

So I think single-run throughput comparisons within roughly 10% are mostly noise.

I've definitely overinterpreted my own numbers before.

For reference, this lands in essentially the same throughput band as my previous 500K FP8 KV setup (44–48 tok/s), but with twice the context and the vision tower loaded.

---

## Two things that cost me a day

My production image had accidentally been built with:

TORCH_CUDA_ARCH_LIST=12.0

No native GB10 kernels were being generated.

Worth checking yours.

GLM-5.2 Vision also requires the model path inside:

--speculative-config

The text checkpoint exposes num_nextn_predict_layers at the top level.

The vision checkpoint nests it under text_config.

Speculative decoding therefore fails with a very misleading error.

---

Built on ciprianveg's v18 image

vLLM 264bce1d
CUDA 13.2.1
Driver 580.159.03

No CUDA or NVIDIA libraries were modified.

Everything above came from build configuration, testing and validation.

If you're investigating #43562—or seeing similar behavior on SM120/SM121—I’d be happy to compare configs.

![image](https://pbs.twimg.com/media/HOXPKx6awAAnNMR.jpg?name=orig)
![image](https://pbs.twimg.com/media/HOXPMssb0AEbXFo.png?name=orig)
![image](https://pbs.twimg.com/media/HOXPO8CaAAEk5dU.png?name=orig)

> **Quoted reply chain (quote depth 1/20): @light_foundry/2079158726658060652**
>
> #### Q1 @light_foundry (Light Foundry Notes)
>
> - ID: `2079158726658060652`
> - URL: https://x.com/light_foundry/status/2079158726658060652
>
> [推文 2079158726658060652 正文](../_tweets/52/2079158726658060652--1ed85f12bdd0f63c0af4b4aee59742908c0ab38f1cda950760bdb7b99a9cbab7.md) <!-- radar-tweet lf -->
>
>> **Quoted reply chain (quote depth 2/20): @ciprianveg/2077123292352204943**
>>
>> #### Q1 @ciprianveg (llmwish.open)
>>
>> - ID: `2077123292352204943`
>> - URL: https://x.com/ciprianveg/status/2077123292352204943
>>
>> [推文 2077123292352204943 正文](../_tweets/43/2077123292352204943--d71763bfb448a85cf628be42eeddc7df5ea5b7a366fc9465f105bcecfffb15d2.md) <!-- radar-tweet lf -->
>>
---

### T2 @HundtRichard (Richard Hundt)

- ID: `2082353912858694125`
- URL: https://x.com/HundtRichard/status/2082353912858694125

[推文 2082353912858694125 正文](../_tweets/25/2082353912858694125--a39cfb3e751f6523d5b49f9f9cb22d66539ac192fceb743eca0e7a175fbc20c7.md) <!-- radar-tweet lf -->

---

### T3 @light_foundry (Light Foundry Notes)

- ID: `2082412274367738273`
- URL: https://x.com/light_foundry/status/2082412274367738273

[推文 2082412274367738273 正文](../_tweets/73/2082412274367738273--e1125a65c26300eed7236b315510c824856652ee510231ce690006baa370e2a5.md) <!-- radar-tweet lf -->

---

### T4 @HundtRichard (Richard Hundt)

- ID: `2082414445389586560`
- URL: https://x.com/HundtRichard/status/2082414445389586560

[推文 2082414445389586560 正文](../_tweets/60/2082414445389586560--64c40d32bc5a679b82ea578a30a023056e1d3966bf5bd2beb79f4d7a184e5d14.md) <!-- radar-tweet lf -->

---

### T5 @HundtRichard (Richard Hundt)

- ID: `2082415024253841734`
- URL: https://x.com/HundtRichard/status/2082415024253841734

[推文 2082415024253841734 正文](../_tweets/34/2082415024253841734--a86ab01fa1f4f00f47b942073753df80d4b4db3a4c0f677af4942ee1bc5420c9.md) <!-- radar-tweet lf -->

---

### T6 @light_foundry (Light Foundry Notes)

- ID: `2082434460616929460`
- URL: https://x.com/light_foundry/status/2082434460616929460

[推文 2082434460616929460 正文](../_tweets/60/2082434460616929460--9ca32911c5ef74251931b5bc820f37b7f20266f297ff292c3c43ec027681153b.md) <!-- radar-tweet lf -->
