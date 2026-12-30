# Tweet by Sumanth_077

Source: https://x.com/sumanth_077/status/2047622488209989924?s=12
Author: @Sumanth_077

---

DeepSeek just dropped V4!

Two open-source MoE models with 1M context windows under MIT license.

DeepSeek-V4-Pro: 1.6T total parameters (49B active per token), pre-trained on 33T tokens. This makes it the largest open-source model available - bigger than Kimi K2.6 (1.1T) and more than twice the size of DeepSeek V3.2 (685B).

DeepSeek-V4-Flash: 284B total (13B active), trained on 32T tokens. The efficiency model for faster responses.

Both models were built from the ground up for 1M context - not as a bolt-on feature.

Traditional Transformers hit quadratic attention scaling at long contexts, making 1M tokens computationally brutal.

DeepSeek's hybrid attention architecture (Compressed Sparse Attention + Heavily Compressed Attention) solves this: 27% of inference FLOPs and 10% of KV cache compared to V3.2.

That's what makes 1M context practical.

V4-Pro scores 80.6% on SWE-bench Verified - 0.2 points behind Claude Opus 4.6. On LiveCodeBench: 93.5% (vs Claude's 88.8%). Terminal-Bench 2.0: 67.9% vs Claude's 65.4%. MMLU-Pro: 87.5%.

V4-Pro costs $3.48 per million output tokens. Claude Opus 4.6 costs $25. That's 86% cheaper at nearly identical coding performance.

Available now on Hugging Face with full weights under MIT license.

I've shared the link to the model weights in replies!