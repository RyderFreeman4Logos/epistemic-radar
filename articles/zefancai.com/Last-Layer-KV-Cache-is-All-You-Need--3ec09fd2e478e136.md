# Last Layer KV Cache is All You Need

<https://zefancai.com/blog/lastkv/>

摘要 · 网站简介或正文摘录

> AI 行业正投入数十亿美元对抗一堵被我们缩小了 10 倍的显存墙。更早的块只留最后一层 KV 供所有层共享：LastKV-Qwen4-Preview 用不到 0.1% 预训练算力将全局 KV 缩小 10 倍（保留 &gt;95% 全 KV 效果，单卡 H100 256K 并发智能体 6 → 32、吞吐 2.5×），LastKV-H3 视频并发 38×，LastKV-NVS 3D 场景并发 26×——代码与四个开源权重现已全部发布。

提及这篇文章的推文 · [2138430551761805314](https://x.com/i/status/2138430551761805314)

归档文件 SHA-256 `462d65499dff2e9918198706cd21db9ed4e08af1c9b452ff51eb5f360ec33e6d`
