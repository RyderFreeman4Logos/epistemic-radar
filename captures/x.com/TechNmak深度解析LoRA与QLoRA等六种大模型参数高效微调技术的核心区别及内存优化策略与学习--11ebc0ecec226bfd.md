# Summary

本文系统解析了六种大模型参数高效微调技术：LoRA通过低秩矩阵减少训练参数；LoRA-FA冻结A矩阵以降低激活内存；QLoRA将基座模型量化为4位以节省显存；VeRA共享随机低秩基础并学习缩放向量进一步压缩适配器；Delta-LoRA允许预训练权重随低秩变化而更新；LoRA+则为A和B设置不同学习率优化训练。文章强调这些方法并非简单变体，而是分别针对参数数量、激活内存、基座模型存储及优化策略进行针

Source: https://x.com/technmak/status/2101614143447200124?s=12


---

# @techNmak
**Tech with Mak**

Source: https://x.com/technmak/status/2101614143447200124?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @techNmak (Tech with Mak)

- ID: `2101614143447200124`
- URL: https://x.com/techNmak/status/2101614143447200124

[推文 2101614143447200124 正文](../_tweets/24/2101614143447200124--1e12e83235dce1aac162e31854854e4bf57af36a096eecdadd685ce09467ee02.md) <!-- radar-tweet lf -->
