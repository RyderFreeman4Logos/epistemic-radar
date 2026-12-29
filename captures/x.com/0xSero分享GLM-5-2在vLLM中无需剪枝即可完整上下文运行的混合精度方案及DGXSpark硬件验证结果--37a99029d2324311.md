# Summary

0xSero分享了一项技术突破：成功在vLLM中以完整上下文运行GLM-5.2模型，无需剪枝。该方案采用混合精度策略，前32个专家使用NVFP4，其余使用FP3，注意力机制使用MXP8，路由器和嵌入层使用BF16，并应用Intel自动校准。该配置在两台DGX Spark（配备四张RTX Pro 6000显卡）上验证成功。此成果归功于社区贡献，模型权重已发布于Hugging Face。

Source: https://x.com/0xsero/status/2074259466158059799?s=12


---

# @0xSero
**0xSero**

Source: https://x.com/0xsero/status/2074259466158059799?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @0xSero (0xSero)

- ID: `2074259466158059799`
- URL: https://x.com/0xSero/status/2074259466158059799

[推文 2074259466158059799 正文](../_tweets/99/2074259466158059799--bcab009ce959c86a5fe15dee1e6414a9fd210ed9fa1eb9049a14d48966a6b0cc.md) <!-- radar-tweet lf -->
