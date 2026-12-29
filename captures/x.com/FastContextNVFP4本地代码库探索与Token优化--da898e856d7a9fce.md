# Summary

本文介绍基于微软FastContext-1.0-4B-RL的NVFP4量化模型，专为GB10 GPU优化。该模型用于本地代码库探索，通过本地读取与搜索提取关键引用，将API Token消耗从约12万降至2.4千，大幅提升部署效率。提供模型权重、代码库及论文链接，适合开发者在本地快速检索代码上下文。

Source: https://x.com/mr_r0b0t/status/2067655530970075570?s=12


---

# @mr_r0b0t
**mr-r0b0t**

Presenting FastContext-NVFP4 for local repo exploration on GB10s — same deploy question, two ways to feed the API solver.

Without FastContext: stuff the whole demo repo into GLM-5.2 → ~120k API tokens

With FastContext NVFP4 on GB10: local Read/Glob/Grep → citations only → ~2.4k API tokens

What this is
- Weights: NVFP4 (ModelOpt) build of Microsoft's FastContext-1.0-4B-RL — a 4B agent trained to explore codebases and return file:line citations (not dump the repo into your main model).
- Hardware: vLLM 0.23+ modelopt, FlashInfer, GB10 SM121 (NVFP4-capable GPU).

Links
- Model: https://huggingface.co/r0b0tlab/FastContext-1.0-4B-RL-NVFP4
- Repo: https://github.com/r0b0tlab/FastContext-1.0-4B-RL-NVFP4
- Base: https://huggingface.co/microsoft/FastContext-1.0-4B-RL
- Paper: https://arxiv.org/abs/2606.14066

[video](https://video.twimg.com/amplify_video/2067655426682871808/vid/avc1/1920x1080/VNNUchJ3QMXa8lAv.mp4?tag=28)
