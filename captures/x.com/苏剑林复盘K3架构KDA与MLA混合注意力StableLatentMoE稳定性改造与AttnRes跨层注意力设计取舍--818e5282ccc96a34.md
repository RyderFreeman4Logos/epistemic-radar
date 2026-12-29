# Summary

本文转述苏剑林对K3架构的复盘。K3采用KDA线性注意力与MLA混合架构，结合Stable LatentMoE和AttnRes。核心观点：MLA在固定成本和KV Cache下仍近乎最优；LatentMoE通过SiTU-GLU和RMS Norm解决训练不稳定；KDA提供位置信息使MLA可去RoPE。苏剑林认为大模型架构无免费升级，K3是在效果、成本与稳定性间的务实取舍。

Source: https://x.com/ai_whisper_x/status/2084624661955170474?s=12


---

# @AI_Whisper_X
**AI Dance**

Source: https://x.com/ai_whisper_x/status/2084624661955170474?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @AI_Whisper_X (AI Dance)

- ID: `2084624661955170474`
- URL: https://x.com/AI_Whisper_X/status/2084624661955170474

[推文 2084624661955170474 正文](../_tweets/74/2084624661955170474--fb83d157c70af42c32f455344f013b231e09c32981d82bcc51e71897f82f3827.md) <!-- radar-tweet lf -->
