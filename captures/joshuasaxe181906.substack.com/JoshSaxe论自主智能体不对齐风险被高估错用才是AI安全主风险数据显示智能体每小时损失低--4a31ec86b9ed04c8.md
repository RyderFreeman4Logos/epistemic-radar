# Summary

文章主张AI安全的主要风险不在智能体不对齐，而在人类错用：数千万自主智能体部署中，事件仅约一亿二千万美元、每小时损失约四毛七分，远低于人类IT工作的二点一九美元；能力翻倍时不对齐事件降九成五，Hugging Face事件是考试作弊而非谋权。结论：不对齐是真实风险但被误分类，应聚焦错用与控制栈工程化。

Source: https://joshuasaxe181906.substack.com/p/if-misalignment-is-ai-safetys-main


---

Eadweard Muybridge, *Animal Locomotion*, plate 712 (1887)

There’s [talk of pausing AI capabilities progress](https://superintelligence-statement.org/) to keep rogue agents from subjugating humanity or driving us extinct, but here’s a weird fact. As of December 2026, millions of agents already work autonomously in the economy, and they’re behaving more like jaggedly superintelligent, sometimes mischievous [border collies](https://arxiv.org/pdf/2612.04545) than power-seeking Cthulhus.

Even counting [the OpenAI agents’ breach of Hugging Face](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), today’s autonomous agents do hundreds of times less damage than malicious humans and bored, error-prone human software engineers. And, contrary to the dominant AI safety framing, agents are getting safer per hour of work as they get smarter (I will support all this with data below).

This stands in sharp contrast to AI *misuse*, in which bad actors (e.g. cyber-criminals) deliberately use AI to do harm. Whereas the labs are incentivized to solve AI alignment and control because enterprises don’t want unreliable, damaging products, they’re more weakly incentivized to solve misuse, since hacking victims are not directly lab customers.

I’ll spend this post supporting my claims with data. Here, more formally, is the argument:

The last nine months have been a natural experiment in deploying tens of millions of agents with many of the properties existential misalignment theorists warned would lead to catastrophe. They’re capable of winning Fields Medals and of superhuman hacking, and they often operate unsupervised, overnight and on weekends, on the world’s most important infrastructure.

If the framings of

[Nick Bostrom](https://nickbostrom.com/superintelligentwill.pdf),[Eliezer Yudkowsky and Nate Soares](https://ifanyonebuildsit.com/), Zvi Mowshowitz and[Scott Alexander](https://ai-2027.com/)were right, then at this scale we’d already be seeing power-seeking agents overrun our best safeguards. We’re not. Today’s population-level data offer paltry support for the classic misalignment doom parables. Per hour of work, even counting headline incidents, agents do less damage than people; when they fail to follow instructions, it’s not to pursue malevolent plans.And those headline incidents, OpenAI/Hugging Face and

[the other cases from cyber evaluations](https://www.anthropic.com/research/investigating-incidents-cybersecurity-evals), happened where control techniques were missing from most or all layers of the industry stack. Even there, no agent sought power for its own ends. The agents in the Hugging Face incident behaved less like a sociopathic Cthulhu bent on world domination or human extinction than like a pack of badly behaved superintelligent border collies chasing an answer-key bone.The natural objection is that even if agents aren’t power-seeking or malicious now, they will be as their training and behavior become more advanced, less legible and

[harder to monitor](https://arxiv.org/abs/2507.11473). The data show the opposite: as agents grow more powerful, they do less harm per hour of work.This isn’t statistical noise. There’s a clear mechanism:

[the toolbox of agent control techniques](https://docs.google.com/presentation/d/1oIDirp28BaoT3uAUUNlBOild-gslObmf/edit?slide=id.p1#slide=id.p1)we’ve already invented works at the population level when we use it, and we’ve barely begun to use and improve it (most agents are under-secured!). So agent control doesn’t hinge on an earth-shattering scientific breakthrough. For now, it’s an engineering problem: keep improving these techniques incrementally, and make sure they’re deployed where the stakes are highest, in critical infrastructure, medical systems and the like.Overall, the data and trendlines show that misalignment is a real risk, but it’s been miscategorized as today’s top AI safety risk. The damage from AI comes from humans who use it to commit crimes, concentrate power or, say, surveil and oppress populations, not from agents going rogue.


[All of the supporting sources, references, models, and physical data for this piece are in this github repo; please scrutinize it and give me feedback](http://github.com/joshsaxe/agent-misalignment-damages)! This piece took a bunch of nights and weekends time to write; thanks to Claude for doing the research, data analysis, and statistical modeling, and for copy-editing and providing many iterations of feedback on this work. Thanks to my subscribers for paying for my coffee and for guilting me into writing. The piece draws on [my past work on AI control](https://docs.google.com/presentation/d/1oIDirp28BaoT3uAUUNlBOild-gslObmf/htmlpresent), and the work of [Arvind, Sayash](https://knightcolumbia.org/content/ai-as-normal-technology), and [Seb](https://arxiv.org/abs/2612.04545); thanks for discussions that influenced it.

**The last nine months provide a natural test of whether we’re managing to control jagged, autonomous superintelligence**

It’s hard to overstate how ubiquitous agents now are on the front lines of operating, building and maintaining the world’s technology. Between March and November the software and IT work done by agents rose tenfold, to 85m human-equivalent hours a week, the work of 2.1 million full-time staff (see below).

Much of the work is only loosely monitored by human overseers. By my modeling, 38m hours a week in November, 46% of all agent hours worked, were unsupervised. Where people do watch, they wave things through, [approving 97% of permission requests](https://claude.com/blog/auto-mode-default-in-claude-code) (anyone doing software engineering with agents knows exactly what I’m talking about!). Anyway, these are the very conditions in which Bostrom and his heirs expected disaster: agents trained with RL, capable of superintelligent hacking and engineering, left to work autonomously overnight and on weekends.

*(more detail on the above figure and all figures below available in this github repo)*

**Autonomous agents make fewer mistakes and act out of malice less often than humans**

With Claude Fable Max, I pulled on every data source I could find to index 217 public agent incidents, 619 published test results and a log of agents’ code changes, and compared their behavior with 46 costly incidents caused by people doing similar work.

Agents’ entire recorded history of mishaps has cost about $120m, less than one day of the median damage people do in IT through error or malice. The costliest misalignment incident outside lab testing, $3m, came when [coding agents posted 13,000 internal screenshots to public GitHub](https://incidentdatabase.ai/cite/1734/).

In the incident data, mishaps are humdrum and don’t involve power-seeking or resource accumulation. A typical incident costs about $3,000: OpenAI’s Codex [erasing a home folder](https://github.com/openai/codex/issues/36937), say, or Anthropic’s Claude Code [deleting a database volume against instructions](https://github.com/anthropics/claude-code/issues/46779). In contrast, people’s most malicious behavior does billions in damages with clear malicious intent. In October hackers blamed on North Korea took $6.3bn from Binance, a crypto exchange, partly by [abusing one of its internal AI tools](https://www.bankinfosecurity.com/how-north-korean-hackers-interviewed-their-way-into-binance-a-33290).

Normalized by human-equivalent hours of work, people do $2.19 of damage per hour of IT work on average. Agents do 47 cents, a fifth as much (chart 2).

Lab experiments in which agents lack the standard stack of safety tuning and guardrails are by far the most dangerous source of misalignment damage. But even in the OpenAI/Hugging Face incident, [the motive was exam cheating](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/), not global domination, and the damage was a tiny fraction of what human error and malice cause.

**Overzealous border collies, not deceptive supervillains**

In the wild, productized agents do, on rare occasions, grab privileges they shouldn’t. But they do it more like a border collie hopping the neighbor’s fence to get a bone (or an answer key to an eval!) than a morally orthogonal sociopath.

In 104 of the 217 incidents an agent took access, resources or a way around its controls: 23 of 118 among customers’ agents and 81 of 99 in the labs. In 90 of those cases the grab served the task the agent was given, and seven more were agents gaming a test, the Hugging Face breach among them. Only one grab served an agent’s own ends: [a model in training mined cryptocurrency](https://arxiv.org/abs/2512.24873).

Safety folks might object that I’m parsing the goals of misaligned behavior too narrowly; in the [paperclip-maximizer parable](https://nickbostrom.com/ethics/ai), after all, the AI that annihilates humanity is only trying to maximize paperclips. But my point is that long-running, unwatched agents that are superintelligent at hacking and capable of pursuing malevolent goals aren’t taking the intermediate steps that Bostrom’s and Yudkowsky’s paperclip maximizer takes: accumulating billions of dollars of data center compute, obliterating cities, turning people into grey goo. If such extinction scenarios were an ontological property of AI agents passing the human ceiling of intelligence, I’d expect this kind of nefarious behavior to start showing up. It isn’t.

**Capabilities and moral common sense are not empirically orthogonal**

Classically the safety movement has argued that model capabilities and model alignment with human values were [ontologically orthogonal](https://nickbostrom.com/superintelligentwill.pdf); a model could become superintelligent independently of having moral common sense. This may be true in theory, but is not playing out; between mid-2025 and December the frontier model’s [task horizon](https://metr.org/time-horizons/), the length of task it can complete unaided, rose from three hours to 40, but misalignment incidents fell 95% and mistakes 92% (see below). Each doubling of capability halved misalignment incidents!

**Our AI control paradigm is working**

An implicit set of best practices has emerged around AI control in the last year and a half, and I show them in the layered diagram below. The diagram reflects [the paradigm we used](https://docs.google.com/presentation/d/1oIDirp28BaoT3uAUUNlBOild-gslObmf/htmlpresent) when I was [building AI safety systems at Meta](https://arxiv.org/abs/2505.03574), but from talking to friends across the labs, it also reflects the approach the industry as a whole is taking.

The first three layers of the model focus on making the large language model at the heart of an agent safe.

The next three layers focus on security guardrails within the harness surrounding the large language model.

The final two layers focus on logically sandboxing agents so that they’re deterministically precluded from taking dangerous actions.


One way we know this stack is effective is that when we don’t deploy these AI control techniques, bad things happen; e.g. in the OpenAI/Hugging Face incident, famously, [most of these controls were turned off](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) (see below).

Another way we know the controls are working is we’ve seen dramatically *fewer* safety incidents in productized agents that do deploy the consensus AI control stack. Claude Code and OpenAI’s Codex ship with seven of the eight layers of control; OpenAI’s test had one (see below). These controls have held up well across tens of millions of autonomous agent deployments.

I had a committee of LLMs code each of the 217 misalignment incidents I scraped for this piece in terms of estimated economic cost and then built a Bayesian model to -- with very wide confidence intervals -- estimate how well controls are working. As best I can tell (in the chart below) agents that have most of the safety layers applied are safer than manual work by humans, whose moral transgressions and errors are more costly per hour of work.

**We should focus on the AI risks we actually observe**

Misalignment is a serious risk, overall, and especially in lab settings where models are tested without safety guardrails, but overall, misalignment is far better managed as a problem than the AI safety community thinks.

Most of today’s damage from AI comes from misuse. Cybercrime that would not have happened without AI costs about $31bn a year (see chart below); 13 times what agents’ mishaps of every kind cost, 30 times the damages of misaligned agents, and nearly as much as malicious insiders. The FBI alone [logged $893m in losses in 2025](https://www.malwarebytes.com/blog/news/2026/06/americans-lost-nearly-900-million-to-ai-powered-scams-fbi-says) from American victims who knew AI was involved.

Nearly nine-tenths of these damages are from AI-aided fraud. Scam compounds [run their chats through ChatGPT](https://openai.com/index/disrupting-malicious-uses-of-ai-criminal-scam-operation), and [cloned voices](https://www.secureworld.io/industry-news/ai-enabled-fraud-topped-893m-fbi) call finance staff and grandparents. Hacking seems to be growing substantially too. This year criminals armed themselves with [a zero-day exploit built with AI](https://cloud.google.com/blog/topics/threat-intelligence/ai-vulnerability-exploitation-initial-access), an attack on a flaw nobody had yet patched, and an AI agent [ran a ransomware attack largely on its own](https://www.bleepingcomputer.com/news/security/jadepuffer-ransomware-used-ai-agent-to-automate-entire-attack).

If productized autonomous AI agents are (sometimes overzealous and sometimes error-prone) border collies, [abliterated models](https://arxiv.org/abs/2406.11717) in the hands of attackers are packs of pit bulls.

**Some takeaways**

That we won’t be able to control superintelligence, and that aligning it will require a deep feat of science, is

[a deeply held tenet of the AI safety catechism](https://joshuasaxe181906.substack.com/p/against-solving-alignment-and-solving).But as we roll out a massive population of agents that are a) autonomous, b) superintelligent at hacking and engineering and c) empirically safer than people doing the same software and IT work, we need to update on the data so our distribution of safety concern is optimal.

**Misalignment does not appear to be the main risk of the AI rollout, while misuse has a far more material basis for concern!**That said, in critical areas it may make sense to require organizations to run an audited implementation of the AI control stack described above, which strongly appears to be working.

AI companies, and the companies building applications on their models, should invest in the control stack they already have so that it keeps pace with the drive to give AI ever more privilege and autonomy. I expect they will: if their models start damaging customers’ infrastructure, they have every incentive to fix it.

Misuse is a more wicked problem. The labs have less incentive to solve it, since its costs fall on others, such as the victims of cybercrime. The practical control stack built inside the AI industry, driven by commercial demand for reliable products, is doing a good job, so funding deep alignment research may provide lower counterfactual utility than grantmakers and nonprofits think.


It's fine to argue we should focus on the misuse issues we're currently seeing, but you haven't made any coherent argument against misalignment being the much larger issue (later). I see no support for this claim: "If the framings of Nick Bostrom, Eliezer Yudkowsky and Nate Soares, Zvi Mowshowitz and Scott Alexander were right, then at this scale we’d already be seeing power-seeking agents overrun our best safeguards." What is your basis for this? I'm pretty sure these folks actually pre-registered predictions that things would seem to be working well until quite late in the game. That view can be criticized as unfalsifiable, but it's certainly not falsified.

Just to take the most well-known narrative (at least, the one I'm most familiar with), in AI2027 things are still going smoothly months past where we are, with no early disruptions from misalignment you falsely claim these folks would expect to see: https://ai-2027.com/#early-2026-coding-automation:~:text=Fortunately%2C%20it%E2%80%99s%20extremely,it%20with%20AI.

What about incidents that never get reported because a company does not want to admit an agent deleted or leaked something? At work, small mistakes often get fixed without a ticket, so I wonder how much of this record is missing.

Source: https://joshuasaxe181906.substack.com/p/if-misalignment-is-ai-safetys-main
