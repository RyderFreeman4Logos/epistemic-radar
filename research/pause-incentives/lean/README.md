# Reproduce the Lean proofs

[Overview](../README.md) · [中文导读](../zh/politics.md) · [English introduction](../en/politics.md) · [Verification log](verification.log)

This project studies how individually defensible choices can sustain collective danger. Its motivating question comes from [Ryder Freeman's discussion](https://x.com/wuzhige4pixel/status/2138745843843006654). The examples are hypothetical. The text and all code comments are in English.

The [original PDF](../Note-v1.pdf) covers the 73 results in [the standalone model](PauseIncentives.lean). [PoliticalSupport.lean](PoliticalSupport.lean) imports it and adds seven results about the political incentives to advocate. The current total of 80 includes helper theorems. Lean 4.37.1 is pinned in the project. No Mathlib or third-party Lean package is required.

## Run the proofs

With Lean and Lake available on your PATH, open a terminal in this directory. If using elan, the pinned toolchain may need an initial download.

```sh
lean -DwarningAsError=true PauseIncentives.lean
lake build
lake env lean -DwarningAsError=true PoliticalSupport.lean
lake env lean Explore.lean
lake env lean Audit.lean
lake env leanchecker --verbose PauseIncentives PoliticalSupport
```

For a clean build, dependency check, fresh kernel replay and negative control, use Python 3.9 or later. The script needs only the Python standard library and the Lean toolchain. It works on temporary copies of the proof, never editing the original.

```sh
python3 verify.py --fresh
```

Omit `--fresh` for a shorter run that replays each module against its imports. The full run replays PoliticalSupport and its entire import chain, including PauseIncentives, from an empty environment. The included **verification.log** records a full run on the delivered source. [Explore.lean](Explore.lean) supplies editable examples and additional checks, also run by the script. Its evaluations illustrate the model. The proofs do not depend on these evaluations.

The audit covers 80 named public theorems, counting helper results. The only allowed logical dependencies are `propext`, `Classical.choice` and `Quot.sound`. Each theorem's dependencies are reported individually. The negative control replaces one claim of 1/2 by 1/3 and requires Lean to reject the modified proof. Kernel replay uses the same Lean kernel, so it cannot certify the kernel itself.

## Read the formal statements

| Research question | Start at |
| --- | --- |
| Can higher odds of passage weaken advocacy? | [PoliticalSupport.passage_example](PoliticalSupport.lean#L73) |
| What would make advocacy attractive under every forecast? | [PoliticalSupport.robust_support_iff](PoliticalSupport.lean#L42) |
| Can success credit alone dislodge universal silence? | [PoliticalSupport.silence_nash_iff](PoliticalSupport.lean#L97) |
| What suffices for unanimous support as the unique pure equilibrium? | [PoliticalSupport.unique_support](PoliticalSupport.lean#L132) |
| When is any positive chance worth taking? | `Pause.any_chance_iff`, `Pause.only_acceptable_route` |
| What if a rival wins after one actor exits? | `Pause.gain_identity`, `Pause.race_iff` |
| Can a warning leave behavior unchanged or favor racing? | `Pause.common_shift`, `Pause.exit_risk_rises_more` |
| Does racing identify a preference for power over survival? | `Pause.observational_equivalence` |
| Are private incentives consistent with a single forecast? | `Pause.weak_feasibility`, `Pause.strict_feasibility`, `Pause.boundary_unique`, `Pause.zero_survival` |
| How do binding offers change the game? | `Assurance.direct_dilemma`, `Assurance.free_pact`, `Assurance.pact_unique_iff` |
| When is collecting signatures insufficient? | `Pause.enforcement_cutoff`, `Pause.recruitment_insufficient` |
| Can everyone prefer passage and still decline to help? | `Quorum.success_exists`, `Quorum.refusal_strict` |
| When do all pure equilibria pass? | `Quorum.implementation_iff`, `Pause.ten_mechanism` |
| Can there still be failure under randomization? | `Mixed.mixed_failure` |
| Do the examples use coherent victory probabilities? | `Pause.ten_cases`, `Pause.ten_story` |
| How can private and social incentives diverge? | `Externality.conflict_iff`, `Externality.no_spillover`, `Pause.welfare_iff` |

## Four applications and their limits

| Actor | Concrete comparison | What would discriminate between explanations? |
| --- | --- | --- |
| Frontier laboratory | Continue development, exit unilaterally, or sign a reciprocal pact | Hold the forecast under continued racing fixed. Vary the danger remaining after exit, the probability of compliance and the payoff if others win. |
| Legislator | Champion a proposal or stay silent | Elicit the probability that this action changes the outcome, separately from the probability of passage. Vary costs of unsuccessful public support. A real legislature also has committees, bargaining and repeated elections. |
| Investor | Hold shares or actively oppose a policy | Separate exposure to losses from causal influence over policy. The spillover model requires additional expected harm attributable to a particular action. |
| Pause advocate | Pursue one pause design or a feasible alternative | Elicit effects on catastrophic risk, authoritarian entrenchment, foregone treatments, livelihoods and innovation. State the ethical weights and avoid counting the same loss twice. |

A comparison can be symmetric in form and highly asymmetric in magnitude. No finding here establishes that these groups have equal motives, responsibilities or expected harms.

## Domain restrictions

* All payoffs are cardinal expected-utility inputs over exact rationals. A verbal classification of two outcomes as unacceptable gives no numerical distance between them. Lexicographic preferences require a different model.
* The inequality lemmas also hold as algebra over rationals. For probability interpretations, enter values in [0,1] and require own win probability plus catastrophe probability at most one. `Pause.Allocation`, `Pause.Assumptions` and `Pause.valid_marginals` make these conditions precise for the shared forecast.
* `StrictPossible` asks whether **some** allocation of safe victories makes everyone strictly favor racing over unilateral exit. An allocation known from outside the model still needs the individual test. Rival victory is the only noncatastrophic exit outcome. Alternative safe futures or multiple winners change the constraint.
* The two-party pact assigns a net signature return in either outcome. The baseline quorum game grants a fallback benefit only on failure. PoliticalSupport adds a separate success credit, and its three-case forecast assumes a public stand cannot itself reverse a victory into defeat. The models share an intuition but have different payoff tables. The failure benefit need not be monetary. Its credibility, financing and effects on outsiders are open questions.
* In the quorum game a “seed” is a person whose fallback benefit strictly exceeds the cost of support. It describes an incentive type. It implies no ordering of moves. Success in all pure equilibria does not establish equilibrium selection, trust, enforcement, dynamic convergence or optimality.
* The welfare benchmark assumes an explicitly chosen common scale. Private benefits, additional harms to others and the evaluator's loss weights must be justified outside Lean.

[Primary sources](../sources.md), [behavioral tests](../en/tests.md) and [the model](../en/model.md) appear alongside these proofs. No empirical participant data were collected.
