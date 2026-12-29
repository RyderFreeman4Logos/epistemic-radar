# Summary

Ash Hart开发了MCDMA驱动，实现Mac Studio与两台DGX Spark通过RDMA高速互联。他利用Metal和CUDA共享缓冲区进行双向数据传输，旨在让Spark处理提示词预处理，Studio负责令牌生成。该方案可将三台设备内存合并至512GB，运行约400GB的大模型。文章详述了硬件配置、延迟测试及25项后续实验计划，包括KV缓存迁移、推测解码及流水线并行，目标是优化本地推理性能

Source: https://x.com/miaai_lab/status/2099736524384268406?s=12


---

# @MiaAI_lab
**Mia**

Source: https://x.com/miaai_lab/status/2099736524384268406?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @MiaAI_lab (Mia)

- ID: `2099736524384268406`
- URL: https://x.com/MiaAI_lab/status/2099736524384268406

[推文 2099736524384268406 正文](../_tweets/06/2099736524384268406--a92fd2235a9c1cb54b1d437937dc365a5b2ab06756afbb114c84a42c6a980030.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @ashxhart/2099632365916021102**
>
> #### Q1 @ashxhart (Ash Hart)
>
> - ID: `2099632365916021102`
> - URL: https://x.com/ashxhart/status/2099632365916021102
>
> [推文 2099632365916021102 正文](../_tweets/02/2099632365916021102--eb1486479b6ce21ab8695d5f74742495b46744d2655753d0556fe7b4c13b9085.md) <!-- radar-tweet lf -->
>
