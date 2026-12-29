# Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF

## 主贴 (Main Post)

大家好。终于我找到了一种方法，通过 Wasserstein 度量 (W1) 修复了量化 GGUF 模型中的 *ssm_conv1d* 张量漂移问题。在检测张量中的数值不稳定和漂移方面，它比 Kullback-Leibler (KL) 散度要好得多。

这三个层都是 `ssm_conv1d.weight` 层——负责长上下文记忆的递归状态转移层。看起来 Qwen 团队可能还没有意识到 SSM 层中的这种特定漂移问题。我在 Unsloth 的量化版本中也发现了同样的 bug。

| 张量 (Tensor) | α | D (对数比) | 修复前 W1 | 修复后 W1 |
| :--- | :--- | :--- | :--- | :--- |
| blk.36.ssm_conv1d.weight | 0.5765 | 0.553 | 0.0038 | 0.0009 |
| blk.37.ssm_conv1d.weight | 0.5768 | 0.725 | 0.0040 | 0.0009 |
| blk.38.ssm_conv1d.weight | 0.6533 | 0.649 | 0.0026 | 0.0006 |

模型中的其他张量都是健康的。

### 相关链接
- **修复版模型:** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Wasserstein-GGUF)
- **更新的修复版模型 (Genesis):** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF)
- **训练用的 safetensors:** [Hugging Face - LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-safetensors](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-safetensors)
- **基准测试:** [Hugging Face - before_and_after.png](https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/blob/main/before_and_after.png)

该模型基于: [HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive](https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive)。感谢 HauhauCS 所做的出色工作。

### 技术资源
- **系统提示词 (System Prompt):** [Pastebin](https://pastebin.com/pU25DVnB)
- **对话模板 (Chat Template):** [Pastebin](https://pastebin.com/9qYx0QT8)
- **推荐量化格式:** `MXFP4_MOE`

### 推荐设置 (LM Studio)
| 参数 | 数值 |
| :--- | :--- |
| 温度 (Temperature) | 0.7 |
| Top K 采样 | 20 |

## 评论 (精选)

- **评论 1 (Jenkins_Leeroy):** 为什么这比像 `ollama.com/huihui_ai/Qwen3.6-abliterated` 这样的模型更好？你能也发布 KL 散度数据吗？
- **评论 2 (EvilEnginer - 楼主):** 这个模型的 KL 散度和 HauhauCS 的一样，是 0.0764。我是从模型元数据中得到这个信息的。
- **评论 3 (Zueuk):** 嗯，MXFP4 听起来像是 30 系列显卡跑不起来的东西……
- **评论 4 (EvilEnginer - 楼主):** 我正在 3060 12GB 上使用。有点慢（每秒 10 个 token），但可以使用。
