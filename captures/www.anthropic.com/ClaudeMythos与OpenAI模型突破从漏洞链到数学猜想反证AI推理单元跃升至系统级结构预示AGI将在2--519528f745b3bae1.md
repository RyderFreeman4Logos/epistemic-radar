# Summary

文章指出，Anthropic的Claude Mythos与OpenAI内部模型分别实现了漏洞链式利用与数学猜想反证，标志着AI推理单元从局部片段跃升至系统级结构。作者认为这是模型规模、数据质量、强化学习、上下文与长程推演共同作用的结果，预示AI将能自主组合复杂知识，AGI有望在2030年前实现。

Source: https://www.anthropic.com/glasswing


---

# @scaling01
**Lisan al Gaib** | Sun May 24 20:21:22 +0000 2026

Two Events Worth Taking Seriously

- April 7, 2026: Anthropic announces Project Glasswing and Claude Mythos Preview, an unreleased frontier model whose cyber capabilities are strong enough that Anthropic restricts access to partners rather than releasing it generally. (https://www.anthropic.com/glasswing)

- May 20, 2026: OpenAI announces that an internal general-purpose reasoning model has disproved a long-standing conjecture by Paul Erdős in the planar unit-distance problem, first posed in 1946.
(https://openai.com/index/model-disproves-discrete-geometry-conjecture)

These two events look unrelated. They are not.
Both suggest that frontier models are becoming reliable at a higher level of abstraction. That is the threshold I mean: the reliable unit of reasoning moved upward.

For example, the rough abstraction stack for language looks like this:

> tokens -> words -> phrases -> sentences -> paragraphs -> documents -> bodies of knowledge

A model that cannot track words and syntax cannot reliably build sentences. A model that cannot track how sentences relate to each other cannot reliably build arguments. Writing an article like this is not just predicting the next sentence. It requires preserving a thesis, choosing examples, connecting them, and making each part serve the larger structure.

My claim is that this upward movement naturally falls out of scaling next-token prediction. As models get larger, train on better data, and use more inference compute, the reliable unit they can operate on gets bigger.

Mythos and OpenAI’s internal model look like examples of this transition. They are not just operating on individual vulnerabilities or individual lemmas anymore. They can preserve those pieces, understand what role they play, and systematically compose them into exploit chains or mathematical proofs.

 

## Claude Mythos Preview

Claude Mythos Preview is Anthropic's latest proprietary model. It is currently the smartest and likely the largest model on the planet, extremely competent at coding, and outscores OpenAI's latest model GPT-5.5 in most benchmarks.

The headline result is its cyber capability. Mythos performed so well on offensive security evaluations that Anthropic did not release the model on April 7th, making it available only for defensive purposes to critical infrastructure companies.

 

But the most important thing about Mythos is not that it can find individual vulnerabilities. Earlier models could already do some of that. ExploitBench and other evaluations had already shown prior models discovering isolated vulnerabilities.

What sets Mythos apart is that it appears able to move up one layer: from finding individual bugs to chaining multiple vulnerabilities into working exploit paths that enable arbitrary code execution (ACE), which is the worst-case scenario where an attacker gets full control of the system.
No other model could find such an exploit.

 

Anthropic describes the capability directly:

> “Mythos Preview could both turn vulnerabilities into exploit primitives, and combine those primitives together into complete end-to-end attack chains.”

This is why Mythos matters. They no longer consider only the vulnerability directly in front of them. They consider how it fits together with everything else, how a read primitive enables information leakage, how leakage unlocks a larger exploit path, how each step creates the necessary conditions for the next. Mythos has a more holistic view of the attack surface.

 

## GPT-5.5+

OpenAI hasn't clarified what exact model they used for disproving the Erdős conjecture for the unit-distance problem. They described it as an internal general-purpose model, likely a successor to GPT-5.5, which is why I'll call it GPT-5.5+ from here on.

The Erdős conjecture, posed in 1946, concerns how many pairs of points at exactly unit distance apart can exist among n points in the plane. The conjecture proposed a specific upper bound. For 80 years, mathematicians chipped away at it from different angles without settling it.

The OpenAI result is the more scientific version of the same pattern that Mythos demonstrates.

This becomes clear when you read the published reasoning summaries from the proof search. The model systematically tried different approaches. No single existing approach worked on its own, but each attempt gave the model information about why the construction failed. In the end, it composed a solution that connected multiple approaches from different mathematical subfields.

OpenAI describes the result this way:

> “The proof brings unexpected, sophisticated ideas from algebraic number theory to bear on an elementary geometric question.”

> "The unexpected connection between algebraic number theory and discrete geometry revealed by the solution is part of what makes the result notable. It does not simply settle a specific conjecture, but may provide mathematicians with a bridge to begin exploring further related problems"

The structural parallel to Mythos is direct. In cybersecurity, the model chains vulnerabilities into exploits. In mathematics, it chains lemmas and techniques from separate fields into a proof.

In both cases, previous models could handle some of the individual pieces: finding isolated vulnerabilities, applying known proof techniques, or solving narrower problems. What they lacked was reliable composition across a wide enough search space to reach the final result.

It's worth noting that Mythos appears to be a much larger scale-up over the previous Anthropic frontier than GPT-5.5+ is over the previous OpenAI frontier. Its pricing is five times higher than Opus 4.6, while GPT-5.5 is twice as expensive as GPT-5.4.

The finding that none of the previous models could find comparable ACE exploit chains on ExploitBench, but previous frontier models were able to find solutions to simpler Erdős problems is not surprising.

What looks like a discontinuity in capability is, in my view, the visible effect of a discontinuous jump in effective scale: parameters, data, inference compute, context, and RL all moving together.

 

## What Enabled These Breakthroughs?

My first draft framed this as an emergent capability: models suddenly became compositional. I think that was the wrong framing.

LLMs have always been compositional. Even weak models compose tokens into words and words into phrases. What changed is the scale of the objects they can compose reliably.

This does not require a mysterious new mechanism. It is what you should expect when four things improve at once:

 

1. Scale
The most basic driver is model scale. For a fixed architecture family, more parameters, data, and compute tend to reduce next-token prediction loss.

Early loss reductions can come from relatively shallow structure: words, syntax, common phrases, simple facts, and grammar. But those gains saturate. To keep improving, the model has to explain more of the hidden structure behind the text: causality, dependencies, abstractions, plans, and relationships between distant concepts.

In that sense, scaling naturally pushes models toward higher-level representations. Larger models have more room for granular knowledge, reusable features, and integration between concepts. They can represent more of the problem before spending any explicit reasoning tokens, which is also why we see increased token-efficiency.

Both Mythos and GPT-5.5+ are clearly much larger than previous frontier coding or math models.

 

2. Data
The second driver is data quality. More tokens help, but the kind of tokens matters. Coding, math, and agentic interaction data are especially valuable because they teach long-range structure.

OpenAI and Anthropic have been gathering massive amounts of this kind of data with the recent demand for Codex and Claude Code.

Code teaches exact dependency. A change in one file can break another file ten steps away. A small bug can become a read primitive, which enables leakage, which enables a larger exploit path.

Math teaches abstraction and transformation. A problem can be rewritten, embedded in a different framework, reduced to a known structure, or attacked through an unexpected bridge.

Agentic, multi-turn data teaches delayed consequence. A tool call changes state. That state changes the next option. An early choice may only matter much later.

This is the kind of data that trains the model to care about how A affects B, how B affects C, and how the useful part may be the long-range consequence rather than the local move.

 

3. Reasoning Algorithms
The third driver is better reinforcement learning (RL) and better use of test-time compute.

Early reasoning models could spend more tokens, but they often spent them badly. They repeated themselves, explored obvious paths, and kept pushing lines of thought after the useful signal had gone.

Better RL improves the policy for using reasoning tokens. It teaches the model when to branch, verify, retrieve a missing fact, abandon a path, or compress several local moves into one higher-level step.

That is what the OpenAI proof traces suggest. The model tries an approach, identifies why it fails, keeps the useful constraint, and redirects. The important thing is not just more thinking. It is more systematic search.

 

4. Context and Rollouts
The fourth driver is that models can now see and act over longer spans.

Long context changes the size of the object being reasoned over. A short-context model can work on a prompt, a function, or a small proof. A long-context model can hold a codebase, a paper, a sequence of tool outputs, or a long proof attempt.

Longer rollouts change the time horizon. They let the model try something, observe the result, preserve partial progress, and continue even when the value of a step is not visible immediately.

This is essential for higher-level composition. An exploit chain is not visible inside one bug. A proof strategy is not visible inside one lemma. You need enough context to see the parts and enough rollout length to discover why their interaction matters.

 

## How They Work Together

Scale gives the model richer representations, more knowledge, more computational depth, and better integration between facts. That matters because a larger model does not need to construct every useful concept token by token during a rollout. More of the structure is already internal. If the model has a usable internal representation of an exploit primitive, a proof strategy, or a software interface, it can reason over that object directly instead of spending many steps rebuilding it from lower-level pieces.

Data determines which high-level structures become natural to represent. Coding, math, and agentic interaction data are valuable because they are full of long-range dependencies: a local code change breaks a distant module, a proof transformation only matters after a later reframing, a tool call changes the state for the next ten steps. This data teaches the model what kinds of objects are worth preserving and reusing.

RL then teaches the model how to use those objects. It improves the policy for search: when to branch, when to verify, when to abandon a path, when to retrieve missing information, and when to compress several local moves into one higher-level move. Better RL is much more useful when the base model already has rich objects to search over.

Context and rollouts provide the workspace. Long context lets the model see larger objects: a codebase, a paper, a proof attempt, a sequence of tool outputs. Longer rollouts give it time to act on those objects, test a path, preserve partial progress, and redirect. But long context without scale is just a large pile of tokens. Long rollouts without good RL are just more room to wander.

This is why the interaction is multiplicative. Scale makes shorter rollouts more powerful because more work happens inside the model. Better data makes scale useful by filling the model with the right long-range structures. RL makes test-time compute productive instead of noisy. Context gives the search something large enough to operate on. Rollouts let the model discover consequences that are not visible locally.

If any one piece is weak, the whole capability bottlenecks. A huge model with poor data has representations of the wrong things. A model with good data but short context cannot see the system it is supposed to reason over. A model with long context but weak search cannot decide which parts matter. A model with long rollouts but weak representations wastes time reconstructing concepts that should already be internal.

This is why I do not think Mythos is best understood as a sudden discontinuity. It looks more like a threshold crossing caused by several curves lining up at once. The model is doing the same broad thing language models have always done, but the objects it can reliably hold and reuse got larger: from tokens and phrases, to functions and lemmas, to exploit primitives, proof strategies, and system-level plans.

It also explains why this could not simply have been done in 2023 by "adding reasoning." The models were smaller, the coding and agentic data was weaker, the RL was less mature, the contexts were shorter, and the rollouts were less disciplined. Only now do all of these conditions exist at once.

The larger trend is abstraction. As compute grows, models keep finding loss reductions by learning structure at higher levels. Once the low-level patterns are mostly absorbed, the remaining gains come from modeling the relationships between larger objects.

This is the same pattern I was pointing at in earlier posts from Dec. 2024 about abstraction layers stacking. (https://x.com/scaling01/status/1863429617010532577)

Meta's "Large Concept Models" were interesting for the same reason.
(https://x.com/scaling01/status/1867579240931115327)
They pointed at concept-level rather than token-level computation. Even if that exact approach is not the main path, the direction is right: more capable systems increasingly think in bigger units.

 

## How It Affects the Future

I do not think this pattern of higher-level composition is specific to cybersecurity or mathematics. Those are just the domains where it showed up first, because they have the right ingredients: lots of data and clear feedback loops.

Any field where progress requires searching across a wide space of ideas and composing distant pieces into something useful should eventually see the same pattern.

The obvious candidates are theoretical physics, drug discovery, molecular biology, materials science, legal analysis, finance, regulatory work, and large-scale software engineering.

Programming is probably the nearest-term case. Models are already extremely good at writing, debugging, and refactoring code. The remaining hard part is architecture and taste: understanding how local decisions propagate through large systems over many steps, and choosing structures that remain simple as the system grows.

A few weeks ago, I thought architecture would mainly be solved by brute-force horizon length (https://x.com/scaling01/status/2052952357567168524). My guess was that once RL reached month- to year-long software trajectories, models would become superhuman coders because architecture is fundamentally a long-time-horizon skill.

I still think long-horizon RL matters, but Mythos updates that view. Mythos does not have month-long or year-long rollouts. It seems to get some of the same effect through a large jump in effective scale, and through the way that scale interacts with better representations, better search, better context use, and more efficient rollouts.

That means code architecture may be solved earlier than a pure "wait for one-year rollouts" story would imply.

If a model can reason about how small vulnerabilities compose into exploit chains, it should also become much better at reasoning about how small design decisions compose into software systems.

The more uncertain question is whether LLMs can produce ideas on the level of calculus, general relativity, or quantum mechanics. I am still unsure about that. But most research does not require inventing an entirely new scientific paradigm. It requires finding the right representation, connecting existing tools, ruling out failed paths, and composing known ideas in a new way.

That is exactly where this new capability seems strongest.

 

## Automated Research

The OpenAI math result already demonstrates several parts of the research loop chained together in one process. An internal general-purpose reasoning model attacked a long-standing Erdős problem in discrete geometry, produced a counterexample to the conjecture, and connected an elementary geometric question to sophisticated tools from algebraic number theory.

That is the important part. The model did not just answer a question. It searched, failed, preserved useful constraints, reframed the problem, and connected distant ideas into a result. That is a primitive version of automated research.

Andrej Karpathy joining Anthropic points in the same direction. He joined Anthropic to accelerate pretraining research using Claude. The direction is not just "AI helps with coding" or "AI helps with math." It is AI systems helping improve the process that builds the next AI systems.

This is before factoring in the next major scale-up, which I expect around 2028/2029. If the argument in this article is right, that scale-up does not just make models better at the same tasks. It moves the reliable unit of reasoning upward again.

That is why I think AI is still underestimated. Mythos and the Erdős result are impressive individually, but what they represent together is more important: AI crossed a threshold. Frontier models are becoming able to turn local pieces into larger structures that no individual piece contains.

My take is that this capability will generalize to other domains, because it seems to fall naturally out of scaling: larger models, better data, better RL, longer context, and longer rollouts all push in the same direction.

If that is right, AGI is increasingly an engineering problem: not a missing paradigm shift, but a matter of scaling systems until they can compose reliably across more domains, longer horizons, and higher levels of abstraction.

I now expect AGI before 2030.
