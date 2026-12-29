# Summary

前Meta Llama红队成员Danny Livshits撰文论证开源权重对AI安全与生产力的核心价值。他指出，开放权重使全球研究者能共同测试模型漏洞，并支持构建可定制的安全分类器；同时，开源模型在性能上已逼近闭源前沿，且能实现数据本地化、成本可控、避免供应商锁定及边缘部署。他呼吁政策与社区应支持开源生态，将其视为安全基石而非威胁。


---

# @dannylivshits
**Danny Livshits**

## The Safety Case for Open Source, From Someone Who Tried to Break Llama

## I spent the early Llama days driving the Red Team and helped build input-output classifiers. Open weights are pivotal for safety and productivity, the ecosystem that makes them deserves more support.

In July 2023, Meta put the weights to Llama 2 on the open internet and let anyone download them. I was working on the trust and safety side of that world, on the red team, trying to make the model do things it was not supposed to do. Most people remember the launch as a capability moment. I remember it as a safety moment, because for the first time an  end-user grade model arrived with its guardrails exposed for everyone to poke at, us included.

That experience set the view I have held ever since, and it runs against the common worry. Open weights are pivotal for safety, not a threat to it. They are also the fastest path to real productivity for most teams. The ecosystem that produces them deserves more support, not the suspicion (and recent attacks,  masking anti-competitive regulatory capture attempts) it usually gets.

The chart below shows why the argument stopped being academic. In thirteen months, the gap between the top open-weight model and the top closed model on the public Chatbot Arena leaderboard fell from 8.04% to 1.70%, by Stanford's 2025 AI Index. Open weights are no longer the budget option. They sit a hair behind the frontier, which raises the stakes for every decision that follows.

 

Let me make the case, starting with a distinction almost everyone gets wrong.

## Open weight and open source are not the same thing

Most of the models the industry calls open source are open weight. Meta's Llama line, DeepSeek, Qwen, Mistral, and OpenAI's gpt-oss all ship the finished parameters and let you run and fine-tune them. None ship the training data or the full pipeline. You can run and adapt them. You cannot see what they were trained on.

Open source asks for more. By the Open Source Initiative's definition published in October 2024, a model qualifies only if it releases the training code, enough information about the data to rebuild a substantially equivalent system, and the weights, all under terms that let anyone use, study, modify, and share the result. Almost nothing on the leaderboards clears that bar. A short list does. OLMo from the Allen Institute, Pythia from EleutherAI, Google's T5. These publish the datasets and the training records.

Both tiers matter, and they do different jobs. The fully open models give researchers a commons to study. The open weight models give builders and defenders something to ship today. When I argue for openness, I mean both, and I want to be precise about which one carries which weight.

## Red-teaming Llama taught me the opposite of what I feared

The first objection everyone raised about Llama 2 and then again about  Llama 3 was the obvious one. Open weights make it easy to retrain a model and strip its safety tuning. The objection is sound. Critics said it the week of launch, and they were right that a determined person can fine-tune refusals away.

From the inside, I watched a different thing happen alongside that risk. Thousands of researchers downloaded the model and started reporting failure modes our team had never found. Fresh jailbreaks. Prompt injection paths. Data extraction tricks. The open release turned a closed red team of dozens into an open red team of thousands. We learned more about how the model broke in its first months in the wild than a year behind a wall would have taught us.

That sits at the center of the safety argument, and it took doing the work to believe it. A model you can only call through an API is a model only its owner can study. A model you can download is a model the whole field can stress test, interpret, and harden. Defenders need that access as much as attackers want it, and defenders outnumber them.

## Building input-output classifiers showed me where defense lives

In December 2023, Meta released Llama Guard as part of the Purple Llama effort, next to the CyberSec Eval benchmarks. Llama Guard is a small model that reads both the user prompt and the model response and labels each against a safety taxonomy. I spent a lot of hours in that exact problem, helping  build and tune the filters that sit on the input and the output of a system.

One lesson stuck. A safety classifier is only as good as the taxonomy it enforces, and every platform has a different taxonomy. A children's product, a coding assistant, and a hospital chatbot do not share a definition of harm. With open weights you take the base classifier, put a LoRA adapter on top, and fine-tune it on your own labeled data: your abuse reports, your incident tickets, your CVEs. You end up with a filter shaped to the attacks you face, not the ones a vendor chose to cover.

That pattern is now everywhere, and it keeps getting better. NVIDIA's Aegis-Guard is a fine-tune of Llama Guard with its training data published. In October 2025, OpenAI shipped gpt-oss-safeguard, an open weight reasoning classifier with a bring-your-own-policy design, built with the safety nonprofit ROOST. You write the policy, the model reasons against it at inference, and it explains the verdict so you can audit the call. None of this works through an endpoint you can only call. You cannot retrain a model you do not hold.

The timeline below traces the result. A cross-vendor stack of open safety classifiers grew up in two years, from Meta's first Llama Guard in December 2023 through NVIDIA's Aegis, Google's ShieldGemma, OpenAI's gpt-oss-safeguard, and AI Singapore's SEA-Guard. Every one of them is downloadable, inspectable, and yours to fine-tune.

 

## The productivity case, in five scenarios

Safety is half the story. The other half is that open weights are the most direct route to useful, owned, defensible AI inside a real organization. Five concrete scenarios.

Tune a model on your own data, and keep the data in the building. A fine-tuned 14B model often beats a general 70B on your narrow task, on your terminology and document formats and the edge cases only your domain produces. Run the tuning inside your own cloud perimeter and the proprietary data never reaches a vendor's servers. Closed APIs offer a thin slice of this at best, and they ingest your data to do even that.

Keep regulated data on infrastructure you control. Health records, payment data, privileged legal files. Sending any of it through an external API creates a compliance problem before the model does useful work. Open weights let inference run behind your firewall, inside HIPAA or GDPR or SOC 2 boundaries, with audit logs you own. The model comes to the data instead of the data going to the model.

Fix your cost and latency at scale. DeepSeek published R1 in January 2025 under an MIT license, and the cost argument got loud overnight. A per-token API bill scales with usage forever. A model you host carries a fixed cost and gets cheaper per call as you tune the serving stack. For a team running millions of classification or extraction calls a day, that gap sets the budget.

Escape vendor lock-in and silent model drift. APIs get deprecated. Prices change. Model behavior shifts between versions, and you find out when your eval suite breaks in production. A model whose weights you hold does not move unless you move it. Pin a version for years, route between open and closed models per task, and rebuild on your own schedule rather than a vendor's.

Run on the edge and on-device. OpenAI's gpt-oss-20b runs on a device with 16 GB of memory. Meta ships a 1B Llama Guard tuned to run on phones. That puts capable models, and capable safety filters, on hardware with no connectivity and no round-trip to a server. For offline or privacy-sensitive work, a model that lives on the device is the only honest answer.

## The safety case, in five more

The same property that makes open weights productive, the fact that you hold and can change the model, is what makes them a safety advantage. Five more scenarios, the ones I care about most.

Build input and output classifiers on your own threat model. Take an open weight base, add a LoRA adapter, and fine-tune it on your corpus of abuse reports, jailbreak attempts, and CVEs. You get a filter shaped to the attacks you see, not a generic one. gpt-oss-safeguard pushes this further with its bring-your-own-policy design, where you supply the taxonomy at inference and revise it without retraining. No API-only classifier can be retrained on your data, which means no API-only classifier can keep pace with threats that shift every week.

Deploy in air-gapped and classified environments.The US Department of Defense began testing gpt-oss after the August 2025 release. The requirement, per the department's chief digital and AI officer, is blunt. Models cannot touch the cloud, must run with no internet connection, and must sit on government servers. An API model fails every line of that. Open weights pass. Behind a real air gap, in defense, intelligence, and critical infrastructure, the downloadable kind is the only kind.

Do security research that needs the actual parameters. White-box robustness testing, mechanistic interpretability, and adversarial fine-tuning studies all need the weights, not an endpoint. You cannot probe the internals of a model you can only call. The field learns where models break by holding them open and taking them apart, and defenders depend on that knowledge at least as much as attackers do.

Serve languages and contexts the big labs underweight. The SEA-LION models from AI Singapore tune open bases for Southeast Asian languages that frontier systems handle poorly, and they keep the data and the tuning in-region. Sovereignty here has a plain meaning. A government can run an AI that speaks its languages, on its own soil, without renting the capability from a foreign API and exporting its citizens' data to get it.

Sustain a public research commons. The fully open models, led by OLMo, publish the data, the training code, and hundreds of intermediate checkpoints. That lets researchers audit bias, reproduce results, and study how these systems learn instead of guessing from the outside. Closed APIs cannot offer this, and without it no one can check anyone's work. The rest of the field quietly stands on that commons.

## The objection I take seriously

The dual-use risk is real, and I will not wave it off. Once weights are public, no one can pull them back, and a capable actor can fine-tune toward harm. Critics said exactly this the week Llama 2 shipped, and the mechanics they described are correct.

The useful question is about marginal risk, what a given model adds over what is already downloadable. OpenAI ran that test before releasing gpt-oss. Its safety team adversarially fine-tuned the 120b model toward biological and cyber capability and measured the result. The tuned model did not cross the lab's high-risk thresholds, in part because existing open models already sat near that line. Measure the delta, not the abstraction.

Then weigh the other side of the ledger. The same openness that worries people produced Llama Guard, gpt-oss-safeguard, the interpretability research, and the air-gapped deployments that secure-by-requirement teams rely on. Take open weights away and the risk does not vanish. The defenses do.

## Feed the open ecosystem, do not starve it

After all of it, I land in one place. Open weights are the substrate the entire safety toolchain runs on, and that substrate is a public good that markets underproduce. The classifiers, the eval suites, the red-team datasets, the interpretability work. Most of it sits on top of models someone chose to release for free.

The fully open tier needs the most help. OLMo, Pythia, and the other reproducible models cost real money and do not sell an API at the end, so they stay underfunded relative to their value to science. Policy can move here. Europe wrote partial exemptions for open models into its AI rules, and the Mozilla-coordinated Joint Statement on AI Safety and Openness, signed by more than 1,800 people in 2023, put the case plainly: openness is an antidote, not a poison.

If you run a security team, the move is straightforward. Build on open weights now, contribute your findings back, and support the labs and nonprofits that keep shipping. Every classifier you fine-tune, every jailbreak you disclose, every benchmark you publish makes the commons stronger for the next defender who needs it.

## My conviction, after all of it

I went into the early Llama days braced for open weights to be a safety headache. I came out the other side convinced they are a safety advantage, because I watched an open community surface failures a closed team would have missed, and I built defenses that only open weights make possible.

Call them open weight, not open source, and keep that distinction honest. Then back the people releasing them. The next generation of defenses will be built on whatever they decide to share.
