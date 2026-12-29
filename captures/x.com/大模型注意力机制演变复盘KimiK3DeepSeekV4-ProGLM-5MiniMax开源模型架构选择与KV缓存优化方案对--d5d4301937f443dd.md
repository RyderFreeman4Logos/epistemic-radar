# Summary

本文复盘大模型注意力机制演变及开源模型选择。详解KV缓存瓶颈，对比压缩、线性、稀疏三种解法。介绍Kimi K3、DeepSeek V4-Pro、GLM-5、MiniMax等模型的具体架构：Kimi用KDA+MLA混合；DeepSeek弃MLA改共享KV加块压缩；GLM-5用压缩+全层动态稀疏并公开否决线性数据；MiniMax经历线性、完整注意力、块稀疏的路线切换。指出稀疏与压缩派占多数，线性派靠完

Source: https://x.com/ai_whisper_x/status/2082842006951490044?s=12


---

# @AI_Whisper_X
**AI Dance**

Source: https://x.com/ai_whisper_x/status/2082842006951490044?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @AI_Whisper_X (AI Dance)

- ID: `2082842006951490044`
- URL: https://x.com/AI_Whisper_X/status/2082842006951490044

[推文 2082842006951490044 正文](../_tweets/44/2082842006951490044--46329e511171ed44459dd8b9db2d88f9be10728d7263a9a9a56e30e9d526424d.md) <!-- radar-tweet lf -->
