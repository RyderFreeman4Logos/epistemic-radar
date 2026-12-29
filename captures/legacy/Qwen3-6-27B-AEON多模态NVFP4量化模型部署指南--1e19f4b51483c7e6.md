# Summary

本文介绍AEON-7基于Qwen3.6-27B的无损多模态模型。XS变体采用NVFP4量化，保留核心卷积层BF16精度，显存降至约21GB。支持MTP与DFlash推测解码，适配RTX 5090及DGX Spark。提供vLLM与Docker部署指南，兼顾长上下文稳定性与推理吞吐量。


---

Collection Lossless abliteration of Qwen3.6-27B with full multimodal preservation. NVFP4 + MTP/MTP-XS variants. DGX Spark production-validated. • 7 items • Updated • 4

[ Text Generation ](/models?pipeline_tag=text-generation)

[ Transformers ](/models?library=transformers)

[ Safetensors ](/models?library=safetensors)

[ English ](/models?language=en)

[ Chinese ](/models?language=zh)

[ multilingual ](/models?language=multilingual)

[ qwen3_5 ](/models?other=qwen3_5)

[ image-text-to-text ](/models?other=image-text-to-text)

[ abliterated ](/models?other=abliterated)

[ uncensored ](/models?other=uncensored)

[ qwen3 ](/models?other=qwen3)

[ qwen3.6 ](/models?other=qwen3.6)

[ nvfp4 ](/models?other=nvfp4)

[ modelopt ](/models?other=modelopt)

[ mtp ](/models?other=mtp)

[ multi-token-prediction ](/models?other=multi-token-prediction)

[ speculative-decoding ](/models?other=speculative-decoding)

[ hybrid-attention ](/models?other=hybrid-attention)

[ mamba ](/models?other=mamba)

[ gated-deltanet ](/models?other=gated-deltanet)

[ multimodal ](/models?other=multimodal)

[ aeon ](/models?other=aeon)

[ rtx-5090 ](/models?other=rtx-5090)

[ rtx-pro-6000 ](/models?other=rtx-pro-6000)

[ b100 ](/models?other=b100)

[ b200 ](/models?other=b200)

[ dedicated-vram-blackwell ](/models?other=dedicated-vram-blackwell)

[ sm_120 ](/models?other=sm_120)

[ sm_100 ](/models?other=sm_100)

[ 32gb ](/models?other=32gb)

[ conv1d-preserved ](/models?other=conv1d-preserved)

[ conversational ](/models?other=conversational)

[ 8-bit precision ](/models?other=8-bit)

### Instructions to use AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS with libraries, inference providers, notebooks, and local apps. Follow these links to get started.

- Libraries
[Transformers](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS?library=transformers)How to use AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS with Transformers:

# Use a pipeline as a high-level helper from transformers import pipeline pipe = pipeline("text-generation", model="AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS") messages = [ { "role": "user", "content": [ {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"}, {"type": "text", "text": "What animal is on the candy?"} ] }, ] pipe(text=messages)

# Load model directly from transformers import AutoProcessor, AutoModelForImageTextToText processor = AutoProcessor.from_pretrained("AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS") model = AutoModelForImageTextToText.from_pretrained("AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS") messages = [ { "role": "user", "content": [ {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"}, {"type": "text", "text": "What animal is on the candy?"} ] }, ] inputs = processor.apply_chat_template( messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", ).to(model.device) outputs = model.generate(**inputs, max_new_tokens=40) print(processor.decode(outputs[0][inputs["input_ids"].shape[-1]:]))

- Notebooks
[Google Colab](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS/colab)[Kaggle](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS/kaggle)- Local Apps
[Settings](/settings/local-apps) [vLLM](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS?local-app=vllm)How to use AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS with vLLM:

##### Install from pip and serve model

# Install vLLM from pip: pip install vllm # Start the vLLM server: vllm serve "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS" # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:8000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

##### Use Docker

docker model run hf.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS

[SGLang](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS?local-app=sglang)How to use AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS with SGLang:

##### Install from pip and serve model

# Install SGLang from pip: pip install sglang # Start the SGLang server: python3 -m sglang.launch_server \ --model-path "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

##### Use Docker images

docker run --gpus all \ --shm-size 32g \ -p 30000:30000 \ -v ~/.cache/huggingface:/root/.cache/huggingface \ --env "HF_TOKEN=<secret>" \ --ipc=host \ lmsysorg/sglang:latest \ python3 -m sglang.launch_server \ --model-path "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS" \ --host 0.0.0.0 \ --port 30000 # Call the server using curl (OpenAI-compatible API): curl -X POST "http://localhost:30000/v1/chat/completions" \ -H "Content-Type: application/json" \ --data '{ "model": "AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS", "messages": [ { "role": "user", "content": "What is the capital of France?" } ] }'

[Docker Model Runner](/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS?local-app=docker-model-runner)How to use AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS with Docker Model Runner:

docker model run hf.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS


#
[
](#qwen36-27b-aeon-ultimate-uncensored-multimodal-nvfp4-mtp-xs)
Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS


Deployment, operations & benchmarks →[github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash]The GitHub repo is the source of truth for the production deployment guide, hardware-tuned docker-compose configs, full configuration reference, measured benchmarks, and

`AGENTS.md`

— an operator's manual that pre-empts common stale-documentation traps.


[DGX Spark performance —]previousproduction(v3 image, 2026-04-29 — superseded by the DFlash n=12 recipe below)Served with

DFlash spec decode(not the MTP head)on this XS body, the v3 image (`ghcr.io/aeon-7/vllm-aeon-ultimate-dflash:qwen36-v3`

) clocks38.5 tok/s median, 71.3 tok/s peakthinking-on /38.1 / 68.4thinking-off — a+18 % median / +26 % peaklift over the prior v2.1 image and a+17 % / +21 %stacked lift vs the original`-NVFP4`

(compressed-tensors) production. Median TTFT is247 ms(was 325 ms — −24 %). See the[GitHub Performance section]for the four-config comparison table.

[🆕 Next-gen container — AEON vLLM Ultimate (2026-06-04)]

[— vLLM]`ghcr.io/aeon-7/aeon-vllm-ultimate:latest`

0.22.1+PR #44389 Triton NVFP4 KV cache(~3× KV capacity) + DFlash + TurboQuant K8V4 + AEON sm_121a patches.

The XS body — even though it ships with native MTP heads — works great with anPair withexternalDFlash drafter.[for big throughput gains over the native MTP path.]`z-lab/Qwen3.6-27B-DFlash`


[🏆 Live production bench — DFlash n=12 on]`aeon-vllm-ultimate:latest`

(2026-06-07)Measured on the running service, reasoning-model aware (counts reasoning+content tokens, exact

`completion_tokens`

, decode-window rate; 512-tok generations, temp 0.3):

Category single-stream decode tok/s TTFT reasoning59.3⚡193 ms math 55.4242 ms code 52.3241 ms summary 31.8 265 ms dialogue 25.0 148 ms prose 22.6 241 ms OVERALL median42.1241 msConcurrent ×16 (mixed categories, steady-state round 2):

164.7 tok/s aggregate, 732 ms TTFT. DFlash acceptance28.4 %overall —3.4 of 12 drafted tokens accepted per step(much higher on structured text).The speedup is

content-dependent: structured text (reasoning / math / code) maxes the DFlash acceptance window →52–59 tok/s; high-entropy creative text (prose / dialogue) accepts fewer drafts → ~22–25 tok/s.`num_speculative_tokens=12`

(z-lab default 15). BF16 KV is required (DFlash's non-causal drafter is incompatible with fp8 KV — see Usage).

[Apples-to-apples (sampled, n_spec=4 — for comparing speculators at identical settings)]

Bench (8 generic prompts, 200-tok output) MTP + NVFP4 KV MTP + FP8 KV DFlash (n=4) + BF16 KV Single-stream tok/s 17.3 17.4 24.3(+40 %)Single-stream TPOT 57.8 ms 57.1 ms 40.8 ms(-28 %)Concurrent ×4 aggregate peak ~64 tok/s ~66 tok/s ~87 tok/s(+32 %)MTP + NVFP4 KV remains the

capacityplay (~3× more KV blocks at same memory); DFlash on this XS body is thethroughputplay. v3 image remains stable production target if you need FP8 KV + DFlash; in the new image DFlash requires`--kv-cache-dtype auto`

(BF16). Full recipe + 4-config comparison:[container README].


🙏 Reference recipe credit:The conv1d-preserved NVFP4 + MTP graft pipeline used to build this XS variant is based on['s validated]sakamakismile[Qwen3.6-27B-NVFP4-MTP series](22K+ downloads). They worked out the modelopt config — including the strategic decision to quantize the GDN projection matmuls to NVFP4 while preserving`linear_attn.conv1d`

at BF16 — and the MTP-head graft technique. We adapted the recipe to AEON-Ultimate's abliterated weights and ship both the conv1d-preserved-only XS variant (matching their footprint) and a heavier regular-MTP variant that additionally keeps the projections at BF16. Full credit for the underlying recipe → sakamakismile.

##
[
](#what-xs-means--and-what-its-not)
What "XS" means — and what it's *not*

This is the **extra-small footprint** sibling of [ -Multimodal-NVFP4-MTP](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP). XS is

**not "everything to FP4."**It is a deliberate, principled split: the heavy GDN matmul projections drop to NVFP4 (where they're bandwidth-bound and FP4 wins big), while the SSM-critical

`linear_attn.conv1d`

kernel **stays BF16**(where FP4 has documented stability problems on long-context recurrence).

Multimodal-NVFP4-MTP (regular) |
Multimodal-NVFP4-MTP-XS (this repo) |
|
|---|---|---|
`linear_attn` projections (`in_proj_qkv` , `in_proj_z` , `in_proj_a/b` , `out_proj` ) |
preserved BF16 (~11 GB) | quantized to NVFP4 (~3 GB) |
`linear_attn.conv1d` (SSM 1D convolution — recurrence-critical) |
preserved BF16 |
preserved BF16 ✅ |
`linear_attn` SSM state vectors (`A_log` , `dt_bias` , `norm.weight` ) |
preserved BF16 | preserved BF16 ✅ |
`mtp.*` head (grafted bf16 from base, bit-exact verified) |
yes | yes |
| Vision tower | preserved BF16 | preserved BF16 |
Total disk |
~27 GB |
~21 GB |
VRAM footprint at runtime |
~28 GB | ~22 GB |

**This is a smart, strategic quantization — not a precision compromise.** The conv1d preservation matters: the GatedDeltaNet recurrence depends on the 1D convolution behaving numerically like its training distribution, and FP4 quantization of `conv1d`

has been observed to cause drift on long-context inference in community testing. By keeping conv1d BF16 while quantizing the projections (which are bandwidth-limited matmuls where FP4 is a clean win), we get the ~6 GB footprint reduction without sacrificing the part of the model that's actually fragile under quantization. This is the same principle modelopt's `NVFP4_DEFAULT_CFG`

applies by default and the same recipe sakamakismile validated across his Qwen3.6-NVFP4-MTP series (22K+ downloads).

**When to pick which:**

**Pick the regular variant**if you have ≥48 GB VRAM. Even the*projection*weights at BF16 give a small additional safety margin on long-context recurrence stability.**Pick this XS variant**if you have**24–32 GB VRAM**(RTX 5090, single GPUs without headroom for full BF16 GDN). The conv1d preservation guarantees the SSM recurrence stays numerically stable; the ~6 GB savings buy meaningful KV-cache headroom on tight GPUs.

We ship both because we have the headroom on RTX PRO 6000 / B100/B200 to run the larger, more numerically-conservative version, and several users on tighter cards have asked for the smaller one. **Neither variant** quantizes `linear_attn.conv1d`

— that would be a different (and not-recommended) variant we have explicitly chosen not to ship.

##
[
](#variants)
Variants

| Format | Size | Use case |
|---|---|---|
|

[NVFP4 (compressed-tensors + DFlash)](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4)[Multimodal-NVFP4-MTP](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP)[Text-NVFP4-MTP](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP)**Multimodal-NVFP4-MTP-XS***(this repo)***21 GB**[Text-NVFP4-MTP-XS](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS)##
[
](#what-this-is)
What this is

The **modelopt-format NVFP4 + MTP variant, multimodal-preserved, with linear_attn projections fully quantized**, of

[AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16)— the lossless abliteration of Qwen 3.6 27B (KL 0.000492 vs base, 0/100 refusals, multimodal preserved, hybrid GDN-aware quantization).

Specifically:

**Body quantized to NVFP4**via`nvidia-modelopt`

0.43.0 with`NVFP4_DEFAULT_CFG`

. modelopt format, served by vLLM through`--quantization modelopt`

.**Linear-attn / GatedDeltaNet projections quantized to NVFP4**(this is the XS difference). Only`linear_attn.conv1d`

is kept BF16 (modelopt's default). The community has validated this approach on Qwen3.5/3.6-NVFP4 builds with 22K+ downloads on sakamakismile's reference recipes; we re-ran calibration on our abliterated weights and the model serves correctly.**Vision tower preserved BF16**(333 keys). Multimodal inference fully functional.**MTP head grafted from the base**`Qwen/Qwen3.6-27B`

checkpoint (15 tensors, BF16, bit-exact verified). Powers`--speculative-config '{"method":"qwen3_5_mtp",...}'`

for self-speculative decoding without a separate drafter.

##
[
](#why-mtp)
Why MTP

Multi-Token Prediction (MTP) lets the model predict multiple future tokens per forward pass via the trained `mtp.*`

head, enabling **speculative decoding without a separate drafter model**. The acceptance rate is high because the drafter is the model itself — same architecture, same weights, same distribution.

Indicative published numbers (sakamakismile's reference recipe on RTX 5090):

- Single-stream short prompts at
`n=3`

: ~132 tok/s - Single-stream long-form: ~105 tok/s
- 2-parallel aggregate (256K + KV FP8): ~189-207 tok/s
- Mean acceptance length: ~3.0-4.0 (compared to DFlash chains of ~2.0-2.3)

Validated benchmarks of the AEON-Ultimate XS variant land in the [GitHub repo](https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash#performance) once measured.

##
[
](#🎯-when-to-pick-this-variant--measured-hardware-routing)
🎯 When to pick this variant — measured hardware routing

The right speculative-decode method depends on **memory architecture**:

| Hardware tier | Recommended variant | Why |
|---|---|---|
DGX Spark / GB10 (sm_121a, unified memory) |
Either:
`-NVFP4` (DFlash) |
Spark prefers DFlash regardless of body. The XS body with DFlash spec lands at 37.6 tok/s median, 68.7 tok/s peak on Spark — the highest measured config. The grafted MTP head in this repo is unused in that path. Never use — that lands at only 24.1 tok/s median.`--speculative-config '{"method":"qwen3_5_mtp",...}'` on Spark |
RTX PRO 6000 Blackwell (96 GB dedicated VRAM) |
or this XS variant for ~10 % faster decode |

**B100 / B200***(sm_100, dedicated FP4)*[Multimodal-NVFP4-MTP](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP)(preferred — GDN BF16 fits) or this XS**RTX 5090***(sm_120, 32 GB dedicated VRAM)***This XS variant**✅ if you use vision;[Text-XS](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP-XS)if text-only**A100 / H100***(no native FP4)*[BF16](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16)Full bench numbers: [GitHub repo Performance section](https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash#performance).
| **A100 / H100** (no native FP4) | [BF16](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16) |

##
[
](#usage)
Usage

###
[
](#vllm-serve--dedicated-vram-blackwell-default-mtp-via-grafted-head)
vLLM serve — dedicated-VRAM Blackwell (default: MTP via grafted head)

```
# One-time: pull this repo locally
hf download AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS \
--local-dir ./aeon-ultimate-multimodal-nvfp4-mtp-xs
# Serve
export VLLM_NVFP4_GEMM_BACKEND=flashinfer-cutlass
export VLLM_USE_FLASHINFER_MOE_FP4=0
export VLLM_USE_FLASHINFER_SAMPLER=1
vllm serve ./aeon-ultimate-multimodal-nvfp4-mtp-xs \
--quantization modelopt \
--trust-remote-code \
--max-model-len 262144 \
--max-num-seqs 32 \
--max-num-batched-tokens 32768 \
--gpu-memory-utilization 0.94 \
--enable-chunked-prefill \
--enable-prefix-caching \
--reasoning-parser qwen3 \
--tool-call-parser qwen3_coder \
--enable-auto-tool-choice \
--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'
```


`num_speculative_tokens=3`

is the canonical setting for `qwen3_5_mtp`

. Higher values diverge the drafter further from the target distribution and acceptance falls.

###
[
](#vllm-serve--dgx-spark-dflash-spec-not-mtp--current-production-recipe-2026-06-07)
vLLM serve — DGX Spark (DFlash spec, *not* MTP — current production recipe, 2026-06-07)

For DGX Spark, swap the spec method to DFlash. DFlash's block-diffusion drafter is decisively better than MTP's n=3 on unified memory. **This is the exact recipe running in production**, on the AEON vLLM Ultimate image [ ghcr.io/aeon-7/aeon-vllm-ultimate:latest](https://github.com/AEON-7/vllm-ultimate-dgx-spark) (vLLM 0.22.1 + PR #44389).

```
# Pull the DFlash drafter alongside this body
hf download z-lab/Qwen3.6-27B-DFlash --local-dir ./qwen36-27b-dflash
export VLLM_NVFP4_GEMM_BACKEND=flashinfer-cutlass
export VLLM_USE_FLASHINFER_MOE_FP4=0
export VLLM_USE_FLASHINFER_SAMPLER=1
vllm serve ./aeon-ultimate-multimodal-nvfp4-mtp-xs \
--quantization modelopt \
--trust-remote-code \
--mamba-cache-dtype float16 \
--mamba-block-size 256 \
--max-model-len 262144 \
--max-num-seqs 64 \
--max-num-batched-tokens 32768 \
--gpu-memory-utilization 0.69 \
--enable-chunked-prefill \
--enable-prefix-caching \
--reasoning-parser qwen3 \
--tool-call-parser qwen3_coder \
--enable-auto-tool-choice \
--attention-backend flash_attn \
--speculative-config '{"method":"dflash","model":"./qwen36-27b-dflash","num_speculative_tokens":12}'
```


**Critical DFlash config rules (learned the hard way):**

**Do NOT set**DFlash's drafter uses`--kv-cache-dtype fp8_e4m3`

.*non-causal*attention (block diffusion) and**no vLLM backend supports non-causal + fp8 KV**(FLASH_ATTN/FLEX do non-causal but reject fp8; FLASHINFER/TRITON do fp8 but reject non-causal). Leave KV at default**BF16**and use`--attention-backend flash_attn`

(or omit it and let vLLM auto-select FLASH_ATTN for both body and drafter). Forcing`flashinfer`

here will fail to boot.(z-lab's published default is 15; 12 trades a little acceptance for less wasted draft compute).`num_speculative_tokens=12`

because this host co-runs Qwen3-ASR (:8001) + Qwen3-TTS (:8002). Keep it`--gpu-memory-utilization 0.69`

**≤ 0.7**when co-hosting; raise toward 0.88 only if vLLM runs alone. BF16 KV is 2× fp8, but full 256k context still fits — KV cache holds**487k tokens / 1.86× concurrency at 262,144 ctx**.


(Prior`qwen36-v3`

image with FP8 KV + DFlash measured 38.5/71.3 tok/s thinking-on; the recipe above on the new image is the current production target — see the live benchmark table at the top.)

###
[
](#configuration-notes)
Configuration notes

is required for this body (not`--quantization modelopt`

`compressed-tensors`

— different format).uses the grafted MTP head; correct for`--speculative-config '{"method":"qwen3_5_mtp", ...}'`

**dedicated-VRAM Blackwell**. Don't use this on DGX Spark.uses an external DFlash drafter; correct for`--speculative-config '{"method":"dflash", ...}'`

**DGX Spark**. The grafted MTP head in this repo sits unused in this path (~0.85 GB dead weight). Don't use this on RTX PRO 6000 or B100/B200 — they prefer MTP.is the validated cap on RTX PRO 6000;`--gpu-memory-utilization 0.94`

`0.85`

is the cap on DGX Spark (unified memory thrashes higher).

##
[
](#quantization-recipe)
Quantization recipe

**Tool**:`nvidia-modelopt`

0.43.0 with`NVFP4_DEFAULT_CFG`

**Loader**:`Qwen3_5ForConditionalGeneration.from_pretrained`

(multimodal-preserved class)**Calibration**:`neuralmagic/calibration`

LLM split, 20 samples × 8192 tokens**Excluded from quantization (kept BF16)**— XS variant differences from the regular variant in**bold**:`lm_head`

,`proj_out.*`

,`*router*`

,`*mlp.gate.*`

(NVFP4_DEFAULT_CFG)*(NVFP4_DEFAULT_CFG default — kept BF16 because FP4 quantization of the SSM 1D convolution causes drift on long-context recurrence; this is the recurrence-critical kernel of the GatedDeltaNet block.`*linear_attn.conv1d*`

,`*mixer.conv1d*`

**Both regular and XS variants preserve this.**)*(XS difference — the projection matmuls`*linear_attn*`

is NOT broadly excluded`in_proj_qkv`

,`in_proj_z`

,`in_proj_a/b`

,`out_proj`

get NVFP4-quantized; saves ~8 GB; FP4 is a clean win on bandwidth-bound matmuls)`*visual*`

(vision tower preservation)`*mtp*`

(MTP head preservation)`*output_layer*`

,`output.*`


**MTP graft**: 15 tensors copied bf16 from`Qwen/Qwen3.6-27B`

after modelopt export**Pipeline**: lna-lab/GGUF-to-NVFP4-SM120 reference recipe, adapted for AEON-Ultimate-BF16 input + separate MTP source

##
[
](#provenance--credits)
Provenance & credits

**BF16 source**:. See that card for the full abliteration pipeline.`AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16`

**MTP graft technique**:[lna-lab/GGUF-to-NVFP4-SM120](https://github.com/lna-lab/GGUF-to-NVFP4-SM120)(`docs/MTP_GRAFT_RECIPE.md`

)**Reference benchmark recipes**:`sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP`

**Quantization**: NVIDIA TensorRT Model Optimizer (`nvidia-modelopt`

0.43.0)**Base**: Alibaba Qwen team —`Qwen/Qwen3.6-27B`


##
[
](#license--responsibility)
License + responsibility

Apache 2.0, inherited from `Qwen/Qwen3.6-27B`

. **This is an uncensored model.** Read the full [User Responsibility & Arbitration Clause](https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16#user-responsibility--arbitration-clause) on the BF16 source card before deploying. Summary: you implement downstream safety layers (input validation, output filtering, content moderation, audit logging, rate limiting, access controls, human-in-the-loop for high-risk workflows). The model has no opinions of its own — you supply the opinions, the judgment, and the ethics.

##
[
](#☕-support-the-work)
☕ Support the work

If this release has been useful, tips are deeply appreciated — they go directly toward more compute, more models, and more open releases.

₿ Bitcoin (BTC)![]() `bc1q09xmzn00q4z3c5raene0f3pzn9d9pvawfm0py4` |
Ξ Ethereum (ETH)![]() `0x1512667F6D61454ad531d2E45C0a5d1fd82D0500` |
◎ Solana (SOL)![]() `DgQsjHdAnT5PNLQTNpJdpLS3tYGpVcsHQCkpoiAKsw8t` |
ⓜ Monero (XMR)![]() `836XrSKw4R76vNi3QPJ5Fa9ugcyvE2cWmKSPv3AhpTNNKvqP8v5ba9JRL4Vh7UnFNjDz3E2GXZDVVenu3rkZaNdUFhjAvgd` |


Ethereum L2s (Base, Arbitrum, Optimism, Polygon, etc.) and EVM-compatible tokenscan be sent to the same Ethereum address.

- Downloads last month
- 53,567

## Model tree for AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS

Base model

[Qwen/Qwen3.6-27B](/Qwen/Qwen3.6-27B)