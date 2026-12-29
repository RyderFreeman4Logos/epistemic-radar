# Summary

本文详解GLM5.2量化模型Abliterated技术：针对INT4/INT8混合MoE架构，通过仅编辑第65-77层o_proj、λ=3.0实现32/32硬拒绝对话绕过，C1约30tok/s@128K。指出λ≥5会导致质量崩塌，并列出常见错误：跳过一键安装脚本、下载错误权重、未运行验证脚本等。提供GitHub仓库与HuggingFace链接，强调必须执行oneshot_install_weigh

Source: https://x.com/u1tra_instinct/status/2076396865138905105?s=12


---

# @u1tra_instinct
**keys 🧪**

Source: https://x.com/u1tra_instinct/status/2076396865138905105?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @u1tra_instinct (keys 🧪)

- ID: `2076396865138905105`
- URL: https://x.com/u1tra_instinct/status/2076396865138905105

[推文 2076396865138905105 正文](../_tweets/05/2076396865138905105--6b0bf8c67574cd707dea80d6ec851db76bff46dffd07879a47b45a13eadc9e94.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/10): @u1tra_instinct/2076396114832425175**
>
> #### Q1 @u1tra_instinct (keys 🧪)
>
> - ID: `2076396114832425175`
> - URL: https://x.com/u1tra_instinct/status/2076396114832425175
>
> [推文 2076396114832425175 正文](../_tweets/75/2076396114832425175--1ce4a597161474a216d5bfc9f0156eaa27ae3fb60844d70dfab898aaec72c705.md) <!-- radar-tweet lf -->
>
