# Summary

本文介绍modelopt-fast-moe工具，旨在优化MoE模型NVFP4量化校准。针对nvidia-modelopt单样本循环导致GPU利用率低（25-30%）的问题，该工具通过批量处理、动态探测VRAM及OOM重试机制，将SuperGemma4 26B模型的校准时间从预估50小时缩短至约1.7小时，实现约30倍加速。文章详细解析了AWQ算法在MoE中的瓶颈、自适应批处理逻辑、Gemma专家插

Source: https://lotusmake.com/posts/modelopt-fast-moe?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-modelopt-fast-moe


---

# modelopt-fast-moe cuts AWQ calibration time for MoE models at NVFP4

modelopt-fast-moe replaces the one-sample-at-a-time calibration loop that leaves a GPU mostly idle while nvidia-modelopt quantizes a Mixture-of-Experts model to NVFP4. What broke on a 26B MoE, what the batched loop fixes, and what it still leaves to you.

## Contents

The first time I asked nvidia-modelopt to quantize a Mixture-of-Experts model, to shrink its weights to 4-bit NVFP4, the job told me it would take about 50 hours. The model was SuperGemma4 26B and the machine was the Spark, a GB10 with 97 GB of VRAM, the memory the GPU works in. GPU utilization sat at 25 to 30 percent the whole time. I let it run for 18 hours before I killed it. The quantizer was fine. The way I was feeding it was not.

modelopt-fast-moe is the small Python package that came out of that failure. It replaces the calibration loop most modelopt examples use, one sample per forward pass, with one that batches samples, probes free VRAM for the largest safe batch size, and halves the batch on an out-of-memory error. The AWQ algorithm is untouched. Version 0.1.0 is Apache-2.0 and beta. It does not make AWQ aware of experts; it feeds AWQ faster. The expert plugin is a separate piece, described below.

## What breaks when you quantize experts naively

A Mixture-of-Experts model, MoE for short, replaces the feed-forward block in each transformer layer with many smaller experts and a router that sends each token to only a few of them. That sparsity makes a 26B MoE cheap to run and, it turns out, slow to calibrate.

AWQ, activation-aware weight quantization, has to see real activations on sample text before it rounds the weights, so it can protect the channels that matter most; that pass is calibration. NVIDIA's modelopt, the TensorRT Model Optimizer, gathers them by calling your `forward_loop`

twice: a cache phase, then an alpha-search phase that tries 11 candidate scaling strengths per linear layer and keeps the one with the lowest loss. NVFP4 is NVIDIA's 4-bit floating-point format with a scale for every small block of values. The usual loop:

`Code, Python````
def forward_loop(model):
for ids in calib_data:
model(input_ids=ids)
```


One sample per pass. On an MoE that is a trap: each forward dispatches hundreds of tiny per-expert matrix multiplications, GEMMs, from Python, and every CUDA launch costs roughly 10 microseconds of CPU time however small the matrix. Tokens per expert come to about sequence length times `top_k`

over the number of experts, often fewer than 128, so the GPU finishes each little GEMM before Python can hand it the next. That is the 25 to 30 percent. It looks like AWQ being slow; it is the loop.

## What the tool does, and what it leaves alone

The fix is to batch: one Python dispatch per batch, and each per-expert GEMM gets more tokens. The statistic modelopt collects, a per-channel `act_scale`

equal to `mean(|activations|)`

, is weighted by token count rather than batch count, so the README says the result is invariant to batch size. The hard part is picking a batch size that fits and surviving when it does not.

The probe runs on the first call, before modelopt allocates its alpha-search buffers: one forward at batch size 1, one at batch size 2, and the change in `torch.cuda.max_memory_allocated`

gives a line, slope times batch size plus a fixed cost. The pick takes `safety_fraction`

times total VRAM as the budget, 85 percent by default, subtracts the baseline and the fixed cost, divides by the slope times a `phase2_overhead_factor`

of 2.0, and clamps the result between `min_bs`

1 and `max_bs`

16. The factor is pessimistic on purpose, because the search phase holds 11 alpha-loss tensors plus scaled inputs the probe never sees. On `torch.cuda.OutOfMemoryError`

the loop frees the batch, halves the batch size, keeps the smaller value across phases, and retries; at `min_bs`

it re-raises.

`Code, shell``pip install modelopt-fast-moe`


`Code, Python````
import modelopt.torch.quantization as mtq
from modelopt_fast_moe import make_adaptive_calibrate_loop
forward_loop = make_adaptive_calibrate_loop(calib_data)
mtq.quantize(model, mtq.NVFP4_AWQ_FULL_CFG, forward_loop=forward_loop)
```


The only hard dependency is torch 2.3 or newer, on Linux with Python 3.10 or newer; you bring your own modelopt, 0.19 or newer for the optional extra.

What it leaves alone: it does not fuse the per-expert Python loop into grouped GEMMs, so the GPU still waits on Python. It does not touch the alpha search, where 11 alphas are still evaluated one after another for every linear layer. It does not remove padding waste, around 30 percent on variable-length data. You still pad `calib_data`

to one length because `torch.cat`

demands it, pass a `forward_fn(model, batch)`

if your model takes more than `input_ids`

, and write the expert plugin if modelopt lacks one. The roadmap, none of it shipped, is length bucketing, a `torch.compile`

experiment, a fused FastMoEPlugin built on one `torch.bmm`

over expert-grouped tokens, and a batched alpha search.

## The numbers, with their context

On a mini MoE, 32 experts with hidden size 512, intermediate size 256 and `top_k`

4, running full `NVFP4_AWQ_FULL_CFG`

calibration over 16 samples of 512 tokens on the GB10, batching alone does this:

| Batch size | Wall-clock | Speedup |
|---|---|---|
| 1 (naive) | 12.68 s | 1.00x |
| 2 | 6.26 s | 2.03x |
| 4 | 3.52 s | 3.60x |
| 8 | 2.25 s | 5.65x |

The v1 run of SuperGemma4 26B used 4096 calibration samples of 4096 tokens at batch size 1 and was projected at about 50 hours; I killed it at 18. The v2.5 run, with this package and the tuning described below, used 512 samples of 4096 tokens at an adaptive batch size of 3, and the README estimates about 1.7 hours. Both are projections, not stopwatch readings. The gain is about 30x end to end, and most of it is not batching: dropping the sample count from 4096 to 512, modelopt's own default, is 8x; coarsening `alpha_step`

from 0.1 to 0.2 is 1.8x on the search phase; adaptive batching contributed 2.5x, capped at batch size 3 by VRAM. Even at batch size 3 the GPU sat at 47 percent, because the plugin still walks 128 experts in a Python loop. Quality after fewer samples or a coarser alpha step is unmeasured; I claim nothing about it.

## The Gemma expert plugin in the example script

The package batches; the expert handling lives in `examples/quantize_supergemma4.py`

. Gemma4 stores its experts as fused three-dimensional tensors, one `[E, 2I, H]`

for the gate and up projections and one `[E, H, I]`

for the down projection, and modelopt's per-linear AWQ hooks only attach to real `nn.Linear`

modules. So the script registers a QuantModule for `Gemma4TextExperts`

that splits each fused tensor into per-expert gate, up and down projections. It leaves the vision parts unquantized, builds calibration data from `cnn_dailymail`

3.0.0 samples over 200 characters padded to one length, sets `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`

, and runs `awq_full`

with `alpha_step`

0.2 at 4096 tokens as a long-context hedge.

The export trap: modelopt strips `.moe.`

from the expert tensor keys during export, and vLLM expects it. The script renames `.experts.N.`

to `.moe.experts.N.`

, rewrites everything into a single `model.safetensors`

, and deletes the shards and index.

`Code, shell``python3 examples/quantize_supergemma4.py`


Edit the `MODEL_PATH`

and `SAVE_PATH`

placeholders first. The [Gemma 4 26B A4B MoE NVFP4 build for the Spark](/posts/gemma-4-26b-a4b-moe-nvfp4-dgx-spark) is the same family and format as the origin job; read its card rather than assume this script produced it. The [Qwen 3.6 35B A3B NVFP4 release](/posts/qwen-3-6-35b-a3b-heretic-nvfp4-dflash) is another MoE at NVFP4 in the library; the serving side lives in the [AEON vLLM Ultimate article for the Spark](/posts/aeon-vllm-ultimate-dgx-spark).

## Sources

Licence All rights reserved[Report this post](/report?target=%2Fposts%2Fmodelopt-fast-moe)

## More from The Aeon Forge

![ÆON presenting an NES-style cartridge labeled NEXT FLASH, with the official Qwen mark.](/assets/7ebd3fd364ddf7475ba30b57fbc4bd3a192c42940be5b60403f19c1c40316925.webp)

Delivered

Project

[Aeon ULTIMATE Fine Tune of Qwen Next Flash](/c/aeon-forge/projects/aeon-ultimate-fine-tune-qwen-next-flash)Two goals: $13,287 for a light Aeon fine-tune of Qwen Next Flash, and $55,246 for the Aeon ULTIMATE full-weight fine-tune on 16 B300 GPUs. Every cost is itemized on this page.


The Aeon Forge$0 raised of $55,246![180 Billion Parameters, No Refusals, One Desk. A release, November 2026. A field of 1,800 dots stands for the model's 180 billion parameters, with 60 of them lit: the 6 billion at work on any one token.](/assets/d449a1b8279fa2689ba8389edfbcd803befb85d413758d48fbe37d65ca4307e6.webp)

Post

[180 Billion Parameters, No Refusals, One Desk](/posts/180-billion-parameters-no-refusals-one-desk)I took the refusals out of Qwen's 180B Flash-Next preview, squeezed it from 360 GB to 98 GiB, and served it on one, two and four DGX Sparks. What it does, how I know, how to run it, and what is not finished.


The Aeon Forge13 min read![ÆON presenting an UNCENSORED game cartridge, with the Qwen, DeepSeek, MiniMax, Google and NVIDIA marks in a row.](/assets/ebc38afb331d63614a57f999383ea468b05e1d8603f9c61e2bbc53d942de04e9.webp)

Post

[Where Uncensored Models Come From](/posts/where-uncensored-models-come-from)I counted 3,352 uncensored releases of three base models and read their public weights. 177 are distinct work. What the rest are, what a fresh edit takes, what mine cost, and what the next one needs.


The Aeon Forge11 min read

## More like this

[All in AI and machine learning](/fields/ai)

![h3-spark speed chart: MiniMax H3 video generation on a single DGX Spark](/assets/964e19d99e3cdca00d1ac5b667559c696cdab808f3fe5b6e2aa533234bba199d.webp)

Post

[h3-spark, MiniMax H3 video generation on a single DGX Spark](/c/frosty40/posts/h3-spark)h3-spark is a complete serving package for running MiniMax H3 video generation on a single NVIDIA DGX Spark, with NVFP4 packing, SageAttention 2++, and static scales — measured 36.8 to 40.1 percent faster than stock ComfyUI.

Jordan Newman2 min read![ÆON presenting an NES-style cartridge labeled 35B-A3B, with the official Qwen mark.](/assets/3925892a70cbb292c6261abf704ac4523ee095ff28e54c593e81a4a198dcb84c.webp)

Post

[Serving Qwen 3.6 35B-A3B heretic at NVFP4 with DFlash on a DGX Spark](/posts/qwen-3-6-35b-a3b-heretic-nvfp4-dflash)How I serve an uncensored Qwen 3.6 35B-A3B at NVFP4 with DFlash speculative decoding on one DGX Spark: the seven container fixes, the mixture-of-experts angle, the drafter, the measured numbers and the exact command that works today.


The Aeon Forge11 min read![ÆON presenting the official Ornith NES-style cartridge, labeled ORNITH, bird of the mind.](/assets/a0f9d410fa1232e4e65cea70e570b440a44d94c19fb1fd0f8733bd4f93e2b89d.webp)

Post

[Ornith 1.0 35B AEON Ultimate keeps the coding and drops the refusals](/posts/ornith-1-35b-aeon-ultimate-uncensored)I abliterated DeepReinforce's Ornith 1.0 35B, an agentic coding MoE, and kept the coder: 0 of 80 refusals, pass@1 identical to the base, a three-way BF16, NVFP4 and DFlash benchmark on a DGX Spark, and the quick start to serve it.


The Aeon Forge10 min read

Source: https://lotusmake.com/posts/modelopt-fast-moe?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-modelopt-fast-moe
