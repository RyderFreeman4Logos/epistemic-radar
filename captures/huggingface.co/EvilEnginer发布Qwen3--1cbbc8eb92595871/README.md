# Summary

开发者EvilEnginer发布Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF模型，通过Wasserstein度量修复量化GGUF模型中ssm_conv1d张量漂移问题，该问题影响长上下文记忆层。数据显示修复后W1距离显著降低，证明方法优于KL散度。模型基于HauhauCS的激进量化版本，推荐MXFP4_MOE量化格式，适用于LM Studio，温度0.7、

Source: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF


---

# Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF

## Main Post

Hello everyone. Finally I found a way to fix *ssm_conv1d* tensor drift in quantized GGUF models via Wasserstein metric (W1). It's a lot better than Kullback-Leibler (KL) for detecting numerical instability and drift in tensors.

All three are `ssm_conv1d.weight` layers – recurrent state transition layers responsible for long-context memory. It appears the Qwen team may not be aware of this specific drift issue in the SSM layers. I found the same bug in quants from Unsloth.

| Tensor | α | D (log-ratio) | W1 before | W1 after |
| :--- | :--- | :--- | :--- | :--- |
| blk.36.ssm_conv1d.weight | 0.5765 | 0.553 | 0.0038 | 0.0009 |
| blk.37.ssm_conv1d.weight | 0.5768 | 0.725 | 0.0040 | 0.0009 |
| blk.38.ssm_conv1d.weight | 0.6533 | 0.649 | 0.0026 | 0.0006 |

Other tensors in the model are healthy.

### Links
- **Fixed Model:** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF)
- **Updated Fixed Model (Genesis):** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF)
- **Safetensors for training:** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-safetensors](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-safetensors)
- **Benchmark:** [Hugging Face - before_and_after.png](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/blob/main/before_and_after.png)

The model is based on: [HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive](https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive). Thanks to HauhauCS for the amazing job.

### Technical Resources
- **System Prompt:** [Pastebin](https://pastebin.com/pU25DVnB)
- **Chat Template:** [Pastebin](https://pastebin.com/9qYx0QT8)
- **Recommended Quant:** `MXFP4_MOE`

### Recommended Settings (LM Studio)
| Parameter | Value |
| :--- | :--- |
| Temperature | 0.7 |
| Top K Sampling | 20 |

## Comments (Selected)

- **Comment 1 (Jenkins_Leeroy):** Why is this better than something like `ollama.com/huihui_ai/Qwen3.6-abliterated`? Can you publish KL divergence too?
- **Comment 2 (EvilEnginer - OP):** KL divergence for this model is the same as HauhauCS - 0.0764. I got this info from model metadata.
- **Comment 3 (Zueuk):** hmm, MXFP4 sounds like something that doesn't work on the 30 series...
- **Comment 4 (EvilEnginer - OP):** I am using it on 3060 12GB. Kinda slow (10 tokens per second) but works.
