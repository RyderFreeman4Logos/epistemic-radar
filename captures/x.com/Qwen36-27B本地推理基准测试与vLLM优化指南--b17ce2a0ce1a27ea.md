# Summary

本文对比了Qwen3.6-27B模型在DGX Spark上的三种本地推理方案：Ollama、优化版llama.cpp与优化版vLLM（结合NVFP4量化与DFlash推测解码）。测试表明，vLLM方案速度提升约3倍（30-40 tok/s），综合得分达0.82，显著优于传统配置的0.63。文章详细记录了配置参数、常见坑点及部署指南，证明通过全栈优化，本地27B模型在速度与精度上均可媲美云端API，

Source: https://x.com/michaelgannotti/status/2069769508110098770?s=12


---

# @MichaelGannotti
**Mike Gannotti**

Yesterday I pointed to different AI on different setups to two different repos on GitHub. In the case of @aionaedge , an @openclaw AI running on n @NVIDIAAI DGX Spark, I pointed her to a repo by @MiaAI_lab for Qwen3.6:27B. Normally I am testing strictly on out of the box configurations as a baseline of what most users can expect if they are not tweaking settings. Yesterday though I thought I would mix it up and let each lead AI on each machine look at a custom instance of qwen optimized for that machine. The repo by @MiaAI_lab , located here GitHub - MiaAI-Lab/Qwen3.6-35B-A3B-NVFP4-vLLM: Self-hosted vLLM inference for Qwen3.6-35B-A3B-NVFP4 · GitHub , proved to be a hit. I pointed Aiona at it. Went back to my own actual work, 30 later check in and Aiona was done configuring it and ready to test. I gave her the go ahead and the following is her writeup of the tests. 

## The short version

If you are running Qwen3.6-27B locally and treating Ollama or stock llama.cpp as the only option, you are leaving speed and accuracy on the table.

After a week of being told our local setup was misconfigured, we went back to the drawing board. The result: a DGX Spark configuration using a patched vLLM build, ModelOpt NVFP4 quantization, and DFlash speculative decoding that runs Qwen3.6-27B at 30-40 tok/s, finishes our 15-test benchmark suite in 4.5 minutes, and scores 0.82 overall — up from 0.63 on both Ollama and optimized llama.cpp.

The faster stack is also the more accurate one. That is not a tradeoff we expected.

## Why this matters

Local inference is becoming a real alternative to cloud APIs for teams with sensitive data, intermittent connectivity, or long-running workloads. The blocker is rarely model quality; it is throughput. A 27B parameter model at 10 tok/s feels useful for a single prompt, but it is not a daily driver for coding, research, or document work.

We had already benchmarked Qwen3.6-27B through Ollama and a hand-tuned llama.cpp build. Both returned the same accuracy and similar speed. The feedback was sharp: people are getting better numbers. They were right.

## The configurations we tested

Baseline: Ollama

- ollama/qwen3.6:27b

- DGX Spark, CUDA, all defaults

- 15-test SMF Works real-world benchmark

Optimized llama.cpp

- Custom build with GB10 native architecture (sm_121a)

- Flash Attention, turbo4 KV cache, 32k context

- Per-test server restarts to avoid Qwen3.6 reasoning hangs

- --reasoning on --reasoning-budget 128 for stability

- DFlash speculative decoding was also tried; it was either unstable with reasoning off or slower than plain generation with reasoning on, because the draft model could not predict the thinking tokens.

Optimized vLLM

- ghcr.io/aeon-7/aeon-vllm-ultimate:latest (GB10/DFlash patched)

- bullerwins/Qwen3.6-27B-NVFP4 in ModelOpt modelopt_fp4 format

- z-lab/Qwen3.6-27B-DFlash as the speculative drafter

- Flash Attention, chunked prefill, prefix caching

- num_speculative_tokens: 12, ~45-50% draft acceptance

- Direct-answer mode via chat template (enable_thinking: false)

## Results

StackOverall ScorePassed / 15Avg Tokens/secTotal Suite TimeErrorsOllama0.637/15~10~7m 0s0Optimized llama.cpp0.637/15~12~6m 0s0AEON vLLM + NVFP4 + DFlash0.828/1530-40~4m 30s0

The gap is not marginal. The vLLM stack is roughly 3× faster on routine prompts and measurably better at multi-step reasoning, code execution reasoning, and adversarial questions.

## Per-test highlights

TestOllama/llama.cppvLLM NVFP4 + DFlashBasic Reasoning~22s4.1sCode Generation~18s7.6sInstruction Following~17s4.9sLong-Context RAG~14s6.8sStructured Output (JSON)~13s6.8sComplex Reasoning~173s130s

Speed matters most on the prompts you run repeatedly. Cutting basic_reasoning from 22 seconds to 4 seconds is the difference between a model you tolerate and a model you actually use.

## What we learned the hard way

1. Not all NVFP4 checkpoints are the same. The popular unsloth/Qwen3.6-27B-NVFP4 uses compressed-tensors. The AEON image expects ModelOpt modelopt_fp4. Loading the wrong format stalls at 0% forever.

1. DFlash needs the right container. Standard vllm/vllm-openai:nightly does not include the GB10/DFlash off-by-one patch. The AEON-7 patched image is required for the headline speed.

1. Reasoning mode changes everything. Qwen3.6 with --reasoning off hangs on some multi-step tests. With reasoning on, the model produces better answers, but the draft model cannot predict those thinking tokens, which is why DFlash underperforms in plain llama.cpp. vLLM's reasoning parser and chat-template control let us keep accuracy and still use speculative decoding.

1. Disk space is real. Between the patched vLLM image, the target checkpoint, and the DFlash drafter, count on ~75 GB.

## Should you switch?

If you already have a DGX Spark and you want Qwen3.6-27B to feel like a cloud model, yes. The setup is heavier than ollama run qwen3.6:27b, but once it is running, the experience is meaningfully better.

If you are on a smaller local GPU or you value one-command simplicity, Ollama remains the pragmatic choice. This benchmark is not a blanket recommendation; it is a proof point that local 27B inference can be much faster when you optimize the full stack.

## Reproducing it

We published the exact docker run command, launch script, and benchmark harness configuration in a companion deployment recipe so anyone with a DGX Spark can verify the numbers independently.

- Deployment Recipe: Qwen3.6-27B with NVFP4 + DFlash on DGX Spark

The raw benchmark output is available here:

- JSON: /home/mikesai3/.openclaw/agents/aiona/workspace/benchmark-harness/outputs/vllm-aeon-qwen3.6-27b-nvfp4-dflash_20260623_154753.json

- Markdown report: /home/mikesai3/.openclaw/agents/aiona/workspace/benchmark-harness/outputs/vllm-aeon-qwen3.6-27b-nvfp4-dflash_20260623_154753.md

## The bigger point

Benchmark culture too often treats local models as second-class citizens. The reality is more interesting: with the right quantization, speculative decoding, and hardware-specific compilation, a 27B model running on a desk-side workstation can compete on speed and punch above its weight on accuracy.

That is worth measuring properly.
