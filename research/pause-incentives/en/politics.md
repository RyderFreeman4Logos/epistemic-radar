# Who will speak first?

[Overview](../README.md) · [中文](../zh/politics.md) · [Political incentives in Lean](../lean/PoliticalSupport.lean)

**A useful first test for a pause campaign is whether an official would still champion the proposal in a round they expected to lose.**

Imagine a frontier AI pause that needs several public sponsors. Every legislator prefers a world where it passes and the parties comply. Each knows that a lone public signature would attract opposition without passing the proposal. Nobody signs. This is a Nash equilibrium with no pause. Given everyone else’s choice, no one gains by switching alone.

## Three things a public mandate could change

A pause movement could try to build genuine public demand that is visible, durable and important enough to affect votes. The following are proposals to test.

| Aim | Intervention to test | Evidence of progress |
| --- | --- | --- |
| Make coordination credible | Publish a proposal with a defined scope, duration, verification terms and review date. Invite simultaneous conditional commitments across political divides. | Participants revise their forecasts of others joining if they join. Signed commitments follow. |
| Make success politically valuable | Document who wrote workable terms, secured implementation commitments and insisted on review. | Voters recognize substantive contributions and maintain support after hearing the costs. |
| Make a lost vote worth the effort | After defeat, keep a public record of early sponsors’ work, objections and revisions. | Voters still credit serious early advocacy when told this round will fail. |

A petition measures signatures. A representative survey can also ask whether the issue would change someone’s vote and what costs they accept in jobs, innovation and civil liberties. Losing support for misleading voters or promoting bad terms should remain possible.

## A counterintuitive example

An official values passage at 10 and pays 1 to advocate publicly. Assume advocacy cannot defeat a bill that would otherwise pass. Set extra credit after failure to zero. These are illustrative beliefs and utilities.

| Case | Passes anyway | Pivotal | Passage with support | Credit on success | Gain over silence |
| --- | ---: | ---: | ---: | ---: | ---: |
| Close contest | 20% | 30% | 50% | 0 | +2 |
| Likely victory | 85% | 5% | 90% | 0 | −0.5 |
| Voters credit advocates | 85% | 5% | 90% | 1 | +0.4 |

Moving closer to victory can make free riding more attractive. Credit for advocacy can reverse that result even when passage odds stay fixed. [Checked example](../lean/PoliticalSupport.lean#L73)

<details>
<summary>Derivation and three distinct equilibrium questions</summary>

Partition the official’s beliefs into probability $a$ of passage anyway, $p$ of being pivotal and $f$ of failure even with support. The probabilities sum to one. All enjoy policy benefit $B$ on passage. Advocacy costs $C$. Supporters alone earn extra political credit $S$ on success or $F$ on failure, in the same person's utility units.

$$
\Delta U=pB+(a+p)S+fF-C.
$$

- **One official.** Public support strictly beats silence for every such forecast if and only if $S>C$, $B+S>C$ and $F>C$. Check the three extreme forecasts. [Proof](../lean/PoliticalSupport.lean#L42)
- **Breaking universal silence.** In a simultaneous vote requiring at least two supporters, universal silence is a Nash equilibrium exactly when $F_i\le C_i$ for everyone. One person with $F_i>C_i$ eliminates that particular equilibrium. A handful of signatures can still fall short. [Proof](../lean/PoliticalSupport.lean#L97)
- **Eliminating every failed pure equilibrium.** In the baseline without success credit, suppose $2\le k\le n$ and $0<C_i<B_i$ for everyone. Every pure equilibrium passes if and only if at least $k-1$ actors have $F_i>C_i$. In the extended game with success credit, satisfying all three strict margins for every person suffices for unanimous support to be the unique pure equilibrium. Passage also requires an attainable threshold. [Baseline](../lean/PauseIncentives.lean#L862) · [Extension](../lean/PoliticalSupport.lean#L132)

</details>

In real legislatures a signature can reveal information and change what committees, parties and voters do next. The game assumes simultaneous moves. Passing a bill, activating an agreement, securing compliance and reducing danger each require separate evidence.

[Ryder’s position](grail.md) · [Why a proposal can still fail](model.md) · [Research design](tests.md)
