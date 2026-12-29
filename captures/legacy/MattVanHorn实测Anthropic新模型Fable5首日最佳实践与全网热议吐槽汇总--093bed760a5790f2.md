# Summary

Matt Van Horn 实测 Anthropic 新模型 Fable 5，总结首日最佳实践：任务目标化、编排架构、成本控制、视觉输入与商业应用，并汇总全网热议与吐槽。


---

# @mvanhorn
**Matt Van Horn**

Fable 5 is one day old. I ran /last30days on it five times, 865 items across Reddit, X, YouTube, TikTok, Instagram, Hacker News, and Polymarket, while running the model myself the whole time. Here's what survived day one: the best practices, with receipts, and the funniest things the internet said.

## 1. Give It a Harder Job Than You Think You Should

The official playbook is two words: aim higher. Hand Fable 5 tasks harder than what you gave prior models, let it interview you before executing, and strip the over-prescriptive scaffolding out of your old prompts, because the numbered babysitting steps now degrade output. I tested this on day one and it's real. State the outcome, get out of the way. And never ask it to echo its internal reasoning, which trips refusals per the official guide.

Which makes the funniest comment of the launch even better. On Alex Finn's "I'm speechless" video (115K views in a day), 151 likes:

> Buddy said it's a mythos level model then proceeded to create a todo app and a snake game like a good boy

> - mousepaddd, YouTube

Everyone got told to aim higher. Everyone made a snake game.

## 2. Set Goals, Not Steps

The biggest workflow change in the corpus: stop walking the model through tasks and start stating destinations. Anthropic's own Claude Code team says Fable 5 moved their work "from micro-managing tasks to high-level goal alignment," with a new /goal command for continuous operation.

One catch, per Simon Willison's "slow, expensive and capable" review: it often keeps working until stopped. Write a hard stop rule into every long run, a budget cap, a time cap, or a done condition.

The community immediately found the logical endpoint:

> /goal make 1 million dollars, make no mistake

> - FreqtradeFR, YouTube, 92 likes

## 3. Run It as an Orchestrator, Not a Worker

Everyone landed on the same architecture within 24 hours. @Steve8708's verdict: Fable is "a step smarter than GPT 5.5 and Opus" and "needs less babysitting than any other model out there," but "slow and expensive as hell - best used as an orchestrator of cheaper models." @aplomb2's routing: Fable plans, Sonnet implements, Haiku tests. Half your agents build, half verify, and the verify pass gates the commit.

The launch receipt is absurd on its own: Stripe pointed Fable 5 at a 50-million-line Ruby codebase and shipped a one-day migration a full team had scoped at two months, per Anthropic's own announcement.

And the definitive write-up of what happens if you skip the routing advice:

> "mom how did we get so poor?" "your dad ran claude fable 5 subagent workflows with no spend limit"

> - @amirmxt

## 4. Work the Effort Dial, Medium Is the Sleeper

Effort is the dial that matters, and the community mapped it inside a day. Web Dev Cody found Fable on medium effort beats Opus 4.8 on high and max while using fewer tokens. The cheap setting of the smart model beats the max setting of the cheaper one. @TomokiSaito0920 burned $2,000 of usage learning the other end: pin xhigh for serious agentic work, skip ultracode, which ate 10 percent of his 5-hour window in 5 minutes. And know that Fable counts as double usage on paid plans. As chantals_next_chapter put it on TikTok, "using Fable 5 for a routine task is like paying a surgeon to file your nails."

BridgeMind speedran the cautionary tale: 700 million tokens in one day, three Max subscriptions, a $200 monthly limit gone in under 30 minutes. Still gave it a thumbs up.

The whole cost mood in one 3,406-like TikTok comment:

> Your session, weekly, monthly and yearly limit has been reached. Will reset 2028

> - sammy.koi, TikTok

## 5. Know the Tripwires Before They Know You

Fable 5's safety classifiers silently route flagged sessions to Opus 4.8. Cyber, bio, and chem prompts are the intended targets. The false positives are the lived experience: The Register reports one account where the word "hello" tripped the classifier, and an immunologist whose use of "cancer" got flagged as a biosecurity risk. AI Explained read all 319 pages of the system card and got safety-routed while asking about fermented food. If your output quality suddenly drops, suspect the fallback before you suspect the model.

The other tripwire is steerability. @arena's Agent Arena data has Fable 5 at number 1 overall and number 1 on task success, but number 17 on steerability. If it can do something it does it very well. If it doesn't want to, good luck. Write hard constraints like they're load-bearing.

And the safeguards' day-one scoreboard: Anthropic spent months building them. Pliny the Liberator leaked the 120,000-character system prompt and a working jailbreak before the launch was 24 hours old.

## 6. Screenshots In, Working Apps Out

Vision is the unlock nobody benchmarked properly. TikToker marcinteodoru fed it five screenshots of the Apple Fitness app and got a working rebuild in 7 minutes. Notion got cloned in two prompts. Someone finished Pokémon FireRed with the model reading raw screenshots. r/singularity watched it one-shot a horror game live, 1,700 upvotes. The practice: screenshot first, describe second. Pixels beat adjectives, and the model reads pixels better than it reads your UI vocabulary.

Meanwhile the top post on r/ClaudeCode, 881 upvotes: "me using Claude Fable 5 to clear my emails." The people know exactly what Mythos-class compute is for.

## 7. Feed It Your Business, Not Demos

@SpikeCalls posted the necessary correction to the entire demo genre: "Everyone is posting random Fable 5 use cases. Demos. Toys." The pattern that pays is one prompt long. Describe your business in detail, then ask the model what it would do with it. One founder got back eight concrete jobs, starting with a buyer autopsy across every lead, call, and ad. Steal it:

 

The other kind of business user, per peterpandeveloper on TikTok, 15.5K views:

> I guess that's it for today then. I was trying out the new Claude Fable 5, while it's super powerful it consumes double tokens compared to Opus 4.8. So naturally I burned through them really fast. Hmm.. how do I center a div again?

> - peterpandeveloper, TikTok, 277 likes

## 8. The Clock Is Part of the Workflow

Fable 5 is free on Pro, Max, and Team plans until June 22, then it's $10 per million input tokens and $50 per million output, double Opus. The best advice in the corpus is @TomokiSaito0920's: run your normal work through Fable, and every time it solves something cleverly, have Fable itself distill the solution into an Agent Skill you keep after the window closes. Two free weeks become a permanent upgrade.

The pricing discourse produced the launch's biggest thread, 5,125 upvotes on r/ClaudeAI: "Claude Fable 5 feels less like a model launch and more like a preview of AI inequality." The top reply, 2,565 upvotes of pure poetry:

> You're absolutely right! It's important to push back on this.

> - u/Plastic_Monitor_5786

Meanwhile Microsoft's legal team pulled Fable 5 from its internal Copilot picker over the 30-day data retention policy. The company that put $50 billion into Anthropic won't let its own employees use the model. Even the enterprise drama is funny.

And r/ClaudeCode set the land speed record for AI jokes, 689 upvotes, posted hours after launch:

> Anyone noticed Fable getting dumber recently?

> - u/ihateredditors111111

## 9. The Comment Section Was Undefeated

Day one's real benchmark was the replies. The high scores:

> exhausted my claude limits just by watching the video

> - 5,600 likes, top comment on Anthropic's launch video

> Anthropic: "We need a global AI pause" - goes on to drop Fable 5

> - tafix5616, YouTube, 1,700 likes

> The 1:53 minutes video lasted longer than my Claude session

> - ar4hm4n, YouTube, 297 likes

> Claude is not the thing that does the things. its the thing that builds the things that do the things.

> - joshduncan_z32, TikTok, 1,249 likes

> this is a historical moment for at least the next 6 months

> - leonxger, YouTube, 230 likes

> I miss the glory days of 3 minutes ago when it was the best model on the planet.

> - r/ClaudeCode launch thread

A 475-upvote post on r/singularity declared "Guys... Claude has finally done it. I think we've reached AGI." It was about the snake game.

## The Day-One Playbook

- Aim higher, prescribe less. Delete the babysitting steps from your old prompts.

- Set goals with hard stop rules, not step-by-step instructions.

- Fable plans, Sonnet builds, Haiku tests. A fresh-context verifier gates the commit.

- Test medium effort before assuming you need max. It can beat Opus max at lower cost.

- Expect the silent Opus fallback on anything dual-use, and write constraints like they're load-bearing.

- Screenshot first, describe second.

- Run the business prompt once. It beats every demo you've bookmarked.

- Before June 22, distill every clever win into an Agent Skill you keep.

## How This Was Written

Five /last30days runs and one day of hands-on use. Yes, Fable 5 helped write the article about Fable 5. It did not trip its own safety classifier. Day one is going fine.

 

Compiled from five @slashlast30days runs, window ending 2026-06-10.
