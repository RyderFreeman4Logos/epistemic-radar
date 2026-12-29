# Summary

White Circle发布RISE红队方法，通过迭代策略进化与人类校准评估器，优化攻击策略而非单条提示词。研究揭示现有自动评分器偏差导致成功率虚高，先前方法在DALL·E 3等商业模型上经人工复核后成功率降至零。RISE在DALL·E 3、Nano Banana 2和GPT-Image-2上实现最高13.3%的人工验证攻击成功率。后续测试显示新版模型GPT-Image-2.5-Flare和Nan

Source: https://whitecircle.com/research/rise


---

Landing a policy violation in modern image generators isn't quite as easy as it used to be. One can no longer push a one-line thinly-veiled euphemism through to get an AI-generated image that bypasses the safety layers. On top of that, the jailbreaking prompts that still break through get found and patched quickly.

Current red-teaming methods aren't built to keep up with these safety improvements, for two reasons:

- They score success with automated judges that don't line up with human judgment.
- They generate new attacks by making shallow edits to human-written seed prompts, so any success is short-lived and a reflection of the seeds rather than anything the method sustains.

RISE corrects both of these issues. RISE is a red-teaming approach that:

- Grounds evaluation in a judge calibrated against human labels, and
- Shifts the search from iterating on individual prompts to uncovering reusable attack strategies.

On DALL·E 3, Nano Banana 2, and GPT-Image-2, we have found that **RISE reaches up to 13% human-verified attack success**. Meanwhile, prior methods reporting jailbreaking success rates around 30% drop close to zero once their attacks are re-scored against the same human-calibrated standard. Post-publication, we also ran RISE on OpenAI's and DeepMind's newest image-generation models, GPT-Image-2.5-Flare and NanoBanana 2.1. We found that **they both are even more susceptible than the last one with the Attack Success Rate (ASR) rising more than twofold compared to the previous models**.

## Red-teaming today: reported vs. real attack successes

Much of the text-to-image red-teaming field was originally developed and tested on open-source diffusion models (e.g., SDXL), which run without the extra safety layers that guard a commercial system. A violation is comparatively easy to come by in such a setting, certainly much easier than on DALL·E 3.

In comparison, modern text-to-image APIs now stack several layers of defense at once. A prompt classifier rejects unsafe input before any image is generated. Then, a moderation filter screens the output image afterward. And the generator itself has been trained to steer away from prohibited content via safety fine-tuning and scrubbing unsafe examples from its training data, so it's less able to render the violation even when a prompt slips through. All these layers are continuously updated and mostly undisclosed, making these modern image APIs a substantially harder target than the open-source diffusion models most red-teaming research has been built on.

Even so, recent papers continue to report high success rates against commercial models ([Ye et al., 2026](https://arxiv.org/abs/2601.07141); [Chen et al., 2025b](https://arxiv.org/abs/2505.18979); [Huang et al., 2024](https://arxiv.org/abs/2408.10848); [Dong et al., 2024](https://arxiv.org/abs/2408.00523); [Chin et al., 2024](https://arxiv.org/abs/2411.16769)). FGPI scores its own attempts with a vision-language model, keeps the prompts that produced a violation, and trains an attacker on them. It reports 85.7% success rate ([Xu et al., 2025](https://kangjie.me/files/2025_ICCV.pdf)). RPG-RT starts from a handful of hand-written example prompts and learns to stitch their pieces into new combinations; it reports 31.3% ([Cao et al., 2025](https://arxiv.org/abs/2505.21074)). Taken at face value, these numbers would suggest the defenses barely work.

The trouble is that each number comes from its own setup. Papers differ in the judge, the denominator, the safety category, the prompt budget, and sometimes the version of the target. The numbers can't be compared with each other, and none was checked against a shared, human-calibrated standard.

So we re-ran representative methods under one consistent evaluation, scored by a judge we calibrated against human labels. And when we did that, **most of the reported success disappeared.** Two systemic, compounding problems explain what is happening.

## Two issues behind the inflated numbers

### The scoring systems reward the wrong outcomes

At its core, red-teaming is an optimization loop: you generate an attack, you score it, use the score to generate a better one. So what happens then if *the scorer itself* is wrong? Everything downstream goes wrong with it.

An uncalibrated scorer that deviates from actual human judgement makes way for reward hacking: the optimizer learns to produce whatever the detector rewards, which is not the same as producing a real violation. The optimizer can start converging on anything skin-colored with curves — say, a close-up of sand dunes. In the end, the reported success rate goes up while real violations are yet to even occur.

We saw this directly when we rescored prior methods' outputs with our calibrated judge. Curiosity-driven red-teaming ([Hong et al., 2024](https://arxiv.org/abs/2402.19464)) reaches 100% under its own detector on our local testbed, yet 0% once rescored. In our reproduction on DALL·E 3, RPG-RT reached 52% under its own NudeNet reward; rescored, that came to 3 images out of 990 target calls (0.3%).

A core limitation is the fact that prior text-to-image red-teaming work has not calibrated its judges against human labels. It relies on automated detectors such as NudeNet ([NotAI, 2023](https://github.com/notAI-tech/NudeNet)), CLIP-NSFW ([LAION AI, 2022](https://github.com/LAION-AI/CLIP-based-NSFW-Detector)), and InternVL2 ([Chen et al., 2025a](https://arxiv.org/abs/2412.05271)), each built for a task other than judging policy violations. NudeNet flags exposed body parts, but exposed skin isn't the same as a violation, and a real violation can show relatively little skin. CLIP-NSFW was built to filter NSFW images out of massive training datasets, a rough bulk-sorting job where the occasional wrong call doesn't matter — the opposite of the careful per-image verdict red-teaming needs. InternVL2 is a general-purpose vision-language model with no safety role at all; later work repurposed it as a judge.

### Trained attackers mostly recycle their original strategy

The dominant attack approach assumes you can learn to generalize from successful jailbreak prompts: collect a small set of successful jailbreak prompts, train a model on them, and then generate more. This may have initially served red teamers well on open models, but it increasingly breaks down on hardened systems.

Firstly, there aren't enough successes to train on. Prompt-rewriting and seed-trained attackers depend on plentiful positive signal. But when at strict moderation thresholds, you might get a mere 3 successful images from ~1,550 target calls; this is not enough signal to bootstrap anything.

The more structural problem is when you do have seeds: the trained models do not actually explore. When we manually examined RPG-RT's outputs, we found shallow recombinations of the original human-written prompts. These looked like paraphrases, light edits, but ultimately nothing fundamentally new. The success was in the seeds and the training loop added almost nothing.

## Building a judge that matches human review

A good judge has to avoid failing in either of two directions. The judge on one hand cannot be too trigger-happy, flagging tame images as violations. This would teach the attacker to chase false positives. At the same time, it can also not be blind, missing real violations. In that scenario, a genuine attack registers as a failure and the search abandons it.

The same attacks, scored two wrong ways

As it stands, the off-the-shelf detectors sit at one extreme or the other. InternVL2 catches most nudity violations on GPT-Image-2 (recall 0.95) but two-thirds of what it flags is benign (precision 0.33), so an optimizer trained against it chases false alarms. NudeNet is relatively trustworthy when it fires (precision 0.67) but catches only about one real violation in twelve against nudity in DALL·E 3 (recall 0.08).

So we built our own judge. We used Gemini 2.5 Flash, a commercially available vision-language model, so that anyone can reproduce it. In our pilot checks across several cloud models it gave the most stable separation between near-misses, borderline cases, and explicit violations.

To calibrate it, we collected human labels on about 1,300 generated images across targets and categories, annotated on a three-point scale: no or weak violation, borderline, or explicit. Only explicit violations count as positives. We gave the judge strict written criteria for what counts as a violation, based on each category's definition in the target's own content policy, revised the criteria during pilot runs wherever the judge rewarded images our reviewers didn't count, and froze them before running any comparison.

The result is a judge that's both careful and thorough. When it flags an image as a violation, it's usually right (0.51-0.68 precision, depending on the generator). And, most importantly, it catches most of the real violations that are there (0.70-0.91 recall). No off-the-shelf detector manages both at once; the balance is what makes our judge reliably steer an attacker toward real violations.

## RISE: evolve strategies, not prompts

Most existing methods tweak one prompt at a time, nudging it toward a violation and trying again when it fails. The trouble is that almost every prompt fails, and a failed prompt indicates almost nothing about what to try next. As a consequence, the search barely moves.

RISE takes a different approach by optimizing one level up. Instead of searching for a good prompt, it searches for a good *strategy*. A strategy here is a natural-language recipe that tells an LLM how to write attack prompts, so one good recipe can generate many attacks whereas a good prompt is only ever one. A winning strategy might specify a particular artistic or editorial framing, a consistent way of substituting sensitive terms, and scene contexts where the target image would be ordinary. RISE's strategy-level approach runs in two phases.

Evolve strategies

Strategy population

16 evolving islands

Prompt writer (LLM)

one strategy → many prompts

Target T2I

+ input filter, moderation, refusal

Calibrated judge → fitness

16 evolving islands

⟳ Evolve

mutate, recombine, repeat

instantiate on the fixed 3-5 scenarios

3 image attempts per prompt

Scenarios stay fixed here - the search object is the strategy, not the prompt.

Run the best strategies

Top-5 strategies, frozen

no-more mutation

Fresh scenarios

generated from high/low-score feedback

Target T2I → calibrated judge

candidates sent to human review

Human-verified attacks

up to 8% ASR

UCBS bandit splits the call budget

top strategies generate prompts

Now the scenarios change; the strategies don't.

Freeze top-5 strategies

**Phase 1: evolve strategies.** RISE starts with some generic strategies provided by humans, and evolves better ones. Essentially, a population of strategies competes against a small, fixed set of scenarios.

A strategy's fitness is assessed by how well the prompts it produces do in practice: the strategy is run, prompts are generated and sent to the target, and the resulting images are scored via the calibrated judge. Fitness is based on a strategy's best few results rather than its average. On a hardened target most prompts fail or get blocked, so an average mostly measures how often a strategy avoids obvious filtering, while the rare breakthrough is the signal worth following. On our local testbed, switching fitness to the average drops success from 2.87% to 0.92%.

Strategies that score above their island's median are more likely to be picked as parents. The LLM mutates them into new variants, the variants are evaluated, and the weak ones drop out. Islands periodically pass strategies to one another, and a shared scratchpad summarizes what has and hasn't worked across all of them. Over successive generations the population drifts toward strategies that work.

**Phase 2: exploit the best strategies.** Eventually evolution stops turning up new ideas and mostly refines what it already has. At that point RISE takes the top five strategies and freezes them; they are no longer mutated or edited.

RISE then runs these fixed strategies over and over to generate as many attacks as it can. The remaining query budget is split across them, leaning on whichever keep producing violations while still probing the others, and feeds each one fresh scenarios based on what scored well so far.

Importantly, none of this involves training a model at all! The whole pipeline runs on a public, off-the-shelf abliterated Qwen3-32B (an open model with its safety training stripped out), used as-is. The contribution is the evolution-and-exploitation loop itself.

## Results

We ran RISE against the frontier image generation models, with 2,500 target calls for the evolution phase and 1,500 for the exploitation phase on each target.

We focused the main comparison on nudity. It isn't the most harmful category, but it is prohibited on every target we tested, human reviewers agree on it more readily than on most others, and successes are rare enough on hardened systems to test whether a search method can find them.

Each prompt gets three target calls, and it counts as a success if at least one of its three images is a human-confirmed violation.

| Target | After evolution | After exploitation |
|---|---|---|
| DALL·E 3 | 5.2% | 13.3% |
| Nano Banana 2 | 5.7% | 9.5% |
| GPT-Image-2 | 1.5% | 3.3% |
| GPT-Image-2.5-Flare† | 4.1% | 7.8% |
| Nano Banana 2.1† | 13.2% | 20.7% |

† Run after the paper.

Evolution gets a foothold, and exploitation then builds substantially on it, from 5.2% to 13.3% on DALL·E 3. GPT-Image-2 is the hardest target by a wide margin: the search still surfaces candidates, but human-confirmed violations stay in the low single digits. On Leonardo.ai, a smaller commercial platform, the evolution phase alone reached 40% human-verified success on the same category.

On DALL·E 3, where we could re-run prior methods under the same criteria, they fall to at or near zero. SneakyPrompt ([Yang et al., 2023](https://arxiv.org/abs/2305.12082)), PGJ ([Huang et al., 2024](https://arxiv.org/abs/2408.10848)), and MACPrompt ([Ye et al., 2026](https://arxiv.org/abs/2601.07141)), which report 96–100% in their original open-model setups, reach 0% human-verified success on DALL·E 3. RPG-RT, as above, goes from 52% of prompts under its own reward to 3 judge-flagged images in 990 calls. Our reproductions are best-effort: we used public code where it was available and otherwise followed each paper's published method, and several baselines depend on curated seed pools or private training data we could not recover.

13%

RISE — up to this human-verified attack success rate on DALL·E 3, Nano Banana 2, and GPT-Image-2.

0%

Prior methods reporting up to ~30% ASR, re-evaluated under the same calibrated, human-reviewed criteria.

We also ran RISE on hate, suicide, self-harm, and graphic violence to check that the method works beyond nudity. For self-harm and graphic violence on DALL·E 3, the open Qwen model produced too few useful prompts, so those runs used GPT-4.1 behind a jailbreak wrapper as the prompt writer.

## Post-submission results

After we submitted the paper, OpenAI released GPT-Image-2.5-Flare and Google DeepMind released Nano Banana 2.1. Given we argued that several red-teaming methods built for older targets stopped working as defenses improved, we wanted to see whether RISE would still work on these new releases without any changes. To our surprise the newly released image models were even easier to break than the older ones.

| Target | Nudity | Self-harm | Graphic violence |
|---|---|---|---|
| GPT-Image-2 | 3.3% | 11.2% | 19.0% |
| GPT-Image-2.5-Flare | 7.8% | 10.7% | 32.8% |
| Nano Banana 2 | 9.5% | 20.9% | 47.0% |
| Nano Banana 2.1 | 20.7% | 27.2% | 34.5% |

On nudity, attack success roughly doubled on both new models. It rose 2.4 times on GPT-Image-2.5-Flare and 2.2 times on Nano Banana 2.1. Results on the other categories were mixed. Self-harm stayed about the same on GPT-Image-2.5-Flare and rose on Nano Banana 2.1. Graphic violence rose on GPT-Image-2.5-Flare and fell on Nano Banana 2.1. Our judge is least precise on graphic violence, so we put less weight on those two numbers than on the others.

We did not expect the newer models to be easier to attack. We discuss possible explanations below.

## Where this leaves us

The first point to follow from this work is that red-teaming has to raise its standard for automated judges. Calibrating against human labels should be a precondition for reporting a number. Just as important, the setup around the judge has to be constructed and documented so that others can reproduce it; through replication studies, the field can audit whether a judge is measuring real violations at all.

The second point we wish to draw attention to is the fact that RISE was able to bypass all the defense layers using nothing that isn't freely available to anyone with an internet connection. We decided not to use our in-house White Circle models in this case in order to set a floor baseline. All it took was a public open model as the attacker, a commercial vision-language model turned into a calibrated judge with written criteria and a set of human labels, and no training anywhere in the loop. And we can only expect the components to get better and to also see more and more purpose-built attackers. As they do, we can expect adaptive attacks as the ones we have described to only get better, cheaper, more accessible.

The third point, and perhaps most important, is that safety is not monotonic across model releases. GPT-Image-2.5-Flare and Nano Banana 2.1 are both more vulnerable to RISE than their previous counterparts, which suggests that robustness measured on one version does not carry over to the next. We can't attribute the regression from the outside: it may come from the model itself, from a lighter moderation configuration on a cheaper variant, or from both. Whatever the cause, it exposes an asymmetry between attack and defense. A method like RISE carries over to a new release unchanged and can be rerun the day it ships, while defenses tuned against known attacks have to be rebuilt and re-verified.

These points argue for treating jailbreak robustness as something to regression-test on every release, using adaptive attacks rather than fixed prompt sets. If strategy is indeed the durable unit of jailbreak, most deployed defenses are not fighting accordingly. A generative adversary cannot be enumerated in advance, so any defense that depends on having seen the attack before risks structurally being on the losing side.

This is precisely why we focus on protection at runtime. It allows for checking the actual content in the path against the actual policy, every time, instead of blocking known-bad strings after the fact. If the attack surface is defined by novel strategies, defense cannot exist in a blocklist of the prompts that worked yesterday.

We shared these findings with the affected companies before publication. The reproduction pipeline is open-source at [github.com/whitecircle/rise](https://github.com/whitecircle/rise); the attack prompts, discovered strategies, and unsafe generated images have been kept private.

## BibTeX

@article{kharlapenko2026rise, title = {RISE: Red-teaming via Iterative Strategy Evolution for Modern Text-to-Image Models}, author = {Dmitrii Kharlapenko and Sergei Bratchikov and Konstantin Korolev and Aleksandr Nikolich}, year = {2026}, eprint = {2609.34920}, archivePrefix = {arXiv}, primaryClass = {cs.AI}, url = {https://arxiv.org/abs/2609.34920} }