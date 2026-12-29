Title: Gemma 4 微调指南 | Unsloth 文档

URL Source: https://unsloth.ai/docs/models/gemma-4/train

Markdown Content:
# Gemma 4 微调指南 | Unsloth 文档

[介绍 Unsloth Studio：一个全新的本地 AI Web UI 🦥](https://unsloth.ai/docs/new/studio)

[![Image 1: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252F5W6YArempcQo3pu6l9mk%252Funsloth%2520final%2520space%2520black.png%3Falt%3Dmedia%26token%3Da204ba01-b272-4059-a60d-139dc5d1245d&width=260&dpr=3&quality=100&sign=1e67a6bb&sv=2)![Image 2: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252Fqb5xJcZ4NHJqPEnbI3U2%252Funsloth%2520final%2520space%2520white.png%3Falt%3Dmedia%26token%3Ded5bbc94-79d4-4abd-8b76-5d7ab3a1d468&width=260&dpr=3&quality=100&sign=37eb5a7d&sv=2)](https://unsloth.ai/docs)

⌘Ctrl k

[Reddit](https://www.reddit.com/r/unsloth/)[Discord](https://discord.gg/unsloth)[GitHub](https://github.com/unslothai/unsloth)[Newsletter](https://unsloth.ai/newsletter)

更多

🇺🇸 English

[![Image 3: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252F5W6YArempcQo3pu6l9mk%252Funsloth%2520final%2520space%2520black.png%3Falt%3Dmedia%26token%3Da204ba01-b272-4059-a60d-139dc5d1245d&width=260&dpr=3&quality=100&sign=1e67a6bb&sv=2)![Image 4: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252Fqb5xJcZ4NHJqPEnbI3U2%252Funsloth%2520final%2520space%2520white.png%3Falt%3Dmedia%26token%3Ded5bbc94-79d4-4abd-8b76-5d7ab3a1d468&width=260&dpr=3&quality=100&sign=37eb5a7d&sv=2)](https://unsloth.ai/docs)🇺🇸 English

*   开始 
    *   [🦥主页](https://unsloth.ai/docs)
    *   [⭐初学者？从这里开始！](https://unsloth.ai/docs/get-started/fine-tuning-for-beginners)
    *   [📒Unsloth Notebooks](https://unsloth.ai/docs/get-started/unsloth-notebooks)
    *   [🔮我们所有的模型](https://unsloth.ai/docs/get-started/unsloth-model-catalog)
    *   [📥安装](https://unsloth.ai/docs/get-started/install)
    *   [🧬微调指南](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide)
    *   [💡强化学习指南](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide)

*   新特性 
    *   [🦥介绍 Unsloth Studio](https://unsloth.ai/docs/new/studio)
    *   [Unsloth 更新](https://unsloth.ai/docs/new/changelog)

*   模型 
    *   [✨Gemma 4](https://unsloth.ai/docs/models/gemma-4)

        *   [微调 Gemma 4](https://unsloth.ai/docs/models/gemma-4/train)

    *   [💜Qwen3.5](https://unsloth.ai/docs/models/qwen3.5)
    *   [GLM-5.1](https://unsloth.ai/docs/models/glm-5.1)
    *   [🧩NVIDIA Nemotron 3](https://unsloth.ai/docs/models/nemotron-3)
    *   [🌠Qwen3-Coder-Next](https://unsloth.ai/docs/models/qwen3-coder-next)
    *   [GLM-4.7-Flash](https://unsloth.ai/docs/models/glm-4.7-flash)
    *   [MiniMax-M2.5](https://unsloth.ai/docs/models/minimax-m25)
    *   [🥝Kimi K2.5](https://unsloth.ai/docs/models/kimi-k2.5)
    *   [gpt-oss](https://unsloth.ai/docs/models/gpt-oss-how-to-run-and-fine-tune)
    *   [🚀完整的 LLM 目录](https://unsloth.ai/docs/models/tutorials)

*   基础知识 
    *   [🖥️推理与部署](https://unsloth.ai/docs/basics/inference-and-deployment)
    *   [Claude Code](https://unsloth.ai/docs/basics/claude-code)
    *   [OpenAI Codex](https://unsloth.ai/docs/basics/codex)
    *   [使用 Unsloth 进行多 GPU 训练](https://unsloth.ai/docs/basics/multi-gpu-training-with-unsloth)
    *   [🔎嵌入微调](https://unsloth.ai/docs/basics/embedding-finetuning)
    *   [💎更快的 MoE 训练](https://unsloth.ai/docs/basics/faster-moe)
    *   [🔊文本转语音 (TTS) 微调](https://unsloth.ai/docs/basics/text-to-speech-tts-fine-tuning)
    *   [🦥Dynamic 2.0 GGUFs](https://unsloth.ai/docs/basics/unsloth-dynamic-2.0-ggufs)
    *   [本地 LLM 函数调用指南](https://unsloth.ai/docs/basics/tool-calling-guide-for-local-llms)
    *   [👁️视觉微调](https://unsloth.ai/docs/basics/vision-fine-tuning)
    *   [⚠️故障排除与常见问题](https://unsloth.ai/docs/basics/troubleshooting-and-faqs)
    *   [💬聊天模板](https://unsloth.ai/docs/basics/chat-templates)
    *   [🛠️Unsloth 环境标志](https://unsloth.ai/docs/basics/unsloth-environment-flags)
    *   [♻️持续预训练](https://unsloth.ai/docs/basics/continued-pretraining)
    *   [🏁从最后一个检查点继续微调](https://unsloth.ai/docs/basics/finetuning-from-last-checkpoint)
    *   [📊Unsloth 基准测试](https://unsloth.ai/docs/basics/unsloth-benchmarks)

*   博客 
    *   [⚡新 3 倍速训练 (Packing)](https://unsloth.ai/docs/blog/3x-faster-training-packing)
    *   [500K 上下文长度训练](https://unsloth.ai/docs/blog/500k-context-length-fine-tuning)
    *   [量化感知训练 (QAT)](https://unsloth.ai/docs/blog/quantization-aware-training-qat)
    *   [DGX Station](https://unsloth.ai/docs/blog/dgx-station)
    *   [Unsloth Docker 指南](https://unsloth.ai/docs/blog/how-to-fine-tune-llms-with-unsloth-and-docker)
    *   [使用 NVIDIA DGX Spark 和 Unsloth 微调 LLM](https://unsloth.ai/docs/blog/fine-tuning-llms-with-nvidia-dgx-spark-and-unsloth)
    *   [Blackwell, RTX 50 和 Unsloth](https://unsloth.ai/docs/blog/fine-tuning-llms-with-blackwell-rtx-50-series-and-unsloth)

[由 GitBook 提供支持](https://www.gitbook.com/?utm_source=content&utm_medium=trademark&utm_campaign=xhOjnexMCB3dmuQFQ2Zq&utm_content=site_mXXTe)

本页内容

*   [🐛 Bug 修复 + 提示](https://unsloth.ai/docs/models/gemma-4/train#bug-fixes--tips)
*   [⚡快速开始](https://unsloth.ai/docs/models/gemma-4/train#quickstart)
*   [MoE 微调 (26B-A4B)](https://unsloth.ai/docs/models/gemma-4/train#moe-fine-tuning-26b-a4b)
*   [多模态微调 (E2B / E4B)](https://unsloth.ai/docs/models/gemma-4/train#multimodal-fine-tuning-e2b-e4b)
*   [保存 / 导出微调模型](https://unsloth.ai/docs/models/gemma-4/train#saving-export-fine-tuned-model)
*   [Gemma 4 数据最佳实践](https://unsloth.ai/docs/models/gemma-4/train#gemma-4-data-best-practices)

是否有帮助？

复制

1.   [模型](https://unsloth.ai/docs/models)
2.   [✨Gemma 4 - 如何在本地运行](https://unsloth.ai/docs/models/gemma-4)

# Gemma 4 微调指南

使用 Unsloth 训练 Google 的 Gemma 4 模型。

你现在可以使用 [**Unsloth**](https://github.com/unslothai/unsloth) 训练 Google 的 [Gemma 4](https://unsloth.ai/docs/models/qwen3.5) E2B, E4B, 26B-A4B 和 31B。Unsloth 支持 Gemma 4 的所有视觉、文本、音频和强化学习 (RL) 微调。

*     Unsloth 训练 Gemma 4 的速度比 FA2 设置快 **~1.5 倍**，且显存占用减少 **~60%**（无精度损失）。 
*     我们修复了许多 Gemma 4 训练的通用 [bug](https://unsloth.ai/docs/models/gemma-4/train#bug-fixes--tips)（非 Unsloth 引起）。 
*     Gemma 4 E2B 训练仅需 **8GB 显存**。E4B 需要 10GB 显存。 

[快速开始](https://unsloth.ai/docs/models/gemma-4/train#quickstart)[Bug 修复 + 提示](https://unsloth.ai/docs/models/gemma-4/train#bug-fixes--tips)

通过我们的**免费 Google Colab 笔记本**微调 Gemma 4：

[**E4B + E2B** (Studio)](https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb)

[**31B** (Kaggle)](https://www.kaggle.com/code/danielhanchen/gemma4-31b-unsloth)

[E4B **(视觉 + 文本)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E4B)-Vision.ipynb)

[E4B **(音频)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E4B)-Audio.ipynb)

你可以在我们的 [Unsloth Studio](https://unsloth.ai/docs/new/studio) ✨ 笔记本中通过 UI 免费运行和训练 Gemma 4：

你可以查看[更多笔记本](https://unsloth.ai/docs/models/gemma-4/train#unsloth-core-code-based-guide)。

[![Image 5: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2Fssl.gstatic.com%2Fcolaboratory-static%2Fcommon%2F2f65290ed198da6677931a6fbe6443d2%2Fimg%2Ffavicon.ico&width=20&dpr=3&quality=100&sign=e2fb64e1&sv=2)Google Colab colab.research.google.com](https://colab.research.google.com/github/unslothai/unsloth/blob/main/studio/Unsloth_Studio_Colab.ipynb)

*     Gemma 4 E2B LoRA 运行需要 8-10GB 显存。E4B LoRA 需要 17GB 显存。 
*     **31B QLoRA 需要 22GB 显存**，而 26B-A4B LoRA 需要 >40GB。 
*     支持**导出**/保存模型为 GGUF 等格式，以及全量微调 **(FFT)**。 

### [](https://unsloth.ai/docs/models/gemma-4/train#bug-fixes--tips)

🐛 Bug 修复 + 提示

如果你发现 **Gemma-4 E2B 和 E4B 的损失值 (loss) 在 13-15 之间，这是完全正常的** —— 这是多模态模型的一个常见特性。Gemma-3N、Llama Vision、Mistral vision 模型等也存在这种情况。

**Gemma 26B 和 31B 的损失值较低，通常在 1-3 之间或更低。视觉部分会高出 2 倍，约为 3-5。**

#### [](https://unsloth.ai/docs/models/gemma-4/train#gradient-accumulation-might-inflate-your-losses)

🍇 梯度累积可能会虚增损失值

![Image 6](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FET1GgLeZanVHDpPXLkM9%252FTransformers%2520%252B%2520TRL%2520%252B%2520Gemma-4.png%3Falt%3Dmedia%26token%3D0149149f-4d34-4bcb-a545-42e12d5127eb&width=768&dpr=3&quality=100&sign=fa1d3aaf&sv=2)

![Image 7](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FZZola3h7ujfqz87VdnQm%252FUnsloth%2520%252B%2520Gemma-4.png%3Falt%3Dmedia%26token%3D37fc2b61-ae5b-4203-b9a7-388439aefae5&width=768&dpr=3&quality=100&sign=ef01415b&sv=2)

如果你看到损失值高于 13-15（例如 100 或 300），极有可能是梯度累积未得到正确处理 —— 我们已在 **Unsloth 和 Unsloth Studio 中修复了此问题。**

阅读更多关于梯度累积的信息，请参见我们的梯度累积 bug 修复博客：[https://unsloth.ai/blog/gradient](https://unsloth.ai/blog/gradient)

#### [](https://unsloth.ai/docs/models/gemma-4/train#indexerror-on-gemma-4-31b-and-26b-a4b-inference)

⁉️ Gemma-4 31B 和 26B-A4B 推理时的 IndexError

在对 31B 和 26B 进行推理时，你可能会遇到此错误：

复制
```
File "/.../cache_utils.py", line 937, in update
    keys, values = self.layers[layer_idx].update(...)
IndexError: list index out of range
```

罪魁祸首如下：

复制
```
if hasattr(decoder_config, "num_kv_shared_layers"):
    layer_types = layer_types[: -decoder_config.num_kv_shared_layers]
```

由于 Gemma-4 31B 和 26B-A4B 发布时设置了 `num_kv_shared_layers = 0`。在 Python 中，`-0 == 0`，因此 `layer_types[:-0]` 变成了 `layer_types[:0] == []`。缓存构建时的层槽位为零，导致第一次注意力前向传播在 `Cache.update` 内部崩溃。

#### [](https://unsloth.ai/docs/models/gemma-4/train#use_cache-true-generation-was-gibberish-for-e2b-e4b)

⛔ E2B, E4B 在 `use_cache = True` 时生成的内容是乱码

[查看问题](https://github.com/huggingface/transformers/issues/45242) "[Gemma 4] `use_cache=False` 损坏了注意力计算，产生垃圾 logits #45242"

Gemma-4 E2B 和 E4B 在各层之间共享 KV 状态（`num_kv_shared_layers = 20` 和 `18`）。缓存是早期层存储 KV 以供后期层重用的唯一场所。当 `use_cache=False` 时（正如每个 QLoRA 教程设置的那样，以及 `gradient_checkpointing=True` 强制要求的那样），`Gemma4TextModel.forward` 会跳过缓存构建，导致 KV 共享层不得不从当前隐藏状态本地重新计算 K 和 V。结果导致 logits 变成垃圾，训练损失发散。

**修复前 (**`unsloth/gemma-4-E2B-it`**, 提示词 "What is 1+1?"):**

复制
```
use_cache=True  -> '1 + 1 = **2**'
use_cache=False -> 'BROAD\肯. Specificallyboard K supposed\_n통  \'
max_abs_logit_diff: 48.937500
```

**修复后:**

复制
```
use_cache=True  -> '1 + 1 = **2**'
use_cache=False -> '1 + 1 = **2**'
max_abs_logit_diff: 0.000000     (位级精确一致，所有 9 个 token 均相同)
```

#### [](https://unsloth.ai/docs/models/gemma-4/train#audio-float16-overflow)

📻 音频 float16 溢出

`Gemma4AudioAttention` 在 `masked_fill` 调用中使用 `config.attention_invalid_logits_value = -1e9`。在 fp16 (Tesla T4) 上，-1e9 超过了 fp16 的最大值 65504，导致：

复制`RuntimeError: value cannot be converted to type c10::Half without overflow`

这是由 `self.config.attention_invalid_logits_value` 引起的：

复制
```
attn_weights = attn_weights.masked_fill(
    attention_mask.logical_not(), self.config.attention_invalid_logits_value
)
```

#### [](https://unsloth.ai/docs/models/gemma-4/train#tips-for-gemma-4)

💡 Gemma-4 使用提示

1.     如果你想**保留推理能力**，可以将推理风格的示例与直接回答相结合（保持至少 75% 的推理比例）。否则，你可以完全省略。使用 `gemma-4` 作为非思考型聊天模板，使用 `gemma-4-thinking` 作为思考型变体。对于较大的 26B 和 31B 模型，请使用思考型模板；对于较小的模型，请使用非思考型模板。

 复制
```
from unsloth.chat_templates import get_chat_template
tokenizer = get_chat_template(
    tokenizer,
    chat_template = "gemma-4-thinking", # 或 "gemma-4"
)
```   
2.     要在 
```
tokenizer.apply_chat_template
```
中启用思考模式，请使用 `enable_thinking = True / False`。

启用思考：

 复制
```
processor.tokenizer.apply_chat_template([
    {"role" : "user", "content" : "What is 2+2?"},
], tokenize = False, enable_thinking = True, add_generation_prompt = True)
```  
将打印 
```
<bos><|turn>system\n<|think|><turn|>\n<|turn>user\nWhat is 2+2?<turn|>\n<|turn>model\n
```

禁用思考：

 复制
```
processor.tokenizer.apply_chat_template([
    {"role" : "user", "content" : "What is 2+2?"},
], tokenize = False, enable_thinking = False, add_generation_prompt = True)
```  
将打印 `<bos><|turn>user\nWhat is 2+2?<turn|>\n<|turn>model\n<|channel>thought\n<channel|>` 
3.     Gemma 4 支持 140 种语言，非常适合多语言微调。 
4.     推荐训练 **E4B QLoRA** 而非 **E2B LoRA**，因为 E4B 更大，且量化精度差异微乎其微。Gemma 4 E4B LoRA 效果甚至更好。 
5.     微调后，你可以将其导出为 [GGUF](https://unsloth.ai/docs/models/gemma-4/train#saving-export-your-fine-tuned-model)（用于 llama.cpp/Unsloth/Ollama 等）。 

### [](https://unsloth.ai/docs/models/gemma-4/train#quickstart)

⚡ 快速开始

#### [](https://unsloth.ai/docs/models/gemma-4/train#unsloth-studio-guide)

🦥 Unsloth Studio 指南

Gemma 4 可以在 [Unsloth Studio](https://unsloth.ai/docs/new/studio) 中运行和微调。Unsloth Studio 是我们为本地 AI 开发的新型开源 Web UI。

通过 Unsloth Studio，你可以在 **MacOS, Windows**, Linux 上本地运行模型，并使用 NVIDIA GPU 进行训练。Intel, MLX 和 AMD 的训练支持将于本月推出。

![Image 8](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FpZlhqoILYOzznGpbudUk%252Funsloth%2520studio%2520gemma%2520graphic.png%3Falt%3Dmedia%26token%3D75e41585-e363-45cf-a87e-4d02960766ed&width=768&dpr=3&quality=100&sign=f582df00&sv=2)

1

#### [](https://unsloth.ai/docs/models/gemma-4/train#install-unsloth)

安装 Unsloth

在终端运行：

**MacOS, Linux, WSL:**

复制`curl -fsSL https://unsloth.ai/install.sh | sh`

**Windows PowerShell:**

复制`irm https://unsloth.ai/install.ps1 | iex`

**安装过程很快，大约需要 1-2 分钟。**

2

#### [](https://unsloth.ai/docs/models/gemma-4/train#launch-unsloth)

启动 Unsloth

**MacOS, Linux, WSL and Windows:**

复制`unsloth studio -H 0.0.0.0 -p 8888`

**然后在浏览器中打开** `http://localhost:8888`。

3

#### [](https://unsloth.ai/docs/models/gemma-4/train#train-gemma-4)

训练 Gemma 4

首次启动时，你需要创建一个密码来保护你的账户，以便稍后再次登录。然后，你会看到一个简短的引导向导，用于选择模型、数据集和基本设置。你可以随时跳过它。

在搜索栏搜索 Gemma 4 并选择你需要的模型和数据集。接着，根据需要调整超参数和上下文长度。

![Image 9](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FpZlhqoILYOzznGpbudUk%252Funsloth%2520studio%2520gemma%2520graphic.png%3Falt%3Dmedia%26token%3D75e41585-e363-45cf-a87e-4d02960766ed&width=768&dpr=3&quality=100&sign=f582df00&sv=2)

4

#### [](https://unsloth.ai/docs/models/gemma-4/train#monitor-training-progress)

监控训练进度

点击开始训练后，你将能够监控和观察模型的训练进度。训练损失应稳步下降。完成后，模型将自动保存。

![Image 10](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FeBrnu9zxARIkhOHzd0pq%252FScreenshot%25202026-04-07%2520at%25205.53.32%25E2%2580%25AFAM.png%3Falt%3Dmedia%26token%3Ddae77231-5020-4e8c-b2b8-cc49a98a9edf&width=768&dpr=3&quality=100&sign=d2b16f8a&sv=2)

5

#### [](https://unsloth.ai/docs/models/gemma-4/train#export-your-fine-tuned-model)

导出微调后的模型

完成后，Unsloth Studio 允许你将模型导出为 GGUF、safetensor 等格式。

![Image 11](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252FBtpx58zCdrOD4zB4DPSC%252FScreenshot%25202026-04-07%2520at%25206.12.41%25E2%2580%25AFAM.png%3Falt%3Dmedia%26token%3D05f05af2-5f7f-4b91-9c99-21d6a9b04935&width=768&dpr=3&quality=100&sign=47ef635d&sv=2)

6

#### [](https://unsloth.ai/docs/models/gemma-4/train#compare-fine-tuned-model-vs-original-model)

比较微调模型与原始模型

点击 `Compare Mode`（比较模式）来比较 LoRA 适配器和原始模型。

![Image 12](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F3215535692-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FxhOjnexMCB3dmuQFQ2Zq%252Fuploads%252Fvm2CBSg7QBkKwTMKutyr%252FScreenshot%25202026-04-07%2520at%25206.14.50%25E2%2580%25AFAM.png%3Falt%3Dmedia%26token%3D8c9c159f-9d5b-4468-8984-681d19ebc427&width=768&dpr=3&quality=100&sign=8ef27e25&sv=2)

#### [](https://unsloth.ai/docs/models/gemma-4/train#unsloth-core-code-based-guide)

🦥 Unsloth Core（代码级）指南

我们为 Gemma 4 制作了免费笔记本：

[E4B **(推理 + 文本)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E4B)-Text.ipynb)

[E4B **(视觉 + 文本)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E4B)-Vision.ipynb)

[E4B **(音频)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E4B)-Audio.ipynb)

[**31B** (Kaggle)](https://www.kaggle.com/code/danielhanchen/gemma4-31b-unsloth)

[E2B **(视觉 + 文本)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E2B)-Vision.ipynb)

[E2B **(音频)**](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E2B)-Audio.ipynb)

我们还为较大的 Gemma 4 模型制作了笔记本，但它们需要 A100 GPU：

[Gemma-4-26B-A4B](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(26B_A4B)-Vision.ipynb) - A100 GPU

[Gemma-4-31B](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(31B)-Vision.ipynb) - A100 GPU

**如果你想进行** [**GRPO**](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide)，它可以在 Unsloth 中运行，只需禁用快速 vLLM 推理并改用 Unsloth 推理即可。参考我们的 [**视觉 RL**](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide/vision-reinforcement-learning-vlm-rl) 笔记本示例。**

以下是一个独立的 Gemma-4-26B-A4B-it 文本 SFT 配方。这仅适用于文本 —— 更多详情请参阅我们的[视觉微调](https://unsloth.ai/docs/basics/vision-fine-tuning)部分。

复制
```
from unsloth import FastModel
import torch

model, tokenizer = FastModel.from_pretrained(
    model_name = "unsloth/gemma-4-26B-A4B-it", # 将此更改为 unsloth/gemma-4-E2B-it 等
    dtype = None, # None 表示自动检测
    max_seq_length = 8192, # 任意选择用于长上下文！
    load_in_4bit = True,  # 4 位量化以减少显存占用
    full_finetuning = False, # [新！] 我们现在支持全量微调！
    # token = "YOUR_HF_TOKEN", # 门控模型的 HF Token
)

"""# Gemma 4 可以处理文本、视觉和音频！

让我们首先体验一下 Gemma 4 如何处理多模态输入。我们使用 Gemma 4 推荐的设置 `temperature = 1.0, top_p = 0.95, top_k = 64`
"""

from transformers import TextStreamer
# 推理辅助函数
def do_gemma_4_inference(messages, max_new_tokens = 128):
    _ = model.generate(
        **tokenizer.apply_chat_template(
            messages,
            add_generation_prompt = True, # 生成时必须添加
            tokenize = True,
            return_dict = True,
            return_tensors = "pt",
        ).to("cuda"),
        max_new_tokens = max_new_tokens,
        use_cache=True,
        temperature = 1.0, top_p = 0.95, top_k = 64,
        streamer = TextStreamer(tokenizer, skip_prompt = True),
    )

"""# Gemma 4 能看图！

<img src="https://files.worldwildlife.org/wwfcmsprod/images/Sloth_Sitting_iStock_3_12_2014/story_full_width/8l7pbjmj29_iStock_000011145477Large_mini__1_.jpg" alt="Alt text" height="256">
"""

sloth_link = "https://files.worldwildlife.org/wwfcmsprod/images/Sloth_Sitting_iStock_3_12_2014/story_full_width/8l7pbjmj29_iStock_000011145477Large_mini__1_.jpg"

messages = [{
    "role" : "user",
    "content": [
        { "type": "image", "image" : sloth_link },
        { "type": "text",  "text" : "Which films does this animal feature in?" }
    ]
}]
# 你可能需要等待 1 分钟让 Unsloth 自动编译
do_gemma_4_inference(messages, max_new_tokens = 256)

"""让我们写一首关于树懒的诗！"""

messages = [{
    "role": "user",
    "content": [{ "type" : "text",
                  "text" : "Write a poem about sloths." }]
}]
do_gemma_4_inference(messages)

"""# 让我们微调 Gemma 4！

你目前可以通过选择来微调视觉和文本部分 —— 音频部分也可以微调 —— 我们正在努力使其也变为可选！

我们现在添加 LoRA 适配器，因此只需要更新少量参数！
"""

model = FastModel.get_peft_model(
    model,
    finetune_vision_layers     = False, # 如果仅文本，请关闭！
    finetune_language_layers   = True,  # 应当保持开启！
    finetune_attention_modules = True,  # 注意力模块对 GRPO 很有帮助
    finetune_mlp_modules       = True,  # 始终应当保持开启！

    r = 8,           # 越大 = 精度越高，但可能过拟合
    lora_alpha = 8,  # 建议 alpha至少等于 r
    lora_dropout = 0,
    bias = "none",
    random_state = 3407,
)

"""<a name="Data"></a>
### 数据准备
我们现在使用 `Gemma-4` 格式进行对话风格的微调。我们使用 ShareGPT 风格的 [Maxime Labonne 的 FineTome-100k](https://huggingface.co/datasets/mlabonne/FineTome-100k) 数据集。Gemma-4 渲染的多轮对话如下所示：

```
<bos><|turn>user
Hello<turn|>
<|turn>model
Hey there!<turn|>
```
我们使用 `get_chat_template` 函数来获取正确的聊天模板。我们支持 `zephyr, chatml, mistral, llama, alpaca, vicuna, vicuna_old, phi3, llama3, phi4, qwen2.5, gemma3, gemma-4` 等。
"""

from unsloth.chat_templates import get_chat_template
tokenizer = get_chat_template(
    tokenizer,
    chat_template = "gemma-4-thinking",
)

"""我们获取数据集的前 3000 行"""

from datasets import load_dataset
dataset = load_dataset("mlabonne/FineTome-100k", split = "train[:3000]")

"""我们现在使用 `standardize_data_formats` 尝试将数据集转换为微调所需的正确格式！"""

from unsloth.chat_templates import standardize_data_formats
dataset = standardize_data_formats(dataset)

"""让我们看看第 100 行是什么样的！"""

dataset[100]

"""我们现在必须将 `Gemma-4` 的聊天模板应用于对话，并将其保存到 `text`。我们使用 removeprefix(`'<bos>'`) 移除 `<bos>` token，因为我们正在进行微调。Processor 会在训练前添加此 token，且模型仅期望一个。"""

def formatting_prompts_func(examples):
   convos = examples["conversations"]
   texts = [tokenizer.apply_chat_template(convo, tokenize = False, add_generation_prompt = False).removeprefix('<bos>') for convo in convos]
   return { "text" : texts, }

dataset = dataset.map(formatting_prompts_func, batched = True)

"""看看聊天模板的效果！注意没有 `<bos>` token，因为处理器分词器会自动添加一个。"""

dataset[100]["text"]

"""<a name="Train"></a>
### 训练模型
现在让我们训练模型。为了加快速度，我们仅进行 60 个步骤，但你可以设置 `num_train_epochs=1` 进行完整的运行，并关闭 `max_steps=None`。
"""

from trl import SFTTrainer, SFTConfig
trainer = SFTTrainer(
    model = model,
    tokenizer = tokenizer,
    train_dataset = dataset,
    eval_dataset = None, # 可以设置评估！
    args = SFTConfig(
        dataset_text_field = "text",
        per_device_train_batch_size = 1,
        gradient_accumulation_steps = 4, # 使用梯度累积来模拟更大的 batch size！
        warmup_steps = 5,
        # num_train_epochs = 1, # 设置此项进行 1 次完整训练运行。
        max_steps = 60,
        learning_rate = 2e-4, # 长时间训练时降低至 2e-5
        logging_steps = 1,
        optim = "adamw_8bit",
        weight_decay = 0.001,
        lr_scheduler_type = "linear",
        seed = 3407,
        report_to = "none", # 使用 TrackIO/WandB 等
    ),
)

"""我们还使用 Unsloth 的 `train_on_completions` 方法，仅对助手（assistant）的输出进行训练，并忽略用户输入的损失。这有助于提高微调精度！"""

from unsloth.chat_templates import train_on_responses_only
trainer = train_on_responses_only(
    trainer,
    instruction_part = "<|turn>user\n",
    response_part = "<|turn>model\n",
)

"""让我们验证指令部分的遮蔽（masking）是否完成！再次打印第 100 行。注意样本中只有一个预期的 `<bos>`！"""

tokenizer.decode(trainer.train_dataset[100]["input_ids"])

"""现在打印遮蔽后的示例 —— 你应当只能看到答案部分："""

tokenizer.decode([tokenizer.pad_token_id if x == -100 else x for x in trainer.train_dataset[100]["labels"]]).replace(tokenizer.pad_token, " ")

"""# 让我们训练模型吧！

要恢复训练运行，请设置 `trainer.train(resume_from_checkpoint = True)`
"""

trainer_stats = trainer.train()
```

显示全部 178 行

如果显存溢出 (OOM)：

*     将 `per_device_train_batch_size` 降至 **1** 和/或减小 `max_seq_length`。 
*     保持 `use_`[`gradient_checkpointing`](https://unsloth.ai/docs/blog/500k-context-length-fine-tuning#unsloth-gradient-checkpointing-enhancements)`="unsloth"` 开启（旨在减少显存占用并扩展上下文长度）。 

**MoE (bf16 LoRA) 加载示例：**

复制
```
import os
import torch
from unsloth import FastModel

model, tokenizer = FastModel.from_pretrained(
    model_name = "unsloth/Gemma-4-26B-A4B-it",
    max_seq_length = 2048,
    load_in_4bit = False,     # 不建议对 MoE 使用 QLoRA，dense 31B 没问题
    load_in_16bit = True,     # bf16/16-bit LoRA
    full_finetuning = False,
)
```

加载完成后，你将连接 LoRA 适配器并按照上述 SFT 示例进行训练。

### [](https://unsloth.ai/docs/models/gemma-4/train#moe-fine-tuning-26b-a4b)

MoE 微调 (26B-A4B)

**26B-A4B** 模型是 Gemma 4 系列中速度与质量的折中点。由于它是一个 MoE 模型，每 token 仅激活部分参数，保守的微调方法如下：

*     使用 **LoRA** 而非全量微调 
*     如果显存允许，优先选择 **16-bit / bf16 LoRA** 
*     先从较短的上下文和较小的 rank 开始 
*     仅在流水线稳定后才扩大规模 

如果你的目标是最高质量且拥有更多显存，请改用 **31B**。

### [](https://unsloth.ai/docs/models/gemma-4/train#multimodal-fine-tuning-e2b-e4b)

多模态微调 (E2B / E4B)

由于 **E2B** 和 **E4B** 支持**图像**和**音频**，它们是多模态微调的主要 Gemma 4 变体。

*     使用 `FastVisionModel` 加载多模态模型 
*     首先保持 `finetune_vision_layers = False` 
*     仅微调语言、注意力和 MLP 层 
*     如果任务需要，稍后再启用视觉或音频层 

#### [](https://unsloth.ai/docs/models/gemma-4/train#gemma-4-multimodal-lora-example)

Gemma 4 多模态 LoRA 示例：

复制
```
from unsloth import FastVisionModel # LLM 使用 FastLanguageModel
import torch

model, processor = FastVisionModel.from_pretrained(
    "unsloth/gemma-4-26B-A4B-it",
    load_in_4bit = True, # 使用 4bit 以减少显存。16bit LoRA 请设为 False。
    use_gradient_checkpointing = "unsloth", # True 或 "unsloth" 用于长上下文
)

"""我们现在添加 LoRA 适配器进行参数高效微调，使我们能够仅高效地训练模型全部参数的 1%。

**[新]** 我们还支持仅微调视觉组件、仅微调语言组件，或两者兼而有之。此外，你可以选择微调注意力模块、MLP 层，或两者兼而有之！
"""

model = FastVisionModel.get_peft_model(
    model,
    finetune_vision_layers     = True, # 如果不微调视觉层，请设为 False
    finetune_language_layers   = True, # 如果不微调语言层，请设为 False
    finetune_attention_modules = True, # 如果不微调注意力层，请设为 False
    finetune_mlp_modules       = True, # 如果不微调 MLP 层，请设为 False

    r = 32,                           # 越大精度越高，但可能过拟合
    lora_alpha = 32,                  # 建议 alpha 至少等于 r
    lora_dropout = 0,
    bias = "none",
    random_state = 3407,
    use_rslora = False,               # 我们支持 Rank Stabilized LoRA
    loftq_config = None,               # 以及 LoftQ
    target_modules = "all-linear",    # 现在是可选的！如果需要可以指定列表
)

"""<a name="Data"></a>
### 数据准备
我们将使用手写数学公式的采样数据集。目标是将这些图像转换为计算机可读的格式 —— 专门指 LaTeX —— 以便进行渲染。这对于复杂的表达式特别有用。

你可以[在此](https://huggingface.co/datasets/unsloth/LaTeX_OCR)访问数据集。完整数据集在[此处](https://huggingface.co/datasets/linxy/LaTeX_OCR)。
"""

from datasets import load_dataset
dataset = load_dataset("unsloth/LaTeX_OCR", split = "train")

"""让我们概览一下数据集。我们将检查第二个图像及其对应的说明。"""

dataset

dataset[2]["image"]

dataset[2]["text"]

"""我们还可以直接在浏览器中渲染 LaTeX！"""

from IPython.display import display, Math, Latex

latex = dataset[3]["text"]
display(Math(latex))

"""要格式化数据集，所有视觉微调任务都应遵循此格式：

```python
[
    {
        "role": "user",
        "content": [
            {"type": "text", "text": instruction},
            {"type": "image", "image": sample["image"]},
        ],
    },
    {
        "role": "user",
        "content": [
            {"type": "text", "text": instruction},
            {"type": "image", "image": sample["image"]},
        ],
    },
]
```
"""

instruction = "Write the LaTeX representation for this image."

def convert_to_conversation(sample):
    conversation = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": instruction},
                {"type": "image", "image": sample["image"]},
            ],
        },
        {"role": "assistant", "content": [{"type": "text", "text": sample["text"]}]},
    ]
    return {"messages": conversation}
pass

"""让我们将数据集转换为用于微调的“正确”格式："""

converted_dataset = [convert_to_conversation(sample) for sample in dataset]

"""第一个示例现在结构如下："""

converted_dataset[0]

"""获取 Gemma 4 指令聊天模板并在我们的基础模型中使用它"""

from unsloth import get_chat_template

processor = get_chat_template(
    processor,
    "gemma-4-thinking"
)

"""在微调之前，让我们评估一下基础模型的性能。我们不期望有很强的结果，因为它以前没有遇到过这种聊天模板。"""

image = dataset[2]["image"]
instruction = "Write the LaTeX representation for this image."

messages = [
    {
        "role": "user",
        "content": [{"type": "image"}, {"type": "text", "text": instruction}],
    }
]
input_text = processor.apply_chat_template(messages, add_generation_prompt = True)
inputs = processor(
    image,
    input_text,
    add_special_tokens = False,
    return_tensors = "pt",
).to("cuda")

from transformers import TextStreamer

text_streamer = TextStreamer(processor, skip_prompt = True)
result = model.generate(**inputs, streamer = text_streamer, max_new_tokens = 128,
                        use_cache = True, temperature = 1.0, top_p = 0.95, top_k = 64)

"""你可以看到它非常糟糕！它完全不听指令。

<a name="Train"></a>
### 训练模型
现在让我们训练模型。为了加快速度，我们仅进行 60 个步骤，但你可以设置 `num_train_epochs=1` 进行完整的运行，并关闭 `max_steps=None`。我们也支持用于强化学习的 `DPOTrainer` 和 `GRPOTrainer`！！

我们使用新的 `UnslothVisionDataCollator`，它将有助于我们的视觉微调设置。
"""

from unsloth.trainer import UnslothVisionDataCollator
from trl import SFTTrainer, SFTConfig

trainer = SFTTrainer(
    model = model,
    train_dataset = converted_dataset,
    processing_class = processor.tokenizer,
    data_collator = UnslothVisionDataCollator(model, processor),
    args = SFTConfig(
        per_device_train_batch_size = 1,
        gradient_accumulation_steps = 4,
        max_grad_norm = 0.3,
        warmup_ratio = 0.03,
        max_steps = 60,
        # num_train_epochs = 2, # 完整训练运行请设置此项而非 max_steps
        learning_rate = 2e-4,
        logging_steps = 1,
        save_strategy = "steps",
        optim = "adamw_8bit",
        weight_decay = 0.001,
        lr_scheduler_type = "cosine",
        seed = 3407,
        output_dir = "outputs",
        report_to = "none", # 对应 Weights and Biases 或其他

        # 视觉微调必须设置以下项：
        remove_unused_columns = False,
        dataset_text_field = "",
        dataset_kwargs = {"skip_prepare_dataset": True},
        max_length = 2048,
    )
)

trainer_stats = trainer.train()
```

显示全部 179 行

#### [](https://unsloth.ai/docs/models/gemma-4/train#image-example-format)

图像示例格式

记住：对于 Gemma 4 多模态提示，请将图像置于文本指令**之前**。

复制
```
{
  "messages": [
    {
      "role": "user",
      "content": [
        {"type": "image", "image": "/path/to/image OR object"},
        {"type": "text", "text": "Extract all text from this receipt. Return line items, total, merchant, and date as JSON."}
      ]
    },
    {
      "role": "assistant",
      "content": [
        {"type": "text", "text": "{\"merchant\": \"Example Store\", \"total\": \"19.99\"}"}
      ]
    }
  ]
}
```

显示全部 17 行

#### [](https://unsloth.ai/docs/models/gemma-4/train#audio-example-format)

音频示例格式

音频仅适用于 **E2B / E4B**。保持剪辑简短且针对特定任务。

复制
```
{
  "messages": [
    {
      "role": "user",
      "content": [
        {"type": "audio", "audio": "/path/to/audio OR object"},
        {"type": "text", "text": "Transcribe the following speech segment in English into English text. Only output the transcription."}
      ]
    },
    {
      "role": "assistant",
      "content": [
        {"type": "text", "text": "Hello everyone and welcome back."}
      ]
    }
  ]
}
```

显示全部 17 行

### [](https://unsloth.ai/docs/models/gemma-4/train#saving-export-fine-tuned-model)

保存 / 导出微调模型

你可以查看我们针对 [Unsloth Studio](https://unsloth.ai/docs/new/studio/export)、[llama.cpp](https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-gguf)、[vLLM](https://unsloth.ai/docs/basics/inference-and-deployment/vllm-guide)、[llama-server](https://unsloth.ai/docs/basics/inference-and-deployment/llama-server-and-openai-endpoint)、[Ollama](https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-ollama) 或 [SGLang](https://unsloth.ai/docs/basics/inference-and-deployment/sglang-guide) 的特定推理/部署指南。

#### [](https://unsloth.ai/docs/models/gemma-4/train#save-to-gguf)

保存为 GGUF

Unsloth 支持直接保存为 GGUF：

复制
```
model.save_pretrained_gguf("directory", tokenizer, quantization_method = "q4_k_m")
model.save_pretrained_gguf("directory", tokenizer, quantization_method = "q8_0")
model.save_pretrained_gguf("directory", tokenizer, quantization_method = "f16")
```

或将 GGUF 推送到 Hugging Face：

复制
```
model.push_to_hub_gguf("hf_username/directory", tokenizer, quantization_method = "q4_k_m")
model.push_to_hub_gguf("hf_username/directory", tokenizer, quantization_method = "q8_0")
```

如果导出的模型在其他运行环境中的表现变差，Unsloth 指出了最常见的原因：**推理时使用了错误的聊天模板 / EOS token**（你必须使用训练时所用的相同聊天模板）。

更多详情请阅读我们的推理指南：

[🖥️ 推理与部署](https://unsloth.ai/docs/basics/inference-and-deployment)[GGUF & llama.cpp](https://unsloth.ai/docs/basics/inference-and-deployment/saving-to-gguf)

[模型导出](https://unsloth.ai/docs/new/studio/export)[vLLM](https://unsloth.ai/docs/basics/inference-and-deployment/vllm-guide)

### [](https://unsloth.ai/docs/models/gemma-4/train#gemma-4-data-best-practices)

Gemma 4 数据最佳实践

Gemma 4 有一些你需要记住的格式细节。

#### [](https://unsloth.ai/docs/models/gemma-4/train#id-1.-use-standard-chat-roles)

1. 使用标准聊天角色

Gemma 4 使用标准角色：

*     `system` 
*     `user` 
*     `assistant` 

这意味着你的 SFT 数据集应当以常规聊天格式编写，而非旧版的 Gemma 特定角色格式。

#### [](https://unsloth.ai/docs/models/gemma-4/train#id-2.-thinking-mode-is-explicit)

2. 思考模式是显式的

如果你想在 SFT 期间保留思考风格的行为：

*     保持格式一致 
*     决定你是想在**可见的思考块**上训练，还是仅在**最终答案**上训练 
*     **不要**在同一数据集中混合多种不兼容的思考格式 

对于大多数生产级助手，最简单的设置是仅针对**最终可见答案**进行微调。

#### [](https://unsloth.ai/docs/models/gemma-4/train#id-3.-multi-turn-rule)

3. 多轮规则

对于多轮对话，仅在对话历史中保留**最终可见答案**。**不要**将之前的思考块反馈回后续轮次中。

[上一篇 Gemma 4](https://unsloth.ai/docs/models/gemma-4)[下一篇 Qwen3.5](https://unsloth.ai/docs/models/qwen3.5)

最后更新于 4 小时前

是否有帮助？

![Image 13: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252FccLeknrOqRa0v4q9P4Qh%252Funsloth%2520graffitti%2520black%2520text.png%3Falt%3Dmedia%26token%3D34deab0c-35f7-462c-8298-e7d8e2771c89&width=320&dpr=3&quality=100&sign=459ab2c9&sv=2)![Image 14: Logo](https://unsloth.ai/docs/~gitbook/image?url=https%3A%2F%2F2815821428-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Forganizations%252FHpyELzcNe0topgVLGCZY%252Fsites%252Fsite_mXXTe%252Flogo%252FYTdTovjoRDMrxPhkNY58%252Funsloth%2520graffitti%2520white%2520text.png%3Falt%3Dmedia%26token%3Dde2da4bc-6773-4cae-827b-9ffc517867a0&width=320&dpr=3&quality=100&sign=9c8eccbc&sv=2)

#### 社区

*   [Reddit r/unsloth](https://www.reddit.com/r/unsloth/)
*   [Twitter (X)](http://twitter.com/UnslothAI)
*   [LinkedIn](https://www.linkedin.com/company/unsloth)

#### 资源

*   [教程](https://unsloth.ai/docs/models/tutorials)
*   [Docker](https://hub.docker.com/r/unsloth/unsloth)
*   [Hugging Face](https://huggingface.co/unsloth)

#### 公司

*   [Unsloth Studio](https://unsloth.ai/docs/new/studio)
*   [联系我们](https://www.linkedin.com/in/danielhanchen/)
*   [活动](https://lu.ma/unsloth)

[](https://x.com/UnslothAI)[](https://linkedin.com/company/unsloth)[](https://github.com/unslothai/unsloth)[](https://discord.com/invite/unsloth)[](https://bsky.app/profile/unsloth.ai)[](https://reddit.com/r/unsloth)

© Unsloth, 2026

本网站使用 cookie 来提供服务并分析流量。浏览本网站即表示你接受 [隐私政策](https://policies.gitbook.com/privacy/cookies)。

接受 拒绝
