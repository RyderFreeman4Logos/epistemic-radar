# Summary

本文确立本地LLM推理最低可行基线：4位权重+8位KV缓存量化。此方案保留94-99%的BF16质量，适合70B模型在单卡运行。低于4位权重或8位KV缓存会导致质量显著下降，仅适用于特定硬件或研究。INT4在推理、数学和代码任务中损失明显。FP8是更优选择，但需新硬件。REAP修剪仅适用于MoE模型。用户应根据硬件和任务需求选择量化级别。

Source: https://x.com/mayhem4markets/status/2074872546692940059?s=12


---

# @Mayhem4Markets
**Markets & Mayhem**

Source: https://x.com/mayhem4markets/status/2074872546692940059?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Mayhem4Markets (Markets & Mayhem)

- ID: `2074872546692940059`
- URL: https://x.com/Mayhem4Markets/status/2074872546692940059

[推文 2074872546692940059 正文](../_tweets/59/2074872546692940059--b1883eaa2594f84bc78717d719a674581b788ba9eb7d65362b83c933f815da06.md) <!-- radar-tweet lf -->
