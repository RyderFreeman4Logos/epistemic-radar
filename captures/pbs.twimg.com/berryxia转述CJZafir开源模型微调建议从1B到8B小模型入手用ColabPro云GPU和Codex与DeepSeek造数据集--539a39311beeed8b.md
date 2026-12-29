# Summary

博主berryxia转述CJ Zafir关于开源模型微调的建议：建议从1B至8B小模型入手，使用Google Colab Pro云GPU，用Codex 5.5规划、DeepSeek v4 Pro生成数据集，以Unsloth的instruct模型为底座，花一天掌握SFT、RL、LoRA、量化及本地推理引擎等知识。未来趋势是5B至15B专家模型，微调技能价值高，企业愿付5万美元以上定制模型，普通人可借

Source: https://pbs.twimg.com/media/HIEyYMcaEAAlRnz.jpg?name=orig


---

# @berryxia
**Berryxia.AI** | Mon May 11 23:19:23 +0000 2026

刚刷到CJ Zafir 发了一条关于 fine-tuning 小模型的帖子，看下来觉得这波建议特别实在。  

他直接说，如果你也喜欢玩开源模型 fine-tuning，那先听听这些：  

从 1B、2B、4B、8B 这些小模型开始练手，别一上来就冲 27B 以上。

云 GPU 用 Google Colab Pro 就够了，A100 80GB 一小时才 0.6 美元左右，小模型完全够用。  

数据集自己造，用 Codex 5.5 先规划，再配 DeepSeek v4 Pro 生成每一行数据。  

底座模型推荐 Unsloth 的 instruct 版本，Hugging Face 上直接拉，fine-tuning 笔记也用他们的做参考，直接丢给 Codex 让它帮你改成你想要的配置。  

他建议花一天时间把这些东西过一遍：SFT、RL 训练（GRPO、DPO、PPO 这些）、LoRA / QLoRA、量化类型、本地推理引擎（llama.cpp）、KV cache 和 prompt cache。  

他说就直接上手吧，Claude、Codex、ChatGPT 都能给你设计第一步的完整计划。  

最后他还提到，未来技术会越来越往 5B 到 15B 的 Expert Language Models 走，并非一味堆通用大模型，所以 fine-tuning 这门手艺现在学特别值。

很多公司愿意花 5 万美元以上，让你帮他们用自家数据训个性化模型。  

整条帖子的意思就是：fine-tuning 其实谁都能入门，调模型、测模型、用模型，慢慢就能把这变成一份靠谱的事业。  

感兴趣的可以看看，还挺有意思。

![image](https://pbs.twimg.com/media/HIEyYMcaEAAlRnz.jpg?name=orig)

> **@cjzafir**: If you love fine-tuning open-source models (like me), then listen.

> Start with 1B, 2B, 4B, and 8B models. (Don't start with a 27B model or bigger at first.)

> Use WebGPU providers. I use Google Colab Pro for any model smaller than 9B. A single A100 80GB costs around $0.60/hr, which is cheap. Enough for small models.

> Don’t buy GPUs unless you fine-tune 7 to 10 models. You'll understand the nitty-gritty in the process.

> Use Codex 5.5 × DeepSeek v4 Pro to create datasets. Codex to plan, DeepSeek v4 Pro to generate rows.

> Use Unsloth's instruct models as a base from Hugging Face. Yes, there are others too, but Unsloth also provides fast fine-tuning notebooks.

> Use Unsloth's fine-tuning notebooks as a reference. Paste them into Codex, and Codex will write a custom notebook with the configs you need.

> Spend 1 day learning about:
- SFT (supervised fine-tuning)
- RL training (GRPO, DPO, PPO, etc.)
- LoRA / QLoRA training
- Quantization and types
- Local inference engines (llama.cpp)
- KV cache and prompt cache

> Just get started. Claude, Codex, and ChatGPT can design a step-by-step plan for how you can fine-tune your first AI model.

Future tech is moving toward small 5B to 15B ELMs (Expert Language Models) rather than general 1T LLMs.

So fine-tuning is an important skill that anyone can acquire today.

Tune models, test them, use them. Then fine-tune for companies and make a career out of it. (Companies pay $50k+ to fine-tune models on their data so they can get personalized AI models.)

Shoot your questions below. I'll be sharing in-depth raw findings about this topic in the coming days.