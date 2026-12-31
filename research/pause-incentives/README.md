# Why race when everyone prefers a pause?

**暂停派要研究怎样让「谁都不先支持，竞赛照旧」不再是纳什均衡。** 假如暂停需要许多人一起行动，谁先站出来谁付代价，连一致希望暂停的人也可能一起沉默。

一种值得检验的办法是让真实、广泛的民意公开可见，让议员相信暂停有机会通过、对手有理由履约、推动成功有政治回报。最容易忽略的是另一种回报。**这次没通过，选民下次还会不会感谢那个最早站出来的人？**

**The strategic aim is to make continued racing unstable even when everyone expects everyone else to stay silent.** Broad, visible public demand can make passage credible and give officials a reason to champion a pause. In a threshold vote, credit for victory alone can leave unanimous silence intact. How much support survives a lost vote?

| 阅读深度 · Time | 中文 | English |
| --- | --- | --- |
| 2 min | [从民意到第一张赞成票](zh/politics.md) | [Who will speak first?](en/politics.md) |
| 1 min | [Ryder 的观点 · 圣杯、至尊魔戒与神国大门](zh/grail.md) | [Ryder’s views on the Grail, the One Ring and the gates of godhood](en/grail.md) |
| 6 min | [底线、单方退出与十家实验室](zh/model.md) | [Utility floors, unilateral exit and ten labs](en/model.md) |
| 5 min | [怎样推翻这些解释](zh/tests.md) | [Experiments that could distinguish the explanations](en/tests.md) |
| Technical | [证明索引与复现](lean/README.md) | [Lean 4 proofs and verification](lean/README.md) |

<details>
<summary>一个反例 · A counterexample</summary>

若三人中有两人支持即可通过，完全可以安排出这样一组激励：所有纯策略纳什均衡都通过，同时每人各自抛一枚公平硬币也是均衡，提案仍有一半概率落空。

In a three-person vote requiring two supporters, all pure equilibria can pass while independent fair coins also form an equilibrium. Four of eight outcomes fail. [Check the proof](lean/PauseIncentives.lean#L953).

</details>

[Original thread](https://x.com/wuzhige4pixel/status/2138745843843006654) · [Sources and distinctions](sources.md) · [Original English note, v1 PDF](Note-v1.pdf)

仅《圣杯、至尊魔戒与神国大门》一文整理了 Ryder Freeman 的个人观点。其余各篇为研究分析。

The Grail essay summarizes Ryder Freeman’s views. The other pages present separate analysis. The models prove conditional results. The numbers are illustrative. The proposed experiments have no reported results. The PDF predates the [political support extension](lean/PoliticalSupport.lean).
