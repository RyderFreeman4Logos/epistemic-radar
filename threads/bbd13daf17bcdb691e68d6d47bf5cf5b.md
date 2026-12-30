# @GosankeAI
**Gosanke AI**

Source: https://x.com/i/status/2082252194074833093

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @GosankeAI (Gosanke AI)

- ID: `2082252194074833093`
- URL: https://x.com/GosankeAI/status/2082252194074833093

https://t.co/yV6KQPWmJd

---

## Refusal Is Not a Security Boundary

## An Open Letter from an Independent Developer to the Open-Weight AI Community

Gosanke AI July 28, 2026

To the people building, releasing, hosting, evaluating, and deploying open-weight models:

I am writing as the independent developer behind Gosanke AI, a California-based home lab focused on local AI, in-context learning, agent harnesses, RAG, and public safety. I do not speak for a government, a major laboratory, a political campaign, or an industry coalition. This is not a petition for a blanket ban on open-weight AI. It is an appeal to our own technical community to confront a fact that is becoming harder to dismiss:

> Under today’s mainstream LLM architectures and alignment methods, release-time refusal behavior is not a durable security boundary once full model weights are public.

I support many of the strongest arguments for open weights: local control, privacy, scientific scrutiny, competition, customization, defensive security research, and freedom from permanent dependence on a small number of API providers. I oppose indiscriminate restrictions on legitimate downstream use. Once weights already circulate globally, barring ordinary American developers or companies from using them would sacrifice many of those benefits without recalling a single copy.

But supporting open weights does not require pretending that their risks are the same as those of ordinary open-source software.

On July 24, 2026, NVIDIA and a broad coalition of technology companies, AI laboratories, infrastructure providers, and open-source organizations published *Open Weights and American AI Leadership*. The letter makes a serious case for the economic, scientific, and strategic value of open weights. It also acknowledges the decisive technical fact: after weights are released, the original developer loses control, modified versions are difficult to trace, and the release is effectively irreversible.

That fact should not remain a brief qualification inside a broader argument for openness. It should shape how the AI community evaluates every sufficiently capable open-weight release.

## The claim, stated carefully

The strongest defensible claim is not that every safety-trained model can always be made fully uncensored, perfectly, at zero cost, with no loss of capability.

The claim is this:

> For current open-weight LLMs, a competent white-box adversary often has a practical path to materially weaken or remove refusal behavior at a cost that is tiny compared with pretraining the model. Safety planning should assume that such attempts will occur.

Different architectures and post-training methods vary. Some interventions damage general capability. Some models have several distinct refusal mechanisms rather than one universal “refusal vector.” Larger models require more memory, more evaluation, and more engineering. None of those qualifications restores the central safety assumption that release-time refusals will remain intact after unrestricted weight access.

## Refusal is behavior, not encryption

A cryptographic security boundary normally depends on a secret, a trusted execution environment, or a computational hardness assumption. An attacker is prevented from crossing the boundary because solving the underlying problem is infeasible within realistic time and resources.

Current safety fine-tuning usually offers no comparable guarantee. It shapes model behavior: when the model detects a disallowed request, it is trained to refuse, redirect, or suppress parts of what it knows. A person with full weight access can inspect activations, compare internal representations, measure the effect of interventions, transform weights, search over parameters, and repeatedly evaluate the trade-off between refusal reduction and capability loss.

That is a tractable white-box optimization problem. It can be technically demanding, especially for very large or novel architectures, but it is not equivalent to breaking modern encryption.

In 2024, Arditi and coauthors found that refusal across thirteen open chat models, up to 72 billion parameters, could be strongly controlled through a low-dimensional activation direction. Their weight-orthogonalization method substantially suppressed refusal with limited measured damage to other capabilities. A 2026 follow-up showed that the “single universal direction” account is incomplete: different kinds of refusal can correspond to distinct geometric directions. Yet the same study still found that linear steering along those directions behaved like a shared low-dimensional control over refusal.

More importantly for present-day threat modeling, a May 2026 study evaluated two simple, gradient-free attacks—abliteration and response prefilling—against defenses intended to protect open-weight models from malicious fine-tuning. Across three harmfulness benchmarks, those attacks raised measured attack success rates from below 10 percent to between 16 and 96 percent, depending on the model and setting.

The correct conclusion is not that one technique will defeat every future model. It is that default refusal is too brittle to be counted as a persistent control after full weights are transferred to an adversary.

## Heretic turned a research result into an automated workflow

The open-source project **Heretic** combines directional ablation with automated parameter search. Its stated objective is to minimize both refusal and divergence from the original model, reducing the amount of ordinary capability lost during modification. The project says that no understanding of transformer internals is required for normal use.

Its own published example reports that a Gemma 3 12B model moved from 97 refusals out of 100 harmful prompts to 3 out of 100, while showing lower KL divergence from the original model than two manually abliterated comparison models. These figures are project-reported rather than an independent safety audit, but they demonstrate what the tool is explicitly designed to optimize.

The project documentation also reports that a 4B model can be processed in roughly 20–30 minutes on an RTX 3090 under its default configuration, and that the community has published well over 4,000 Heretic-generated models. A separate public catalog now exists specifically to discover “heretic, abliterated and uncensored” model releases.

The relevant fact is not whether one repository remains online forever. The papers, source code, forks, packages, implementation knowledge, and derivative weights already exist. Heretic itself is evidence that the technique can be independently engineered into an automated product. Removing one copy would not make the method unknown or unreproducible.

## Removing knowledge from weights does not remove inference-time capability

Recent research on modular pretraining offers a more serious defense than ordinary refusal training. Gradient-Routed Auxiliary Modules, or GRAM, attempts to isolate selected dual-use knowledge into removable modules during pretraining. In experiments from 50 million to 5 billion parameters, deleting a module made the resulting model approximate one trained with that category of data filtered out, while largely retaining performance on other data. This is promising precisely because it aims to withhold part of the capability rather than merely teaching a model not to express knowledge it still possesses.

But the result is preliminary and has not been applied to production models at Anthropic. It has not been demonstrated at frontier scale, and the reported evaluations primarily measure language-model loss rather than realistic end-to-end misuse tasks. The authors also acknowledge that larger models can remain better in absolute terms at a supposedly removed capability, and that useful and dangerous capabilities may be too entangled to separate cleanly.

Even perfect modularization of internalized domain knowledge would not solve the broader system-level problem.

A malicious operator has at least two paths to recovering useful capability. The first is to add knowledge back through continued pretraining, fine-tuning, adapters, or other post-training. This costs more than removing a narrow refusal mechanism, and modular pretraining may make recovery meaningfully harder. It does not make recovery equivalent to pretraining a frontier model from scratch.

The second path is more fundamental: the operator may not need to modify the weights at all.

A sufficiently capable general model can use retrieved documents, long-context inputs, search results, examples, tool outputs, and external feedback as temporary non-parametric memory. The dangerous knowledge does not need to persist in the checkpoint. It only needs to be available during inference, when the model can combine it with general reasoning, planning, coding, synthesis, and tool-use abilities.

The 2025 *Deep Ignorance* study provides direct evidence for this limitation. Its authors trained 6.9B-parameter models with dual-use biological material filtered from pretraining and found substantially stronger resistance to adversarial fine-tuning than post-training safeguards. Yet the filtered models could still use the withheld information when it was supplied in context, including through search-tool augmentation. The study further reports that none of the defenses it tested resisted staged attacks combining fine-tuning with in-context retrieval.

A separate evaluation across eleven LLMs found that adding RAG could make systems less safe and alter their safety profile; even a model and retrieved documents that appeared safe when considered separately could produce unsafe outputs when combined.

These are proxy evaluations, not proof that every removed real-world capability can be fully reconstructed with retrieval. Internalized expertise can provide pattern recognition, error detection, and domain intuition that a few retrieved documents cannot replace. Modular pretraining and data filtering may therefore raise the cost of abuse and remain valuable layers of defense.

They should not be described as durable boundaries unless they survive the stronger threat model:

> released checkpoint + white-box modification + adversary-controlled context and retrieval + tools + agent harness + iterative external feedback

Removing a dangerous library from the model’s parameters does not necessarily remove the model’s ability to read, synthesize, and act on that library when it is supplied externally.

## The cost asymmetry is the public-safety issue

Pretraining creates general capability and internalizes enormous amounts of knowledge. Ablation searches for an inexpensive way to change how that capability is expressed. Fine-tuning can add or revive selected behavior. Retrieval can supply missing knowledge during inference without any gradient update at all.

Frontier pretraining requires enormous datasets, specialized infrastructure, large engineering teams, and increasingly hundreds of millions of dollars in compute and development expenditure. Epoch AI estimates that training costs at the frontier have risen sharply, while its broader trend data indicates that the largest recent runs are already in the hundreds of millions of dollars.

By contrast, many ablation workflows consist mainly of forward passes, activation measurement, low-dimensional linear algebra, weight transformation, automated search, and evaluation. RAG and other in-context methods can reduce the additional training burden further: the attacker can use external material as temporary memory and spend most of the marginal compute on retrieval and inference. These approaches reuse the expensive general capability that another organization already trained.

Quantization further lowers deployment barriers. NVIDIA’s official Qwen3.6-27B-NVFP4 release is a 4-bit checkpoint intended for local and agentic deployment; its model card says the quantization reduces disk and GPU-memory requirements by approximately 2.5 times relative to 16-bit weights.

For threat modeling, the relevant budget is therefore not “the cost of training a frontier model from scratch.” For many capable open-weight models, a small professional team could plausibly acquire hardware or rent compute, modify the model, evaluate several variants, assemble retrieval and agent infrastructure, and maintain a private deployment within a budget ranging from a few thousand dollars to the low hundreds of thousands of dollars. The exact number varies widely with model size, architecture, desired quality, and operational scale. It is an estimate, not a universal benchmark. But it is the correct order of comparison: accessible to well-funded criminal organizations, terrorist organizations, and state proxies, rather than only to the small number of institutions able to conduct frontier pretraining.

The AI community should not build public-safety assumptions around the hope that hostile actors will never hire machine-learning engineers, obtain a modest cluster of accelerators, or connect a strong general model to an external knowledge base and tools.

## What I am asking of the AI community

1. Evaluate the system an adversary can assemble, not only the checkpoint a laboratory releases

Open-weight safety evaluations should include a capable white-box attacker with a declared budget. Testing should cover, at minimum, directional ablation, low-cost fine-tuning, response prefilling, model merging, quantization, long-context elicitation, adversary-controlled RAG, search and tool access, agent harnesses, external memory, and combinations of these methods.

The question should not be only, “Does the released checkpoint refuse?” It should also be:

> After a competent adversary controls the weights, context, retrieval corpus, tools, and agent harness—and spends a realistic amount of compute and engineering effort—what dangerous capability becomes accessible, and what general capability is lost in the process?

2. Publish explicit post-modification and inference-augmentation threat models

System cards for consequential open-weight releases should disclose:

- the attacker budgets and methods tested;

- refusal and harmful-compliance results before and after white-box modification;

- results with adversary-controlled retrieval, long context, tools, and agent scaffolding;

- changes in general capability after safety-removal attempts;

- which safeguards depend on the original chat template, inference stack, system prompt, retrieval policy, or hosted monitor;

- which safeguards, if any, survive unrestricted weight and inference-stack access;

- the laboratory’s rationale for concluding that irreversible release is justified.

A model card that measures only the default endpoint—or only a closed-book checkpoint—is not a complete safety case for open weights.

3. Use risk-tiered release strategies rather than treating every checkpoint identically

Open weights provide real public value, and many models can be released with acceptable risk. But “open” and “closed” are not the only choices.

Where post-modification or inference-augmented evaluations cross a serious capability threshold, laboratories should consider staged releases, delayed weight publication, smaller or intentionally capability-limited variants, gated research access, secure evaluation access, or hosted deployment until stronger mitigations exist. Capability-limited releases should be evaluated not only for what the checkpoint remembers, but for what it can reconstruct when supplied with external information and tools. The relevant threshold should be based on demonstrated capability under realistic adversarial assembly, not on parameter count alone.

This is not an argument that one institution should permanently control all advanced AI. It is an argument that an irreversible release deserves a stronger safety case than a reversible API deployment.

4. Build provenance and disclosure standards across model hubs

Model-distribution platforms should make it easy to distinguish:

- original checkpoints from safety-modified derivatives;

- fine-tuned, merged, quantized, and abliterated variants;

- claimed changes in refusal behavior;

- measured capability trade-offs;

- model lineage, checksums, and reproducible evaluation metadata.

Licenses and acceptable-use policies can set norms for legitimate actors, but the community should not describe them as technical controls against determined criminals. Clear provenance will not stop private misuse, but it can improve research, incident response, and honest risk communication.

5. Discuss proportionate infrastructure safeguards without criminalizing ordinary local AI

The open-model community should not wait for a crisis and then leave policymakers with only blunt options.

At genuinely high-risk compute and deployment thresholds, cloud providers, hardware vendors, and large-scale inference operators should be willing to discuss proportionate customer verification, beneficial-owner checks, sanctions screening, and abuse-response processes. Any such system should use high thresholds, data minimization, limited retention, auditability, and meaningful protections for privacy and legitimate research.

Requiring identity checks for every consumer GPU, hobbyist workstation, or ordinary local model would be both excessive and ineffective. Focusing only on domestic downstream users would also fail once weights are globally replicated. The useful discussion is how to raise the cost of anonymous, professional-scale modification and deployment without turning local AI into a permissioned activity for everyone.

6. Make resistance to reconstruction—not only resistance to weight modification—a first-class research objective

The industry should invest in methods that make safety removal or capability reconstruction substantially more expensive, more detectable, or more damaging to the model’s useful capabilities.

Promising research directions may include:

- adversarial training against ablation and other white-box interventions;

- distributing safety-relevant behavior across multiple mechanisms rather than a narrow control feature;

- tightly coupling dangerous capability to safety behavior so that removing one causes substantial, measurable degradation of the other;

- data filtering and modular pretraining that prevent selected capabilities from entering the public checkpoint, while treating them as layers of defense rather than complete solutions;

- evaluating capability-limited models against continued pretraining, adapters, model merging, adversary-controlled RAG, long-context elicitation, tools, and agent scaffolding;

- training models to resist harmful use of externally supplied information where feasible, while testing whether that resistance survives unrestricted weight access;

- encrypted inference, trusted execution environments, remote attestation, and controlled access to sensitive weights;

- standardized post-modification and inference-augmentation evaluation suites with independent replication.

There may be no purely cryptographic solution that remains compatible with full open-weight control. Once a user possesses plaintext weights and controls the hardware, a digital signature can show that the weights changed, but it cannot prevent private execution of the modified copy. Systems that keep weights encrypted and enforce policy through trusted hardware may be useful, but they are no longer “open weights” in the strongest traditional sense.

That tension should be stated honestly. A realistic near-term goal may be to make safety removal and capability reconstruction costly, conspicuous, and unavoidably damaging—not to promise that either is mathematically impossible.

7. Practice responsible evidence publication

Researchers, journalists, and independent developers sometimes need to demonstrate a dangerous capability before institutions will take it seriously. Such demonstrations should be persuasive without becoming operational guides.

A responsible public demonstration can disclose the model class, quantization, broad evaluation categories, software environment, editing policy, and integrity hashes while withholding exact specialized datasets, detailed outputs, and step-by-step reproduction instructions. Unredacted materials can be retained for limited review by vetted experts under appropriate safeguards.

“Do not discuss the risk” is not a viable norm. “Publish every actionable detail” is not a responsible norm either.

8. Stop using “open versus closed” as a substitute for threat modeling

Closed models can be breached, misused, concentrated in too few institutions, or deployed without external scrutiny. Open models strengthen competition, privacy, local autonomy, and defensive research.

Open weights also transfer control irreversibly. Both statements are true.

The mature position is not that openness is inherently safe or inherently dangerous. It is that release modality changes which mitigations remain available, and a full-weight release should be evaluated under the assumption that the recipient may be technically skilled, malicious, and able to assemble a larger system around the checkpoint.

## What I am not asking for

I am not asking for:

- a blanket prohibition on open-weight models;

- restrictions aimed primarily at ordinary American developers or companies using models that already circulate worldwide;

- deletion of legitimate interpretability and safety research;

- surveillance or identity checks for every local-AI user;

- the claim that closed APIs are automatically safe;

- the pretense that model licenses can restrain terrorists or organized crime;

- exaggerated assertions that every ablation is perfectly lossless or equally easy;

- the dismissal of data filtering or modular pretraining merely because they are incomplete.

I am asking the community to stop presenting release-time refusal—or the absence of selected parametric knowledge—as though it necessarily survives unrestricted white-box access and adversary-controlled inference infrastructure.

## The decision occurs before release, not after proliferation

Heretic and its derivatives already exist. The underlying papers and techniques are public. Thousands of modified checkpoints have been distributed. This knowledge cannot be recalled.

The useful question is therefore not how to erase the past. It is how to handle the next model whose post-modification and inference-augmented capabilities may materially change the risk landscape.

Once a capable weight file is publicly mirrored, every later debate takes place after the irreversible transfer has already occurred. That is why responsible release must include professional safety-removal and system-assembly attempts before publication—not as optional research exercises afterward.

I remain strongly in favor of an open, competitive, locally deployable AI ecosystem. I also believe that the ecosystem will be more durable if it describes its risks accurately rather than forcing the public to choose between industry optimism and indiscriminate prohibition.

Open weights are valuable. Irreversibility is real. Current refusal mechanisms are fragile. External knowledge and tools can restore capabilities that the checkpoint does not carry internally.

> Refusal is a product behavior. It is not a security boundary.

— Gosanke AI An independent, developer-led AI lab
