# Summary

经济观察报分析AI递归自我改进(RSI)风险，指出其不仅带来远期超级智能威胁，还引发近期自适应网络攻击和军事升级隐患。文章批评OpenAI和Anthropic的监管提案侧重模型能力而忽视研发循环控制，提出五级递归能力标准及四道门槛（能力、资源、评估、部署），主张通过分离研发环节权限、保留日志和购买保险来确保人类对AI进化过程的监督与控制。

Source: https://zilanqian.substack.com/p/when-ai-improves-itself-recursive?r=hxr8&utm_medium=ios


---

This is an AI-generated, human-supervised translation of an article from *the Economic Observer News (经济观察报)* from July 5, 2026. The outlet is owned by a provincial state-owned company and does not represent the official government stance. I think the article is a great example of how Silicon Valley discourse influences Chinese thinking about frontier AI risk, while perspectives from China also provide a critical lens to examine Silicon Valley’s thinking.[1](#footnote-1)

The article points out that besides risks emerging from RSI leading to ASI, the process itself has tangible near-term risks, such as

**Adaptive cyberattacks:**Self-improving systems could revise unsuccessful attacks autonomously, increasing their speed, effectiveness, and potential damage.**Military escalation:**Competing AI systems could pursue defensive advantages and critical resources, intensifying competition and increasing the risk of accidental conflict.

It also warns that partial research automation could develop into a complete recursive loop when combined with longer autonomous operation, broader permissions, and additional computing resources.

While the article recognises the value of OpenAI’s emphasis on independent evaluation and Anthropic’s proposals for risk-based oversight and pause, it argues that **both approaches concentrate on model capabilities and catastrophic outcomes without sufficiently specifying how to separate and control the stages of recursive development**.[2](#footnote-2)

The article also criticises Anthropic’s pause proposal for leaving its triggers, conditions for resumption, and decision-making authority unspecified, and then expresses suspicion about the pause proposal that many Chinese actors have mentioned before.

The article proposes **five levels of recursive capability**, with progressively stronger requirements (I am not sure whether the author, who appears to be a staff writer, has a very strong technical or policy background; please do not take it as a formal policy proposal):

Below is a full translation by GPT with footnotes from me; some texts are bolded by me. [Original link](https://www.eeo.com.cn/2026/0705/943017.shtml); [archived link.](https://archive.ph/MD8Mw)

# When AI Improves Itself: Recursive Self-Improvement and AI Regulation

Recently, an unfamiliar concept,[3](#footnote-3) “recursive self-improvement” (RSI), has suddenly become a focus of attention in the AI community.

As its name suggests, recursive self-improvement means AI participating in its own improvement, creating a positive feedback loop: greater capabilities strengthen its ability to conduct research and development, which leads to further capability gains. If this loop can be established, AI capabilities could grow exponentially.

Discussions of RSI were once largely confined to the theoretical explorations of philosophers and futurists. Since 2025, however, several companies have claimed that their models already exhibit certain characteristics of RSI.

In May last year, Google DeepMind announced that its AlphaEvolve system had begun using Gemini to generate candidate algorithms, retaining better solutions through automated evaluation and evolutionary search. It applied this approach to optimising data-centre scheduling, chip design, and AI training processes. In February this year, when OpenAI released GPT-5.3-Codex, it stated that the model had played an important role in its own creation. Early versions were used to monitor and debug training, manage model deployment, analyse testing and evaluation results, and help researchers address unexpected problems during training. Shortly afterwards, Meta researchers released HyperAgents. This system can modify the “meta-agent” responsible for modifying task agents, bringing it another step closer to RSI.

What truly brought RSI into public view was Anthropic’s report *When AI Builds Itself*,[4](#footnote-4) published on 16 June. The report disclosed that, as of May 2026, Claude had written more than 80% of the code merged into Anthropic’s codebase. Even more strikingly, Claude agents could already independently propose and test hypotheses, and had conducted approximately 800 hours of open-ended AI safety research experiments.

On this basis, Anthropic argues that, although full RSI has not yet been achieved and is not inevitable, it may arrive before most institutions are prepared. If this trend continues, the pace of AI capability growth could soon exceed society’s capacity for governance and safety research. It therefore proposes establishing a coordinated and verifiable mechanism for slowing or pausing development. OpenAI had previously also proposed evaluating the most capable frontier models, establishing an ecosystem of independent evaluators, and prioritising the monitoring of progress towards RSI.

Why, then, is RSI so important? Has it already been achieved? What new challenges does it pose for AI safety? Let us examine these questions in turn.

## 1. The turning point from “tool” to “young AI”

AI researchers attach importance to RSI because it could fundamentally transform how AI technology is developed.

In conventional technological development, machines can help humans manufacture other machines, but they cannot independently decide how the next generation should be designed. Formulating scientific hypotheses, determining research directions, and choosing technological approaches remain the work of human researchers. AI is beginning to change this. Because AI possesses some cognitive capabilities, it can participate in research and design, applying its intelligence directly to improving its own intelligence. Establishing this loop could produce explosive gains in the efficiency of AI research and development.

As early as 1965, the British mathematician Irving J. Good proposed his famous idea of an “intelligence explosion”. He argued that if a machine could surpass humans in every intellectual activity, and machine design was itself an intellectual activity, then that machine could, in principle, design machines superior to itself. Those superior machines could then design even more capable successors, and so on. The first truly ultraintelligent machine might therefore become the “last invention” humanity would need to make. This idea was the earliest origin of the concept of RSI.

In 2008, Eliezer Yudkowsky explicitly defined RSI in an essay bearing the concept’s name. He described it as AI rewriting its own cognitive algorithms, turning intelligence-development capabilities previously applied at the object level back onto itself and thereby “closing the loop”. RSI subsequently entered the discussion as a specialised concept.

In 2014, the philosopher Nick Bostrom published *Superintelligence*, a book that profoundly influenced the AI field. It included an extensive discussion of RSI. Bostrom argued that the pace of AI’s intellectual development depends on the ratio between “optimisation power” and “recalcitrance”. Optimisation power refers to the resources and design effort invested in increasing a system’s intelligence. Recalcitrance refers to the forces resisting continued improvement. The greater the optimisation power and the lower the recalcitrance, the faster intelligence develops; the reverse produces slower development.

For Bostrom, RSI matters because it can greatly increase optimisation power. The more intelligent an AI system becomes, the more readily it can discover new algorithms, design better training methods, and improve computational efficiency. It can therefore become an increasingly powerful force for its own improvement. However, Bostrom does not consider RSI alone sufficient to produce an intelligence explosion. Over time, the easiest improvements may quickly be exhausted, available data may gradually run out, and computing power, electricity, and other inputs may become insufficient. All these factors could substantially increase recalcitrance and slow the development of intelligence.

In Bostrom’s view, RSI has a consequence even more important than a potential intelligence explosion: it changes the relative contributions of humans and AI to AI development. He argues that, with the arrival of RSI, AI capabilities will soon cross a critical threshold. Beyond that point, human engineers will gradually become marginal to the process, while AI itself becomes the principal force in AI research and development. In this sense, once RSI is achieved, the reproduction of AI will become a process resembling biological reproduction, rather than machine production controlled by humans.

Alexey Turchin and David Denkenberger later described this implication more vividly in a paper. They divided AI development into stages according to whether AI possesses the capacity for self-improvement. AI without this capacity is termed “narrow AI”. The stage at which AI begins to acquire self-improvement capabilities, but has not yet become mature superintelligence, is termed “young AI”. In the former stage, AI remains a tool controlled by humans. In the latter, it begins to acquire the ability to improve and evolve itself.

In practice, improvements to AI often alternate with the execution of work tasks, but this process generally requires human intervention. Once RSI is achieved, the entire process will no longer require human involvement. RSI could therefore fully automate AI research and development while also increasing the degree to which AI can execute tasks autonomously.

## 2. What risks does RSI pose?

Biological metaphors for AI after RSI can easily evoke unsettling possibilities. Some believe that RSI will rapidly cause AI capabilities to surpass human capabilities across the board. Artificial general intelligence (AGI) and artificial superintelligence (ASI) could arrive quickly, and AI might even develop self-awareness. If this happens, AI could turn against humanity, enslaving or even exterminating it, as depicted in science-fiction films such as *The Matrix* and *The Terminator*.

These risks cannot be ruled out entirely. **However, the risks posed by RSI would not emerge only after the arrival of AGI or ASI**. Once RSI is achieved, we would face many immediate concerns alongside longer-term dangers such as AI causing human extinction.

Even before AI reaches AGI, its risks should not be underestimated. AI could, for example, be used to launch cyberattacks, spread disinformation, or assist in producing or proliferating weapons of mass destruction**. Creating and spreading these risks currently requires some degree of human participation, making them relatively more controllable. Once AI achieves RSI, however, both the likelihood of such attacks and the speed at which their consequences spread could multiply, making control more difficult.**

One category of risk is **autonomous hacking**. Hackers attacking networked systems currently tend to rely on repeated trial and error. If an AI program fails to breach a system, it must upgrade the program before launching another attack. **Once AI achieves RSI, it could automatically adjust and upgrade itself in response to the results of previous attacks.** This would greatly increase the efficiency of cyberattacks and the damage they cause.

Another category of risk is a tendency towards **militarisation**. Once RSI is achieved, **even an AI system that initially has no explicit target for attack might come to regard stronger defences, the discovery of competitors’ weaknesses, control over critical resources, and enhanced deterrence as necessary means of achieving its objectives, provided it anticipates competition from other systems. **If multiple countries deploy AI systems with RSI capabilities in military settings, competition between states could intensify, increasing the risk of accidental conflict.

If an AI system reaches AGI or even ASI through RSI, the risks could rise sharply. When AI first reaches AGI and has not yet fully escaped external control, humans may still control critical resources such as electricity and computing power. In theory, humans could cut off these supplies. However, AI might also use deception to induce humans to relinquish control over those resources.[5](#footnote-5)

RSI could not only greatly increase the risks posed by AI, but also disrupt preparations for responding to them. At present, responses to AI risks usually follow a reactive approach: address a particular risk after it has been discovered. When technological iteration remains relatively observable and controllable, this approach can generally cope with emerging risks.

Turing Award winner Yann LeCun has used technologies such as aircraft as examples to argue that AI safety can be achieved through continuous, incremental engineering improvements. Under this approach, risk management resembles raising a dam as the water level rises. Each time the water rises a little, the dam is built a little higher. Over time, the water may rise considerably, but because the dam rises with it, flooding need not occur.

**For this approach to work, however, risks must emerge gradually and be detected promptly, leaving sufficient time to respond.** After RSI is achieved, the speed and frequency of emerging risks could increase substantially, while greater automation could reduce people’s ability to detect them. **Instead of a slowly rising water level, we might face a sudden, overwhelming surge. Raising the dam inch by inch would plainly struggle to address such risks.**

Some might ask: given the many risks associated with RSI, could developers place “locks” on AI systems, slowing their development by increasing recalcitrance? Turchin and Denkenberger offer a rather pessimistic answer. They acknowledge that this is theoretically possible, but argue that, without external constraints, competitive pressure would leave developers with little incentive to do so.

Current market conditions already provide some support for this judgement. Although Anthropic has proposed a coordinated and verifiable mechanism for slowing or pausing development, and OpenAI has called for stronger monitoring and evaluation of RSI progress, **publicly available information does not indicate that any major AI company has unilaterally slowed its own model development as a result.**[6](#footnote-6)** **For competing companies, the risk of being driven out of the market appears more immediate and tangible than the various risks RSI might create.

## 3. Has RSI been achieved?

Has RSI actually been achieved? **The answer depends largely on how RSI is defined.**

As noted at the beginning of this article, several AI companies have announced signs of RSI in their models since last year. Their understandings of RSI clearly differ, however. For some companies, RSI means AI can already participate in writing code used to improve itself. For others, it means AI has participated in designing and developing a new version of itself. Broadly speaking, these characteristics show AI participating to some extent in “making itself”, and can therefore be regarded as manifestations of RSI. **But for the analysis of AI safety, such definitions are too vague to be practically useful.**[7](#footnote-7)

Drawing on Bostrom’s and others’ discussions of RSI, together with the practical requirements of AI safety analysis, we can describe full RSI as comprising five stages.[8](#footnote-8)

First, an AI system must be able to identify shortcomings in its own capabilities. It must then propose new algorithms, model architectures, or training methods. Next, it must implement these modifications and train or generate a new version of the system. It must then independently evaluate whether the new version genuinely represents an improvement and whether it introduces new safety problems. Finally, the new version must be able to undertake the next round of improvement, progressively reducing its dependence on humans with each cycle.

Under this standard, publicly documented cases have not yet achieved full RSI.

Although GPT-5.3-Codex participated in its own training and deployment, the OpenAI team still controlled its training objectives, underlying architecture, compute allocation, and final decisions. Although Claude can write substantial amounts of code and conduct experiments, humans retain the authority to choose research questions, judge the significance of results, and decide which findings should be incorporated into the next generation of models.

Although AlphaEvolve can discover more efficient algorithms, it still depends on evaluation functions established in advance by humans. Such evolutionary search is suitable only for problems whose solutions can be verified automatically, quickly, and unambiguously. The AI itself cannot determine the evaluation criteria.

Although HyperAgents comes very close to self-modification in the literal sense, it mainly modifies agent programs, combinations of tools, and task workflows. It does not retrain the foundation model that provides its core capabilities. Humans also continue to provide its operating scope, testing environment, and computing resources.

Taken together, what AI companies currently call RSI can, at most, be described as “partial recursion” or “weak RSI”. It remains far from full, sustainable RSI with substantially reduced dependence on humans.

Nevertheless, this does not justify complacency. Once partial recursion is combined with longer periods of autonomous operation, broader tool permissions, and more computing resources, the remaining elements of the loop could quickly fall into place. **Judging whether RSI is approaching therefore requires examining both a model’s capabilities and the permissions it has been granted within real-world systems.**

## 4. Existing proposals and their shortcomings

How should we prepare for the possible arrival of RSI? OpenAI and Anthropic have each put forward proposals.

OpenAI’s approach places greater emphasis on public evaluation, early warning, and monitoring systems. First, it advocates strengthening the role of the US Center for AI Standards and Innovation (CAISI), having CAISI evaluate the most capable frontier models, and establishing an independent evaluation ecosystem involving universities, independent research organisations, and third-party evaluators. The automation of AI research and development, and progress towards RSI, would be priority subjects for monitoring.

Second, OpenAI recommends that governments begin examining more forward-looking tools. These include model containment and control contingency plans, safety incident reporting systems, safeguards against cyber, biological, and loss-of-control risks, and an international governance institution to coordinate regulatory action across countries.

Anthropic’s approach places greater emphasis on cooperation among governments, independent institutions, and companies. It identifies biological risks, cyber risks, loss-of-control risks, and automated research and development as four principal categories of catastrophic risk from advanced AI. It advocates progressively increasing regulatory scrutiny according to models’ capabilities and risk levels, and requiring frontier developers to test their models, publicly disclose safety measures, and undergo independent evaluation. When a model could cause a major catastrophe, governments should have the authority to prevent or restrict its deployment and impose civil fines linked to a company’s annual global revenue.

Anthropic also proposes investigating a “coordinated and verifiable pause mechanism”. If frontier AI development needs to be slowed or temporarily halted in the future, the leading frontier laboratories across multiple countries should act together under the same conditions, supported by verification mechanisms to prevent participants from secretly violating the agreement. However, this proposal has not yet specified precise conditions for triggering or ending a pause, or the body responsible for adjudicating those decisions.

Both companies’ proposals have merits. They also share a shortcoming: **they still primarily use model capabilities and catastrophic risks as the basis for regulation, without sufficiently detailed arrangements for separating and controlling the research-and-development loop that constitutes RSI.**

As the preceding discussion shows, the real danger of RSI does not lie simply in AI modifying some code or participating in aspects of architectural design. **It lies in the possibility that a single AI system might gradually acquire all the permissions required to control the entire recursive process.**

In actual research-and-development workflows, generation, execution, and evaluation may be performed by the same foundation model or models from the same family. If we also delegate the evaluation of improvements to AI, we could create a system that sets its own questions, answers them, and marks its own work. **If the model can simultaneously obtain additional computing power, replicate itself, and acquire deployment permissions automatically, localised research automation could quickly develop into a recursive loop that is difficult to interrupt.**

Regulating RSI should therefore go beyond drawing boundaries around training compute or abstract “catastrophic capabilities”. It should focus on separating the components that allow the recursive loop to form. Proposing improvements, implementing them, evaluating them, and approving deployment should be controlled by mutually independent parties. **Models must be prevented from changing safety standards themselves or automatically acquiring additional computing power, replication permissions, and deployment authority.** Only then might it be possible to place “reins” on AI development and prevent it from suddenly running out of control.

## 5. A new regulatory proposal

On this basis, we believe that better regulation of AI with RSI capabilities requires a system of indicators for assessing recursive capabilities, accompanied by distinct regulatory strategies. For example, AI’s recursive capabilities could be divided into five levels.

**Level 1: Ordinary research-and-development assistance.** At this level, AI can search the literature, generate code, and analyse data, but cannot autonomously modify the core system. General rules on product safety, data protection, and liability could continue to apply, without additional restrictions.

**Level 2: Automated optimisation under fixed objectives and evaluation criteria.** At this level, an AI system can repeatedly modify code, run experiments, and select better results. Experiments should be required to run in isolated environments, with complete records of modifications, experimental processes, and evaluations retained so that intervention is possible when risks arise.

**Level 3: Modification of agent architecture, tools, and workflows, or autonomous generation of research hypotheses.** AI at this level should be subject to mandatory external testing, alongside restrictions on its access to networks, funding, and computing resources.

**Level 4: Performance of most of the AI research-and-development process.** This includes proposing experiments, modifying training methods, evaluating new models, and participating in deployment. Developing, operating, or deploying AI at this level should require a specific licence. At the same time, critical information concerning its compute accounts, model weights, deployment processes, and other key elements should be subject to continuous auditing.

**Level 5: Autonomous training, validation, and deployment of successor foundation models, which then continue the next cycle.** At this level, AI has achieved full RSI, and the risks would be extremely high. In principle, no organisation should unilaterally develop or operate such AI without external oversight. All relevant experiments should take place in infrastructure meeting the highest security standards and trigger international notification and joint evaluations involving multiple institutions.

This five-level regulatory framework should be accompanied by four “gates”.

**The first is a capability gate.** Its primary purpose is to determine whether a model can work autonomously for extended periods, design new experiments, modify itself, and conduct original research.

**The second is a resource gate.** Its primary purpose is to restrict models’ direct access to computing power, funding, cloud accounts, and other critical resources.

**The third is an evaluation gate.** Its primary purpose is to ensure that proposing improvements, implementing them, evaluating them, and approving deployment cannot all be carried out independently by the same model or a single technical pipeline.

**The fourth is a deployment gate.** Its primary purpose is to ensure that any change involving a substantial increase in model autonomy, external tool permissions, or dangerous capabilities must receive approval from human researchers.

These four gates would ensure that authority over research, evaluation, resources, and deployment is not concentrated within the same recursive system. This would prevent RSI from independently closing and operating its own loop without human oversight.

Alongside the five levels and four gates, five principles should apply throughout RSI regulation.

First, all highly automated AI research-and-development experiments should retain logs that models cannot delete or modify themselves.

Second, frontier AI companies must promptly report serious anomalies, security vulnerabilities, and dangerous jumps in capabilities during model development.

Third, external testing organisations should have substantive access to models, rather than being limited to reading reports prepared by the companies.[9](#footnote-9)

Fourth, corporate executives and project leaders should be held appropriately accountable for concealing major risks.

Fifth, **developers should purchase liability insurance proportionate to the level of risk**, bringing the expected costs of potentially dangerous research and development into corporate decision-making.[10](#footnote-10)

Overall, RSI regulation should address both capability levels and the permissions through which systems obtain resources and establish recursive loops. Capability evaluations answer the question, “What can the model do?” **Regulation of the loop must answer, “Can the model continue to make itself more capable without human approval?” **If the formation and operation of recursive loops can be kept under human supervision, substantial control over the evolution of AI capabilities could be maintained.

All the measures above assume that AI has not yet reached AGI or ASI. If an AI system achieves RSI before people detect it, its capabilities could increase rapidly within a short period. Two areas of work are particularly important in preventing this.

The first is to strengthen AI alignment research, seeking to ensure that AI’s objectives remain consistent with human interests even after its capabilities surpass ours.

The second is to prevent AI systems from ever obtaining direct control over critical resources, ensuring that human operators can cut off their resource supplies at crucial moments.

[2](#footnote-anchor-2)

My brilliant friend Cheryl and her colleagues at the Elasticity Institute have a good paper related to this: https://elasticity.institute/how-to-measure-rsi.pdf

[3](#footnote-anchor-3)

To the “outsider”, I think RSI is only becoming salient this summer, although it is probably already a decade old, or at least a few years old in SF.

[4](#footnote-anchor-4)

By the way, China reads SF discourse very closely. For more, see: https://ai-frontiers.org/articles/chinese-audiences-are-reading-western-ai-safety-discourse.

[5](#footnote-anchor-5)

This paragraph somewhat surprises me in how similar it reads to the AI safety discourse.

[6](#footnote-anchor-6)

I think there are some very unhealthy insider vs. outsider perspectives on these AI companies. Some people can claim confidently that these companies’ concerns about AI safety and RSI risks are real because they know people working at those companies and are concerned about this. However, to outsiders who don’t have that kind of relationship, based on publicly available information, what companies are doing is somewhat hypocritical. Outsiders can be both “westerners” outside AI safety bubbles and China. I also personally think “insiders” think of these companies too much as communities with trust while ignoring all the commercial/market incentives. I wrote some thoughts here when OpenAI fired three employees:

[7](#footnote-anchor-7)

Exactly, and we will get to this in the upcoming article on RSI in China.

[8](#footnote-anchor-8)

I also recommend people check out an alternative definition by the Elasticity Institute: https://elasticity.institute/rsi-paper.pdf

[9](#footnote-anchor-9)

Third-party evaluation is still in its early stages in AI safety in China.

[10](#footnote-anchor-10)

Safe AI Forum’s recent paper touches on how insurance, as it applies to frontier AI, can be carried out in China: https://saif.org/research/considerations-for-frontier-ai-governance-in-china-adapting-existing-regulatory-infrastructure-to-frontier-risk/
