# qwen3_5 cuda: opt-in split prompt attention for chunks of at most 64 rows over fp8 caches (TF_QWEN_PROMPT_SPLITK, default off) by jojomondag · Pull Re

<https://github.com/ashhart/TensorFold/pull/5507>

摘要 · 网站简介或正文摘录

> What this changes On Qwen3.8-27B with --kv-cache fp8, a prompt chunk of 1 to 64 rows runs hpattn8(_whole)_kernel&lt;256, 8, 2, 2&gt; as one block a head pair, which leaves most SMs idle when a turn...

提及这篇文章的推文 · [2127105255636664562](https://x.com/i/status/2127105255636664562)

归档文件 SHA-256 `7b61e721d5cc5f56ff0ae4a15425d6af34591f7a2f106dc35db6bd4921991aa7`
