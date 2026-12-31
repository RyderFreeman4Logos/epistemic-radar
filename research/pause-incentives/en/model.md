# How much safety does unilateral exit buy?

[Overview](../README.md) · [中文](../zh/model.md) · [Original Lean model](../lean/PauseIncentives.lean)

**Leaving alone, agreeing to a coordinated pause and backing a proposal that might fail are three different decisions.** A person can welcome mutual restraint while declining both unilateral exit and an isolated public commitment.

## Ten laboratories share one future

Suppose continued racing carries a 90% chance of catastrophe. Exactly one team wins in each surviving world. Equal chances give each of ten teams a 1% unconditional probability of a safe win and a 9% probability of surviving a rival’s victory. Let victory, defeat and disaster be worth 100, −100 and −110. All values here are illustrative.

| Situation for one team | Expected utility |
| --- | ---: |
| Everyone races | −107 |
| This team alone exits and risk falls from 90% to 89% | −108.9 |
| This team signs alone, racing resumes and signing costs 1 | −108 |
| All sign and comply, a pause is worth −90 and signing costs 1 | −91 |

Exiting alone loses 1.9. Mutual signing gains 16 for everyone. A lone signature loses 1. Under unanimity both universal refusal and universal signing are strict Nash equilibria of the signing game. [Integrated proof](../lean/PauseIncentives.lean#L1089)

<details>
<summary>1 · Does any chance of victory justify the gamble?</summary>

Let $L$ be the utility of certain defeat, $W$ victory and $D$ disaster. Assume $D\le L<W$. If racing offers victory with probability $p$ and otherwise brings disaster, it beats certain defeat exactly when

$$
p>\frac{L-D}{W-D}.
$$

**Every positive chance suffices if and only if $L=D$.** Calling two outcomes unacceptable still permits ranking one far below the other. For the utilities above the cutoff is $1/21$. If defeat is worse than disaster the ordering assumption fails.

Now allow survival under a rival. Let $d$ be all-race risk, $r$ the risk if this team alone exits and $c$ the extra cost of racing. Safe victory probability $p$ is unconditional, with $p+d\le1$. Exit leaves a rival victory or disaster.

$$
U_{\rm race}-U_{\rm exit}=p(W-L)-(d-r)(L-D)-c.
$$

If exit has no effect on risk and racing costs nothing extra, any positive chance of winning favors continuing when winning beats losing, however bad disaster is. Holding own victory probability fixed, raising both risk forecasts equally leaves the margin unchanged. If the exit forecast rises more and $L>D$, a warning can even strengthen the incentive to race.

[Floor theorem](../lean/PauseIncentives.lean#L78) · [Gain identity](../lean/PauseIncentives.lean#L129) · [Same behavior under conflicting preferences](../lean/PauseIncentives.lean#L184)

</details>

<details>
<summary>2 · Are there enough winning worlds to go around?</summary>

Under a common forecast, safe victory probabilities sum to $1-d$. Allow heterogeneous utilities, exit risks and costs, with victory preferred to defeat for each actor. Define the nonnegative part of each team’s break-even probability as

$$
m_i=\max\left(0,\frac{(d-r_i)(L_i-D_i)+c_i}{W_i-L_i}\right).
$$

- Some allocation lets everyone weakly prefer racing exactly when $\sum_i m_i\le1-d$.
- For $d<1$, some allocation makes every preference strict exactly when $\sum_i m_i<1-d$. Splitting the remaining probability equally on top of the lower bounds supplies a witness.
- For $d=1$, all victory probabilities are zero. Strict preference for all requires and suffices that every unclipped cutoff be negative.

| Risk after one exit | Each needs | All ten need | With 10% available |
| ---: | ---: | ---: | --- |
| 0% | 4.5% | 45% | Even weak preference for all is impossible |
| 70% | 1% | 10% | Unique allocation, everyone indifferent |
| 89% | 0.05% | 0.5% | Strict preference for all is possible |

This tests whether a proposed explanation is jointly feasible. Known victory probabilities still need individual checks. Disagreement, multiple winners or a separate mutual-pause outcome after exit would change the model.

[Strict feasibility](../lean/PauseIncentives.lean#L365) · [Three cases](../lean/PauseIncentives.lean#L419)

</details>

<details>
<summary>3 · Why might even unanimous signatures be insufficient?</summary>

Let $q$ be the probability of securing the other required signatures, $e$ the conditional probability of compliance, $B$ the benefit of an honored pact, $H$ the loss if breached and $c$ the signing cost. Nonactivation restores racing with no extra credit. Signing is strictly attractive exactly when

$$
q[e(B+H)-H]>c.
$$

For $B+H>0$, $c\ge0$ and $e\le(H+c)/(B+H)$, even certain activation falls short. Study compliance and the consequences of a breach. Recruiting more signers alone cannot solve this problem.

[Compliance cutoff](../lean/PauseIncentives.lean#L1007) · [When recruitment falls short](../lean/PauseIncentives.lean#L1014)

</details>

<details>
<summary>4 · How can every pure equilibrium pass while a mixed equilibrium fails half the time?</summary>

Three people vote simultaneously. Two votes suffice. Passage benefits everyone by 7, support costs 5, and supporters receive 6 extra upon failure.

| Other yes votes | Vote yes | Decline | Gain from yes |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 0 | +1 |
| 1 | 2 | 0 | +2 |
| 2 | 2 | 7 | −5 |

If both opponents independently flip fair coins, the rows have probabilities one quarter, one half and one quarter. Both fixed choices earn $7/4$ in expectation. A fair coin is a best response too. When all three use that strategy, four of eight possible outcomes fail. This supplies a counterexample to a guarantee, with no estimate of real failure rates.

[Political incentives](politics.md) · [Mixed equilibrium proof](../lean/PauseIncentives.lean#L953)

</details>

[Next · How could these hypotheses be tested?](tests.md)
