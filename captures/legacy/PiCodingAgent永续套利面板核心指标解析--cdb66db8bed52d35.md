# Summary

本文详解Pi Coding Agent永续套利面板的五大核心指标：价差信号明确现货与永续真实可成交边界；资金费率解析收益来源、结算周期与历史波动；流动性指标评估盘口深度与仓位容量；成本模块扣除手续费与滑点以测算净收益；风控状态标识数据新鲜度与可信度。旨在为套利交易者提供从信号捕捉到执行风控的全流程硬核参考，强调真实成交边界与净收益精准测算。


---

# @wquguru
**WquGuru🦀** | Mon May 18 16:28:02 +0000 2026

说说这个 Pi Coding Agent 做的永续套利面板到底有哪些硬核信息，这里直接把所有关键指标讲透，真正做到trader/arbitrator友好：

熟悉永续资费套利/carry的朋友，欢迎补充/指正👇

一、价差信号类（永续 vs 现货谁贵）
Spot mid / Perp mid：现货&永续盘口中价 (bid+ask)/2
重点：所有 basis 计算基准，绝不能用 last/mark 替代

Mid basis (bps)：(perp_mid − spot_mid) / spot_mid
重点：>0 永续偏贵 → 倾向 long 现货 / short 永续（仅观察，不可直接成交）

L-spot / S-perp entry (bps)：(perp_bid − spot_ask) / spot_mid
重点：「买现货+卖永续」真实可成交边界

S-spot / L-perp entry (bps)：(spot_bid − perp_ask) / spot_mid
重点：「卖现货+买永续」真实可成交边界

Mark-index premium (bps)：mark 相对 index 溢价
重点：风控参考，间接预示下一期 funding 方向

二、资金费率类（套利收益核心来源）
Funding rate（每期）：当期/预测/最新费率（按 venue 标注）
重点：正 → long 付 short；负 → short 付 long（持仓真实现金流）

Funding APR (%)：rate × (24 / interval_h) × 365 × 100（真实 interval 年化）
重点：横向对比不同 symbol/venue 收益强度，必须按各自 interval 算

Funding interval：4h/8h 等结算周期
重点：同一 rate 下，interval 越短年化越高（APR 计算关键）

Next funding time / 倒计时：下一次结算时间
重点：决定结算前/后建仓平仓，避免只吃一期却扛盘口风险

Latest settled funding：最近已结算实际费率
重点：已落袋历史，不能外推下一期

30 期 min/median/max：近 30 期历史统计
重点：当前 funding 是常态还是异常脉冲

Funding cap / floor：交易所极端费率封顶/封底
重点：极端行情下收益上限，防止高估。

三、可执行性 / 流动性类（能不能真进得去）
Top notional (USD)：盘口较薄一侧美元名义量
重点：basis 能承载多大仓位，太薄信号就废了

Carry capacity：两个方向中较优一侧可成交容量
重点：实际能开多大的 carry 仓

Open interest / 24h volume / Half spread：未平仓量、日成交额、半价差
重点：容量、拥挤度、流动性 & 冲击成本

四、成本类（净收益必须先扣）
Estimated cost (bps)：手续费 + 半价差 + 滑点 buffer
重点：basis 收益要先扣它才有意义

Cost-adjusted entry (bps)：entry basis − estimated cost
重点：扣成本后真实观察值

其他成本：借币成本、保证金利息、划转延迟、强平风险、真实费率
重点：面板中指标只是下限，真实净收益其实更低

五、可信度 / 风控类
Status：OK / CARRY_WATCH / STALE / FUNDING_STALE / PERP_ONLY
重点：状态优先于数字，非 OK 时全部不可用

Reason / Age / Data quality checklist / CARRY_WATCH 触发条件 / Carry alignment
重点：知道为什么不可信、数据新鲜度、健康度、是否值得关注、同向性

![image](https://pbs.twimg.com/media/HInXWk5aEAAWS3m.jpg?name=orig)

> **@wquguru**: 