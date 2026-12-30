# @LotusDecoder
**LotusDecoder**

Source: https://x.com/lotusdecoder/status/2091666991350534211?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @LotusDecoder (LotusDecoder)

- ID: `2091666991350534211`
- URL: https://x.com/LotusDecoder/status/2091666991350534211

按厂商api价格估算本地推理硬件价格

沿用原文「本地综合 Token 成本约为 API 的三分之一」这一逻辑，DGX Spark 双机的服务型合理价格约为 5.6 万至 6.3 万元。

当前 NVIDIA 双机套装价为 $9,449（两台加连接线），国内渠道参考约 3.4 万元/台，即 6.8 万元/套。这已经贴近乐观估值上限。NVIDIA Marketplace、本地价格记录

计算口径

0731 是 checkpoint 版本，API 调用仍使用 deepseek-v4-flash。当前每百万 Token 价格如下：DeepSeek 官方价格页

项目空闲高峰24×7 时间加权

缓存命中输入¥0.05¥0.10¥0.0604
缓存未命中输入¥1.50¥3.00¥1.8125
输出¥4.50¥9.00¥5.4375

假设 Agent 工作负载输入/输出为 4:1、输入缓存命中率 80%，则每百万输出 Token 对应的 API 等价成本为：

P_eq = 5.4375 + 4 × (80% × 0.0604 + 20% × 1.8125)
     = ¥7.0808 / 百万输出 Token

估值公式：

双机价格 = 3年 ×（年 API 等价成本 ÷ 3 - 年电费）
年产出   = 31.536 × aggregate tok/s × 利用率（百万 Token）

电费按双机 280W、¥0.617/kWh 估算，约 ¥1,513/年。

使用场景吞吐利用率双机估值

个人单流55 tok/s100%¥0.77 万
普通小型服务150 tok/s50%¥1.22 万
较稳健服务264 tok/s70%¥3.67 万
优化 C6 serving340 tok/s80%¥5.62 万
乐观 C16 serving380 tok/s80%¥6.33 万

双机运行 0731 已有 NVIDIA 官方支持；社区短上下文、高并发实测达到 340–380 aggregate tok/s。NVIDIA 双机部署文档、MiaAI-Lab C6 测试、C16 测试

我的判断

6–7 万元并非完全脱离 Token 经济学，但它预支了「高并发、短上下文、持续接近满载、三年稳定运行」的全部价值。国内约 6.8 万元的价格要满足三分之一标准，需要：

340 tok/s 时利用率约 96%

380 tok/s 时利用率约 86%

而同一套测试在 8K/32K Prompt 下，C6 aggregate 仅约 73/28 tok/s。因此：

做持续推理服务：合理价格约 5.5–6.5 万元。

个人本地 Agent：纯 Token 经济价值大约只有 1–2 万元。

买到 6.8 万元时，主要价值必须来自隐私、离线、模型控制权和本地常驻，而不能只靠节省 DeepSeek API 费用。
