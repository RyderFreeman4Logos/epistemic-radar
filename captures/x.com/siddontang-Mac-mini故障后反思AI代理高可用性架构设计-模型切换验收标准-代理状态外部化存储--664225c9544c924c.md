# Summary

作者因办公室Mac mini故障导致AI助手Hermes中断，引发对AI代理高可用性的思考。文章指出模型切换需关注验收标准而非推理一致性；代理状态需外部化存储以实现工作连续性；检查点恢复需区分保存与继续执行；还需解决动作幂等性、死机器回归及任务上下文变化等问题。作者提出RPO/RTO概念，主张让推理保持概率性而承诺保持可靠性，确保工作安全推进而非单纯维持代理存活。

Source: https://x.com/siddontang/status/2097499768968851775?s=12


---

# @siddontang
**siddontang**

Source: https://x.com/siddontang/status/2097499768968851775?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @siddontang (siddontang)

- ID: `2097499768968851775`
- URL: https://x.com/siddontang/status/2097499768968851775

[推文 2097499768968851775 正文](../_tweets/75/2097499768968851775--dc29f9593e6f445d9b11172923282c4349cc981cc9b28fda1864740976913c33.md) <!-- radar-tweet lf -->
