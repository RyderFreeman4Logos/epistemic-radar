# Summary

作者通过296次ptxas汇编测试，揭示NVIDIA Blackwell架构并非简单的数据中心与消费级之分，而是分为tcgen05（B200/B300/Thor）和warp-block-scale（RTX50系/Spark）两大指令集阵营。测试发现Spark与5090指令集高度一致，而Thor虽属数据中心芯片却缺乏部分特性。文章提供了针对各阵营的PTX指令支持情况及内核开发守卫建议。

Source: https://x.com/jetha/status/2073209650196226392?s=12


---

# @jetha
**Jetha Chan**

Source: https://x.com/jetha/status/2073209650196226392?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @jetha (Jetha Chan)

- ID: `2073209650196226392`
- URL: https://x.com/jetha/status/2073209650196226392

[推文 2073209650196226392 正文](../_tweets/92/2073209650196226392--739481fa1cb139f91d7881a16515286c6454169fc61e07e910a539b49372cf6f.md) <!-- radar-tweet lf -->
