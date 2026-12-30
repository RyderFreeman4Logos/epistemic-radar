# @shao__meng
**meng shao**

Source: https://x.com/shao__meng/status/2075019807276281992?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @shao__meng (meng shao)

- ID: `2075019807276281992`
- URL: https://x.com/shao__meng/status/2075019807276281992

推荐 Addy Osmani 最新分享「Own the Outer Loop」

Agent 可以写代码，但工程师必须守住边界上的决定与后果！

过去一年，大家谈 harness、loop、fleet、software factory，话语越来越“工厂化”。Osmani 的判断是：真正该守住的，不是内环执行，是外环问责——谁能说清改了什么、为什么安全、错了怎么办。说不清，组织就不会真正把关键系统交给你。

模型越强（Claude Fable 5、GPT-5.6），这点越关键：杠杆越大，义务越大。

三个关键词
· Quality（质量）
放行前装上的检查：测试、类型、沙箱、审计、监控。它们产出证据，不是感觉。
· Verdict（裁决）
进入依赖系统前的最终决定：放行、拦住、改道、收窄、加护栏，还是直接拒绝。
模型可以写台词，裁决必须是人的——“挂我名字的内容，我来拍板”。
· Answerability（可交代性）
有人追问时，你能讲清为什么。长时程 agent 会做大量中间决策，很多追不到原始 token；若不把可交代性写进系统设计，事后重建决策链会贵到做不起。

一句话：质量产证据 → 证据支撑裁决 → 裁决必须可交代。

系统分层：他怎么画这张图
· Model：引擎
· Harness：车——工具、记忆、权限、沙箱、测试、可观测、恢复
· Loop：调查 → 实现 → 验证 → 再来；且“做完”由独立检查判定，不是模型自说自话
· Factory：很多 loop 并行；agent 在里面干活，人在边界上做决定

边界内外各干一件事：
· 里面是 capability：调查、实现、验证、回报——模型已经能做
· 外面是 agency：决定、核实、批准、承担——仍属人

所以不是“人退出工程”，是人从内环执行，挪到外环治理。

为什么现在特别急
数据指向同一缺口：
· 生成变便宜（Sonar：约 42% 提交已是 AI 生成或显著辅助）
· 稀缺的是审查、验证、理解、维护
· 生成速度跑赢了控制速度 → trust–verification gap
· GitLab：治理常发生在代码已写出、风险已吃下之后——控制权已经丢了半截

他的提醒很实在：很多人嘴上不信 AI 代码，却没把这种不信写进验证流程。这比盲目信任更危险。

人该站在哪
人不需要卡在内环每一拍。人该在：
· 约束环：输入、架构、指令、不变量
· 抽样环：抽多少、看什么
· 审计环：留什么证据、审计是否有效
· 所有权环：生产边界上哪一段归你

Agent 可以产出超过你能逐行看完的量。稀缺资源是带质量信号的人类判断。Quality 在这里被说成 back pressure（背压）：不是给 agent 最大自主，是给到你还能拦住、调节、核查、保住人的判断力。

三个隐性成本
1. Cognitive surrender（认知投降）
把 agent 输出当成自己的答案，连带责任一起吞下。Wharton：AI 错时，近四分之三的人仍接受，且更自信。
2. Cognitive debt（认知债）
理解力被掏空。Anthropic RCT：靠 AI 写代码的人，理解测验低约 17 个百分点（50% vs 67%）。时程越长，债滚得越快。
3. Orchestration tax（编排税）
Agent 能并行，人的注意力不能。纠偏、分拣、排序、先验硬约束——这些没法全自动化。

Brownfield 尤其险：要审计的行为往往不在代码里，而在伤疤里——历史事故、潜规则、数据怪癖、runbook。

品味、Alpha、Decay
当谁都能做时，选做什么更值钱。
· Alpha：高价值一手
· Decay：人人会的套路，会平台化
· Taste：证据还没齐时，先感到风向在变

工程上的下一步：把品味操作化——命名、用 critique 练、把理由写清楚。职业优势从“会做任务”，上移到：教会、系统化、决定何时做、并对结果负责。

他分得很干脆：人人都能是 developer；engineer 是更严的纪律——推理、约束、权衡、风险、问责。

工厂的十二根柱子
Brownfield 才是规模化的真战场。要把隐性知识变成显式约束，跨团队、跨代际保持一致，落成测试与规格，并绑到客观证据上；失败要能反哺学习。

自动化会制造新瓶颈——而这恰恰是值得人去拥有的瓶颈：从“能不能做”变成“该不该存在、能不能交代”。

操作模型可以概括为一句：
建工厂；保持运转；让工作可读、可验、有主。

![image](https://pbs.twimg.com/media/HMvzeZ_aYAAv5t3.jpg?name=orig)

> **Quoted reply chain (quote depth 1/10): @addyosmani/2074927530482835916**
>
> #### Q1 @addyosmani (Addy Osmani)
>
> - ID: `2074927530482835916`
> - URL: https://x.com/addyosmani/status/2074927530482835916
>
> ## Own the Outer Loop
>
> In the past year, the conversation around agentic engineering has moved to harnesses and loops, fleets and software factories. My 2c is engineers need to own the outer loop - the accountability for these systems. This only gets more true as powerful models like Fable and GPT-5.6 become available.
>
>  
>
> Agents have leverage, and leverage creates obligations. Someone must be able to explain exactly what changed, why it was safe, and what will happen if they're wrong. Otherwise, their actions can't be justified. Which makes it unlikely their organization will ask for them in the first place.
>
> And so I want to talk about three terms. The first, Quality, refers to all the checks we install before we let the system loose. Those checks produce evidence, and from that evidence we derive a Verdict. 
>
> The second, Verdict, refers to the final decision we make before work enters our dependent system: I'm the line-producer of this content. I run the team whose work is shipped under my name. The model may write the line, but the Verdict is mine. The work of my team will not enter our dependent systems without my decision. A Verdict is the production decision: should we ship, block, redirect, narrow the response, add a guardrail, or reject outright?
>
> The third, Answerability, refers to the guarantee that if someone asks, I can explain why. 
>
> To say this another way: our agent (which I define as a model plus a harness of files, tools, memory, skills, sandboxes, permissions, observability, and recovery) is what runs our loop (which I define as investigation, implementation, verification, and repeat). And it's what creates our software factory.
>
>  
>
>  
>
>  
>
> And at the heart of that factory is a careful boundary between what's inside the system and what's outside it. Inside the system: we collect inputs (from the product team's intent, or knowledge of previously shipped work, or of recent incidents, or of specific feedback from users). The agent loop investigates the task, implements a plan, and verifies the result. Then, evidence crosses that boundary. A human, who owns the dependent system, sees the evidence and decides whether to proceed.
>
>  
>
> And that, friends, is the shift we're trying to make. Before, our agents were doing the inner loop of the execution loop. Now they run the inner execution loop. Engineers own the outer loop.
>
>  
>
> Inside the system, there's really just one kind of thing our agents are doing: capability. The capability to investigate tasks, implement plans, test their results, and report back. That's the capability of a model. And as we've said, that future is already here.
>
> Outside the system, there's a single kind of thing: agency. The agency to decide, verify, approve, and own.
>
> We're still talking about code, you see. It just needs to live in a place and be performed by people who know what they're doing.
>
> The potential for AI code is no longer marginal. In a Sonar 2026 survey, we asked teams about the share of their commits that were AI-assisted. It was small but non-trivial. And several of the respondents said they expect the share of AI-assisted commits to grow substantially. Sonar's 2026 State of Code report found that 42% of committed code was AI-generated or significantly AI-assisted, with expectations for that share to keep growing rather than plateauing.
>
>  
>
> Creation, in other words, is getting cheaper. Scarcer resources are review, validation, understanding, and maintenance.
>
> We moved the speed of generation faster than we moved the speed of control. And so we have a trust-verification gap. A lot of people we talk to still express some degree of distrust in AI code. Yet fewer of them seem to consistently build that distrust into their verification processes.
>
>  
>
> And that's a dangerous place to be in. We're going to need cheaper, clearer ways to verify the trustworthiness of AI code.
>
> If you look at the GitLab June 2026 report, you'll see that governance questions have shifted. GitLab's June 2026 AI accountability research shows that review and validation are the current bottlenecks when using AI and, more worryingly, that governance usually happens after code creation, after we've accepted the risk and lost control over ownership. Today, it's not just about control. It's about what constraints we set on the system. It's about how we'll check the work with evidence, and how we'll hold teams accountable. It's about who will own what part of the AI lifecycle.
>
>  
>
> So the final distinction in this series is between process and quality. Quality is the concept of back pressure. We mean it literally. We don't want to grant our agents as much autonomy as they can possibly exercise. We want to grant them just enough autonomy that we have enough back pressure to stop them, regulate them, check their work, and ensure our humanity.
>
> Ordinary engineering holds up a lot of signals that indicate that the work being done is doing the right thing. Type checks, tests, hooks, sandbox limits, audit logs, monitors. Our engineering systems are full of these kinds of signals, and they're designed to provide enough back pressure to keep the system honest.
>
> And so as long as our agents are emitting these same signals, we can trust our ordinary engineering to provide appropriate back pressure.
>
> Trusting our systems doesn't mean we don't want a human in the loop. It just means that the human doesn't need to be in the inner loop. We want them in the constraints loop (what inputs, architectures, instructions, or invariants should we set?), the sampling loop (how much output should we sample and review?), the audit loop (what evidence should we keep and how do we make sure our audit log is effective?), and the ownership loop (what part of the production boundary should we own).
>
> But the human doesn't need to be in the inner loop.
>
> The agent can ship more than you can review.
>
>  
>
> And the scarce resource is your own core human judgment, informed by quality signals like logs or tests.
>
> The AI June 2026 report shows that, in the experimental setting, agentic delegation along hour-scale time horizons is essentially here. The work by OpenAI this year on agents and the future of work was a great source for these ideas. So we need to start thinking about how to establish this ownership boundary, as our systems start shipping more than we can review.
>
>  
>
> And that's where the answerability comes in.
>
> Because with long-horizon agents, the decisions made over hour-scale time horizons are just that - decisions. And not all the decisions are going to be recorded. You can't trace them all back to input tokens. If all you're doing is trusting that the output you get is the correct choice for the problem at hand, the hundreds or even thousands of human hours of work you're going to need to reconstruct the chain of decisions that lead to it become impossible. And so, again, answerability becomes something that must be at the core of our system design.
>
> ## Three hidden costs
>
> And there are three hidden costs:
>
> Cognitive surrender ~ blindly accepting what AI gives you. When you delegate work to an agent, the work itself may appear to be the work of the agent. But it's actually your work. It's your reputation. It's your responsibility. And it's your software that suffered the defects in the output. And it's your software that needs to be changed to reflect that output. So the agent's output becomes your answer. And with it comes all the accountability. The Wharton study that put this together is reassuring when the AI is right. But when it's wrong, the news isn't great. When the AI was wrong, nearly three-quarters of people accepted it anyway, and felt more confident than they would have without the AI.
>
>  
>
> Cognitive debt ~ erosion of your understanding and memory of how to solve problems. When you delegate work to an agent, you're offloading all the thought work to the agent. And while thinking it all out yourself takes time and energy, thinking it out on a massive codebase takes resources that aren't available when you're trying to run up the learning curve. So the output you get is often unattainable by you. And the longer the time horizon of the agentic planning, the bigger the gap between the code the agent produces and your understanding of it becomes. The gap compounds. The debt accumulates. And the cost of climbing the learning curve grows almost exponentially. There's a randomized controlled trial from Anthropic looking at whether engineers who lean on AI to write code understand it as well as engineers who write it themselves. The conclusion was gloomy: on a comprehension quiz, the engineers who worked through AI scored seventeen percentage points lower than those who didn't, 50 percent versus 67 percent.
>
>  
>
> And then there's the orchestration tax ~ its easy to spin up lots of agents now, but your cognitive bandwidth doesn't parallelize in the same way. Steering your agent away from the worst behaviors, sorting the work the agent produces to identify the ones that need your attention, directing it to focus on the work you care about first, verifying your most important constraints and your most dangerous assumptions before you let it run…
>
> All of that takes work, and it can't be automated.
>
> There's no substitute for human judgment.
>
>  
>
> Brownfield systems are especially dangerous here, because the system behavior you have to audit doesn't live in the code. It lives in the scars.
>
> Fixes? Make attention the priority in your architectural decisions. Use worktrees, scopes, and evidence to reduce the coupling between your initial plan and the work that emerges from it. Time-box the effort to resolve unactionable steps. And make change in your software strictly an opt-in permission.
>
> Alpha, decay, and taste: these are the three core patterns that shape careers and performances across domains.
>
>  
>
> Alpha is the lead part taken up by the highest achiever in the competition, when you're playing your highest-value game move. Decays are established patterns that everyone learns through repetition and watching others (plateaus, if you like). Taste is the earliest we can sense the lead in an alpha or the change in a decay. It's our judgment of what's coming before we have any evidence that anything is happening. Paul Graham's point is that when anyone can make anything, choosing what to make matters more, and Mitchell Hashimoto's definition is the operational one: making high-quality qualitative judgments where no objective metric exists yet. From now on, taste drives everything: alpha shifts are taste changes. And decays fade out because we start to taste something different.
>
>  
>
> Next step? Operationalize your taste. How? Give it a name that reflects what you're trying to move from limbic to conscious. Practice it in critique and examples. Make its rationale explicit.
>
>  
>
> And keep making the move that delivers the most durable competitive advantage in your industry. What's that? Keep moving the edge up from just doing the task to teaching it, systematizing it, deciding when it should be done, and owning the result.
>
>  
>
> Everyone is a developer, but not everyone is an engineer. Engineering is what a developer turns into when they embrace a work discipline that is more strict: thorough and logically sound reasoning, consideration of constraints and tradeoffs, recognition of risk and exposure, and practical accountability.
>
>  
>
> In the future, people will leave the administrative work of engineering and embrace new roles that emerge as engineering becomes more demanding. Roles that are un-bundled from the spirit of craft but make clear what each person does. There will be those who prototype. Those who build. Those who sweep. Those who grow. Those who maintain.
>
>  
>
> The humans hold the edge of the system in the other direction, too. Increasing the alpha in the other direction: choosing what is worth doing, defining the constraints within which it should be done, deciding if the evidence is sufficient to proceed, and caring for the result. Whether it's a single team or a hundred teams, this is the edge that only humans can hold.
>
> Accountability will scale the factory. Like attention and taste, accountability is also one of the three dualities that makes everything work. Without accountability, there are no rules. No wrangling with questioners. No trade-offs. No risks. No safety nets. If nobody owns the consequence of a decision, then high agency can only bring chaos.
>
>  
>
> The half-life of an edge is one release, but the half-life of a signature is a career. A signature is your name on the work, such that you feel you can stand behind what was shipped. Skills get you leverage; accountability turns leverage into trust.
>
>  
>
> Only people can choose. Only people inherit consequence. Agents can be asked to choose, route, merge, and escalate safely inside a policy, but they cannot inherit the consequences.
>
>  
>
> Every codebase should perhaps come with some kind of accountability contract that explicitly states the checklist that was understood when the change was accepted, the evidence that went into the decision, who was accountable for the change, and the system status after the change was blocked. Just like:
>
> - Your attention and taste
>
> - Your evidence, verdict, and ownership
>
> - Your alpha, decay, and taste
>
> ## High agency
>
> In a typical agentic workflow, high agency is the art of knowing when to delegate, when to inspect, when to stop, and when to own the result of a process. The ladder of agency runs from low to high: flag a potential problem, investigate it, execute against it, diagnose it, propose solutions, recommend fixes, and resolve the issue. A high rung on the agency ladder is discernment: found it, it's not worth fixing, moving on.
>
>  
>
> ## The twelve pillars that hold up the software factory
>
> Brownfield is the frontier for factories that hope to scale. All those clever little innovations may not feel like much yet, but the production environment is a lot. When building an entirely new system, it's much easier to plan and implement sufficient back pressure mechanisms because you have full control. When you're adding intelligent agents to a legacy system, however, it's another matter entirely.
>
> Legacy systems include the entirety of production behavior, future expectations from customers, migration histories, release and budget cycle durations, unspoken assumptions, edge cases, data weirdness, runbook procedurals, and all the scars that accumulated without the will to care for the system.
>
> To be a steward of brownfield requires a form of durable engineering. Work has to be done to turn implicit knowledge into explicit constraints, keep it coherent across teams and through generations, formalize that knowledge into test procedures and functional specifications, and tie that knowledge to objective evidence. All while ratcheting failure into more learning. Because if the system doesn't get the care it has always received, everything will come crashing down.
>
> ## New Work is Real Work
>
> The work will get more interesting as you scale. Because when everything else is built, people will want to build new things. They'll want to employ the alpha and taste they have developed through their craft to design new loops that can be grafted onto the software factory. Or they'll want to build greenfield systems that employ all the knowledge of the software factory to one elegant, well meaning, principled effort. They'll want to design and implement new forms of evidence that will rise to the level of verification for the new systems. They'll want to take care of brownfield systems that are now so complex they need dedicated attention. They'll want to design and manage new back-pressure mechanisms. They'll want to design new agents. And they'll want to build agency.
>
>  
>
> And, as they do, they'll come to see that all this is real work. That's a good thing.
>
> Automation creates bottlenecks. Bottlenecks in production that are worth owning. Because automation gives us control over industrial scale. But there's also new bottlenecks that arise from industrial scale. The bottleneck moves from "can we build this?" to "should this exist, can we answer for it?"
>
> What I'm suggesting is a practical operating model for scaling agentic engineering. There's inner and outer loops. The inner loop is where the work is done. Loops are designed to be as independent as possible. Put all quality assurances and verification inside the loop. Once you've designed and validated the loop itself, the only thing you have left to do is to grant autonomy by putting in place a back-pressure mechanism that acts to control the rate at which the loop is run and its scope of operation. And put humans in their rightful place, on the right decisions. Don't treat understanding as a hand-off or a release gate, but rather as a point of decision where humans are primed to provide their insight. And then for every artifact that exists and is fed back into production and into new teams and engineers, leave behind better artifacts.
>
> Build the factory; keep the lights on; make work legible, verifiable, owned.
>
> An agent can write it. But before it reaches users, someone must explain why it should exist, why it's safe enough to be part of production, and what they will do when it is wrong.
>
> That is agentic engineering at the outer loop - that is the work now.
>
> Pangram has scored this article as 100% human written: https://www.pangram.com/history/ae6caccc-b70f-4336-a019-5c3411516871
>
> Source: https://x.com/addyosmani/status/2074927530482835916
>
