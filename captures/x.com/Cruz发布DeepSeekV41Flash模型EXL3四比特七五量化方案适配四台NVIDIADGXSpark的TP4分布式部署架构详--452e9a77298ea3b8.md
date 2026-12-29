# Summary

Cruz宣布完成DeepSeek-V4.1-Flash的EXL3量化，目标为4台DGX Spark的TP4部署。模型采用552B MoE骨干与196B稀疏记忆，总权重约422GiB。方案将189GiB条件记忆表存于NVMe，每块Spark承载约58GiB权重以优化统一内存利用。转换耗时18小时，目前为初步配方，待实际集群验证吞吐量、缓存余量及质量表现。作者感谢社区支持，计划推进TP2版本并邀请开发

Source: https://x.com/vic305/status/2098415001975632115?s=12


---

# @ViC305
**Cruz**

Source: https://x.com/vic305/status/2098415001975632115?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @ViC305 (Cruz)

- ID: `2098415001975632115`
- URL: https://x.com/ViC305/status/2098415001975632115

[推文 2098415001975632115 正文](../_tweets/15/2098415001975632115--0507a5d5d5e700a43eebc1bda698c16e2f834293b48a91b3f2e0a4c62550f3f0.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @deepseek_ai/2097930608790167907**
>
> #### Q1 @deepseek_ai (DeepSeek)
>
> - ID: `2097930608790167907`
> - URL: https://x.com/deepseek_ai/status/2097930608790167907
>
> [推文 2097930608790167907 正文](../_tweets/07/2097930608790167907--29862ddede82446048c3fb2ef23298ff4d4297f5eb46b4c1131b7bf033581973.md) <!-- radar-tweet lf -->
>
