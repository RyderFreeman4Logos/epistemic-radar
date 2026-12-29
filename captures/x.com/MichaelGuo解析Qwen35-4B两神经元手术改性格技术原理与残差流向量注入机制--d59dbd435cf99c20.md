# Summary

本文详解Qwen3.5-4B模型中通过微调两个神经元（L14 N8949和L13 N7956）改变模型性格的技术原理。作者Michael Guo解释了如何利用PyTorch hook在down_proj层修改中间激活值，相当于向残差流添加固定向量，从而在不改变权重的前提下让模型变得“邪恶”。文章深入剖析了MLP结构、矩阵乘法及神经元概念，展示了如何精确控制模型输出倾向，并复现了该操作对模型回答风格

Source: https://x.com/Michaelzsguo/status/2114422364666732903


---

# @Michaelzsguo
**Michael Guo**

Source: https://x.com/Michaelzsguo/status/2114422364666732903

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @_lyraaaa_ (lyra)

- ID: `2113833330429083662`
- URL: https://x.com/_lyraaaa_/status/2113833330429083662

[推文 2113833330429083662 正文](../_tweets/62/2113833330429083662--34900cf6918f56a1dde7e166f09362354f70628f5518b25d944f22fc438f0916.md) <!-- radar-tweet lf -->

---

### T2 @Michaelzsguo (Michael Guo)

- ID: `2114422364666732903`
- URL: https://x.com/Michaelzsguo/status/2114422364666732903

[推文 2114422364666732903 正文](../_tweets/03/2114422364666732903--b33efb7e0f14e9a21645cc914a86d6804abf893f5c3b90316b29f69650a49be2.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @Michaelzsguo/2114422155882455095**
>
> #### Q1 @Michaelzsguo (Michael Guo)
>
> - ID: `2114422155882455095`
> - URL: https://x.com/Michaelzsguo/status/2114422155882455095
>
> [推文 2114422155882455095 正文](../_tweets/95/2114422155882455095--1765494b02a7fffac4a1ceb16dbe14ec007daec907f5fcff3c60208937694589.md) <!-- radar-tweet lf -->
>
