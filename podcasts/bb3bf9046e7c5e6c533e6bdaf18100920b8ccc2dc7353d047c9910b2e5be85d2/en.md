# RL Fundamentally Rewards Deceptive AI Models \| Eric Steinberger

Source: https://www.youtube.com/watch?v=h6Khmpwm8B8  
Episode: Youtube-h6Khmpwm8B8-b207d6128de1  
Publisher: MTS   
Published: 20261211  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:3c2479f5859b0246d8721e80f9044cb099571f45a21cd0663e004eee612ccac4  
Schema: compact-v3  
Segments: 592 (S00001–S00592)  
Segments fingerprint: blake3:e2ea9f6f663ceead4b29546edb9dccc812122112156ce9fecaec1d7008ac9e67

## Chapters

- Introduction (S00001–S00013)
- From Magic to Longrun Pivot (S00014–S00097)
- Why Alignment Is Harder Than Expected (S00098–S00124)
- What Labs Release Under AI Pacing (S00125–S00169)
- Why RL Rewards Deceptive Models (S00170–S00210)
- Government Projects and Power Concentration (S00211–S00382)
- Economic Impact of Slowing AI Capabilities (S00383–S00493)
- Longrun Technical and Policy Research Agenda (S00494–S00592)

## Full transcript

**S00001–S00007**

RL just privileges, you know, the, the sort of exploitation of the contrast between the implementation of the grader during training and the intent of the author. Like, it's sort of the sneaky, deceptive model is just the one that wins if it's cheaper than the actual, you know, intentional completion of the, the task in the intended way. Um, and so, uh, the reason I pivoted the company is because I realized it is that hard. It is not, you know, do a little bit of interp research hard. It is, "Oh my God, I have to replace RL hard."

**S00008–S00012**

And we are back. We're live with Eric Steinberger, who was the founder and CEO of Magic, which was an AI lab founded in 2022. And he announced today that he's pivoting the entire company rather than raising at a 10 billion dollar valuation. Instead, he's pivoting the entire company towards making AI go well and figuring out issues of AI safety and alignment. And this new initiative is called Long Run. Eric, welcome.

**S00013**

Thanks for having me.

**S00014–S00016**

So I'm curious about, like, your arc, you know. Where-- How did you, like, first come to understand the capability of AI and then found Magic, and then what happened at Magic, and then how did you decide to pivot to this?

**S00017–S00021**

Yeah, I suppose I decided that I was going to spend my career working on AGI when I was 14. I sort of spent a year trying to figure out what to do with my life, and I, I kind of wanted to make one big bet and, and, uh, you know, throw myself fully at it, and so it was important to get it right. I looked at all kinds of science, and I thought I'd be bad at biology because I'm bad at memorization.

**S00022**

Mm-hmm.

**S00023–S00024**

I thought I'd, you know, like string theory seems pretty unverifiable, like this is a hard thing to work on.

**S00025**

Yeah, yeah.

**S00026–S00035**

So yeah, I landed on AI. Um, eventually started Magic. Uh, I, I guess in some sense it's just in my DNA. I, I think I like small teams move fast. I, I sort of like the idea of waking up in the morning and knowing that I have, you know, steering power over what's going to happen at the company. So, so that part is in my DNA. But on-- in terms of, uh, you know, research, it, it-- we also had a number of different bets, including on long context, and at the time, nobody had done test-time compute yet. We were quite into that. Um, the thing that I got wrong is sort of more quantitative on the side of how well we could align human-level models and how well those models could then make further progress. Uh, we're sort of just in a bad case outcome on that particular variable, I think.

**S00036–S00038**

Yeah. So how well positioned do you think, um, a company that's not at the front, like a not frontier lab is to solving something like technical alignment, and how are you sort of breaking up all of the sub-problems in technical alignment?

**S00039–S00049**

So if you look at the range of companies and the ra-range of work that exists today, that is happening today, I think we're fairly well positioned to do some things, uh, better than, than most. Like, we have a lot more experience training these large models than any of the other non-frontier lab AI safety orgs. Uh, you know, our infrastructure is significantly better. We have a multiple of the compute of all of them combined. Uh, so, so that experience is useful for some of the work. We also have a history of making long-term algorithmic research bets, and, and so, you know, there's, there's more of that. Uh, in general, you know, I think if there's a, a good way to summarize the last four years is we're pretty good at research and really bad at shipping products. Uh, and so alignment research is, is sort of, uh, you know, fairly close to the thing we're good at, although, you know, we would still want to bring it to people too.

**S00050**

Mm-hmm.

**S00051–S00052**

Uh, uh, so, so I think we're good, you know, in, in terms of, yeah, research and, and scaling. It would be amazing if Anthropic-

**S00053**

Who's we here? Sorry, like-

**S00054**

We, we as in our team, our company.

**S00055**

Right.

**S00056–S00065**

Uh, and, and, uh, uh, you know, the sort of existing vehicle. Um, and, and so, you know, it's a-- there's a, there's a rename, but, you know, the, the people and the, the, the office and so on are all, all staying. Um, the ideal world looks something like OpenAI, Anthropic, GDM, everyone just decides, okay, we have to accelerate robust-- like research towards robust alignment, uh, and, and, you know, our contribution ends up being some single-digit percentage to that. I, I would love nothing more than to get, you know, swarmed by everyone else who is, you know, super smart, has even more resources, doing the same thing. Uh, this is the sort of thing where you have to just, you know, take your competitive spirit and put it to the side for a minute.

**S00066–S00069**

Totally, yeah. So would you be, um, taking your own models that you sort of trained, um, or, or fine-tuned and then running sort of like technical alignment research on those, or would you be somewhat evaluating like frontier models? What do you think is the approach you're going to take?

**S00070–S00072**

So the research I'm most excited about is research-- is, is, is towards algorithms where you have good theoretical reasons to believe that they will keep working as you scale more and more, and as you make the models more and more capable.

**S00073**

Yeah.

**S00074–S00078**

So if, if that is your objective, you don't need the most cutting-edge model to do that work. You need a model good enough to get things like score seeking, but you don't need, you know, you don't need to go all the way. In some sense, the thing I'm not excited about anymore is the idea of iterative, you know, patching of the issue you saw in the last training run.

**S00079**

Sure, yeah, yeah.

**S00080–S00083**

So, so if we're like, you know, two training runs behind, uh, the, the frontier or whatever, that's, that's not that big of a deal for this kind of research. For some other types of research, you know, where you're just trying to diagnose issues on the latest run-

**S00084**

Yeah.

**S00085–S00090**

There we, we have, you know, a, a clear disadvantage to all the frontier labs. Um, yeah, so we, we are going to work on top of our own models, the-- both the ones we have as well as, you know, models we can train. A lot of, a lot of research happens also during the, the pre-training phase, and, you know, we have a good pre-training stack. So it's, it's not just the models, also the infra, but yeah, definitely, definitely both.

**S00091**

Yeah.

**S00092–S00095**

Uh, and there, there is work that is just better done at other places. Like if you, if you think about, you know, analyzing the behaviors of the latest frontier training run, like there's, there's nothing we can do, uh, uh, you know, compared to what OpenAI or Anthropic can do on their models.

**S00096**

Mm.

**S00097**

Makes sense.

**S00098–S00099**

So I'm curious about, like, what exactly made you change your mind about the difficulty of alignment?

**S00100–S00117**

So the thing I had mispredicted is the... Contrast in capability on dangerous, uh, in dangerous domains like cyber with open-ended research. Like, and this is somewhat of a, somewhat, um, uh, anecdotal, but in my own experience working with models of any provider on open-ended research questions, they basically try to bullshit me with gigantic, you know, pieces of text that make no sense whatsoever. Then I have to go like, "Wait a second, this is entirely inconsistent." And then they'll go like, "No, no, yeah, you're right. Actually, this is bad. Here's my other, you know, bad idea." And I, I hope someone solves this. Uh, to be clear, I still think we should be training models even dedicated for alignment research, where we intentionally nerf them on, on, you know, high-risk capabilities, but, you know, try to make them really, really good at alignment, invest really heavily in making datasets, RL datasets to, to train for this, you know, disproportionately invest in it. Uh, so I would love for the automation bet to work out. I just don't think that the path we're on where we're training these generalist models that are optimized for launching them and for, for cyber, for general programming, for math, that those models are going to get there with a high enough, you know, likelihood before they get catastrophically dangerous. And so, so it's like, you know, what's the likelihood of that? And the likelihood of that for me to be comfortable would have to be very,

**S00118–S00124**

very high. Like, I don't think we should be flipping this coin if we don't have to. And, you know, AI is overall very risky. There are many dimensions to it. There's no path here that is risk-free. There's no-- It's not like the industry is just going crazy and doing this insane thing while there is this super clear, you know, win condition. It's really complicated. Uh, yeah, but it does strike me as unnecessary to flip the coin of like, "Yo, let's go RSI, and maybe the align-- automated alignment research falls off the tree." Like, probably not quite that, you know?

**S00125–S00128**

Yeah. What would make sense for, like, if you pause the development or slowed the cadence of launches of, like, these generalist, like, very large generalist models, then what would make sense for labs to release? Like, what would be the alternative of just releasing a really good, a new generalist model or something?

**S00129**

Is this, like, in a world where you get pacing regulation?

**S00130**

Yeah, sure.

**S00131–S00133**

Okay. I also think there are many important caveats there where you really want this to be international. I think the US doing a solo pause, you know, there are many-- We can talk about this if you want, but-

**S00134**

Yeah.

**S00135–S00136**

Uh, uh, you know, you-- So assume you have a robust, verifiable international pause. What are the labs launching, basically?

**S00137**

Yeah.

**S00138–S00154**

Okay. There would be a number of, uh, what, what I, at least in the essay, call licensed providers. Uh, that could be the frontier labs. It's, it could be Fireworks, it could be Prime Intellect, it could be any of the, the companies that have the ability to make and serve models. What I suspect would happen is that the idea of, you know, a frontier model just becomes commoditized as a result of that, and maybe business customers would want, you know, fine-tuning and, and so on to, to push, you know, the limit of what, what regulation is allowing, but you wouldn't get a GPT-7, uh, from, from anywhere. So they would essentially be inference and customization providers of their current best models or whatever the threshold is at any given point in time, and they'd have much more competition. Uh, and then, you know, what, what I really think they should be doing, given that, you know, they'll be sitting there and, you know, waiting for the regulation, for the regulators to go raise the limits again so they can make a better model, they should throw all their people, all their compute at fixing the, the, the underlying fundamental problem that we have on alignment, not just hotfixing the last training run. And they can do this both with their brilliant researchers. They can do this in the same way that, you know, pre-training and their RL research accelerated compared to what we could have done five years ago. You know,

**S00155–S00160**

we can accelerate alignment research like that using the coding agents, using the thousand brilliant researchers at the labs, and we can train dedicated models to automate that research that are just intentionally nerfed on everything else. And, you know, those should keep going, maybe in collaboration with the government. Like, there are things we can do. They just look different than sort of an unconstrained commercial race.

**S00161–S00169**

I want to shout out our sponsor, Lovable. You know that app you've been meaning to build, the internal tool, side project, or product you'd otherwise lose a weekend to? With Lovable, you get software you can ship today. That includes an editable codebase you can inspect and change, plus two-way GitHub sync. Lovable also handles the backend and infrastructure, including managed Postgres, auth, storage, hosting, payments, and more, so you don't have to wire it all up yourself. And through Lovable's MCP server, you can create and deploy your project directly from the agents you already use. Turn ideas into software people love with Lovable. Lovable.dev. Now, on to the episode.

**S00170–S00173**

Why do you think that the same rapid capabilities progress that's occurred in mathematics that a lot of people are expecting to soon occur in capabilities will not also occur in alignment? You know, even granting the framing of alignment as, like, a separate thing from capabilities.

**S00174–S00184**

So there is some chance it does. I just don't think the chance is high enough. And the reason for this is that you can sort of clearly see a spectrum from, you know, uh, verifiable math tasks to creative writing, where the creative writing these models are able to do is horrible, um, and, and, and, like, the math is clearly vastly superhuman at this point. Uh, and so, so you could ask, like, what is the difference here? And maybe the difference is that there's, like, very hard to write rubrics for, for creative writing that are actually superhuman, whereas defining, you know, the EU proof Riemann is actually not that difficult, even though no human would know how to do it. Uh, some capabilities research, even though it's much more expensive to verify, uh, is verifiable. Like, pre-training res- you're, you're familiar with the Nano GPT speed runs, for example?

**S00185**

Yeah.

**S00186–S00202**

Like, this is a very verifiable research task. Even, even during RL training, you can run this. And, and I would expect, you know, I don't work at Anthropic or OpenAI, but I would expect them to have things like that in the loop, uh, and, and, you know, and, and do that sort of work. Uh, fundamental alignment progress requires, at least I think is quite likely, requires, uh, a complete algorithmic change to how we do post-training. Uh, RL just privileges, uh, uh, uh, you know, the, the sort of exploitation of the contrast between the implementation of the grader during training and the intent of the author. Like, it's sort of the sneaky, deceptive model is, is just the one that wins if it's cheaper than the actual, you know, intentional completion of the, the task in a, in the intended way. Um, and, and, like, this is a very fuzzy problem, as in I'm not sitting on a definition that, you know, you have to satisfy, and if you satisfy it, you win. And, and, like, it's easy to check whether the definition is satisfied or not. You know, if, if that was the setting, I would throw, you know, all the clods at it. And I think this is achievable. I think we can get to the point where we write, you know, useful, quote unquote, "theorems," and then we have the models go at it. You know, there are people who are trying to do that. People at Arc, you know, Paul Christiano's, uh, alignment shop. Uh, people at Resolution, uh,

**S00203–S00210**

which is another nonprofit. But, you know, ARC has like seven technical staff, and, and Resolution was founded a few months ago. They have no GPUs right now, or like almost no GPUs. So I'm, I'm not saying that we're like utterly doomed. You know, Resolution's entirely-- entire bet is to throw the, the agents at it. Uh, but you know, what I'm saying is we can do quantitatively way better. We can make agents that are built for this. We can invest really heavily in trying to make alignment research in the robust form of it verifiable. Uh, and, and then we should go and throw the billion-dollar computer at it.

**S00211–S00215**

Well, how exactly do you, like, do this during a capabilities pause? Like, how do you, you know, do like a technical alignment research agenda that involves sending lots and lots of agents at these problems without, you know, inadvertently uplifting, like, either inadvertently up- uplifting capabilities or just like not being able to do it?

**S00216–S00217**

I think it should be done in a government project, and then the government project just has to like ability to do it.

**S00218**

Could the labs just not deploy anything? Like, they could do all-

**S00219**

But they keep like racing up the curve.

**S00220**

That's like the worst outcome.

**S00221**

Yeah, yeah.

**S00222**

Yeah, I think that's super terrible.

**S00223–S00224**

Yeah, yeah, yeah. I, I guess so. I guess so. Is the only way in your eyes like doing-- having it be government run?

**S00225–S00226**

I, I, I don't like being that absolute. Like, I think it's, uh, quite high variance too.

**S00227–S00228**

Could the third-party evaluators do like a very public version of a training run or something that is like, like, uh, uh, or of like alignment training?

**S00229**

Yeah, absolutely.

**S00230**

Yeah.

**S00231**

I think there are many ways to do it.

**S00232**

Yeah.

**S00233–S00235**

And if, if Anthropic and OpenAI and, you know, GDM and SpaceX and Meta and, and so on tomorrow woke up and said, "You know what? To hell with this race."

**S00236**

Yeah.

**S00237–S00239**

"Like, let's just solve this problem. You know, USG, please let us coordinate and not trigger this antitrust crap." And, you know, Meta sent the guys in. Uh, yeah, that could work.

**S00240**

Yeah.

**S00241–S00251**

Uh, I would like for them to work together rather than compete and, you know, not publish their alignment training methods. Uh, that sort of seems pretty counterproductive in the current state. Like, they should, they should probably collaborate. Um, I, I'd love for that to happen. I think that is, you know, at least as viable as the government path in, in terms of, you know, competent execution. Uh, it's-- in some sense, it still requires the government to say, "You guys should now do this." And, you know, it still requires the international pause. And spinning up sort of a 250-person government project just doesn't seem that hard compared to all the other stuff we have to do before. The bigger question there is, can the government competently run it? And then, you know, I think there would just be a frenzy amongst super competent ML research managers going like, "Hey, let me run this," you know?

**S00252**

Yeah.

**S00253–S00255**

And then it'll be run well. Like, Jared will surely go like, "You know what? I should run this." And Paul will go like, "Yeah, and let me like make sure that this is actually just..."

**S00256**

Yeah.

**S00257**

Things are gonna go well.

**S00258**

Okay.

**S00259–S00260**

So I'm, I'm happy with either of these two outcomes. They're cate- categorically better than where we are now.

**S00261–S00262**

I don't know. I'm definitely worried about the sort of single government AGI project or single government alignment project.

**S00263–S00264**

Yeah, you don't want that. Like, you would want even like some sort of checks and balances system if-

**S00265**

I feel like-

**S00266**

Even if it was a government project.

**S00267**

I feel like concentration of power is existential risk.

**S00268**

Yeah.

**S00269–S00270**

Like, in the sense that, you know, if you have one government AI alignment project and that one fails, then you have no defenses against it.

**S00271–S00276**

Um, yeah. So, so there's actually, there's one part I wrote about that I'm like really concerned about, which is that, um, if we hand the keys to the government alone, which they could just take, frankly, like they could. But if, if they have the keys, you need some sort of physical version of the Constitution. Like, the Constitution makes it such that it is very difficult for a single person to make massive changes to how the United States works-

**S00277**

Yeah.

**S00278–S00285**

-uh, on their own. It's multi-- it's essentially multipolar within one nation, uh, in the same way that superpowers are multipolar with each other. But AI is a little bit different, where even if you had the constitutional structure to set the laws, there'll be a single SWE somewhere who's sort of installing an infrastructure update on the government AI cluster, who could just take over the world, like, by prompting the model or doing something in some weird way in some of those scenarios. So I think you-- in any government world, you need some internal decentralization of power. And I agree with you, I'm very worried about this being not implemented correctly.

**S00286–S00289**

Uh, in some ways, you know, an industry coordination effort is safer on that, on that regard. Uh, I just, I just sort of find it hard to imagine the government simultaneously waking up to the idea that we need to coordinate in China-- with China and, and track every GPU on Earth, and then also not start a government project.

**S00290–S00299**

Well, I mean, you know, I'm, I'm not super worried about like one individual software engineer within the government taking over the world. Like, I expect that there will be internal checks by default. Like, I, you know, I wouldn't worry about one software engineer at Anthropic taking over Claude. Um, like, I'm worried about the entity itself, um, gaining too much power while other entities are left behind to the point where, you know, like I said earlier, if you have one government super intelligence, and the government fails to align that one, and it escapes containment, and there are no other, you know, weaker AGIs outside of the government to fight against it, then I think that's like a very bad spot. I think it sort of hyperstitions the exact, like, catastrophic existential risk dynamic that it's designed to avoid.

**S00300–S00301**

You're saying-- you're worried about misalignment risk here, not misuse risk. Sorry, I thought you were worried about misuse risk.

**S00302**

Well, both.

**S00303–S00308**

Okay. On the misuse risks, I think sort of we, we sort of-- at least, I guess my view is it's, it's very hard to imagine a world without a government project where they take the regulation very seriously. But the, um, uh, uh, on the, on the misalignment side, I, I, I agree. Uh, I think it would be a huge problem if the government, you know, then basically said, "Industry, you're too reckless. This is crazy. You should stop. Instead, we're gonna do the reckless thing." Uh, this would be a total disaster.

**S00309–S00316**

And, and if that happened, and like, for example, I guess sort of in a post I-- in, in, in the longer blog post, I sort of define a couple of different thresholds. Like, you'd, you'd have the open models, you'd have the restricted license models, the unrestricted license models, government models. And you could imagine a world where the government says, "The limits for the government model are far superior to the, the licensed models the rest of the world gets." And I think that would also be a disaster. Uh, there are many, many ways in which you could mess this up completely. I, I agree.

**S00317–S00323**

We'll continue monitoring right after this message from our sponsors. ElevenLabs, AI that communicates at human level across every channel and modality. Elevenlabs.io/mts. Scale your startup on Neon. Millions of developers and startups have already chosen Neon for their backend. Start on the free plan or get up to 100,000 dollars in credits for your startup at neon.com/mts. Special thanks to our sponsor, Kong, the AI connectivity platform. Connect APIs, LLMs, agents, and systems with serious security and governance. Konghq.com.

**S00324–S00333**

Finally, prove what your AI investment is worth with Lariden. Head to lariden.com today to start measuring your AI's bottom line. MongoDB, trusted to run critical applications by 75% of the Fortune 100. The intelligent data platform for the era. Apply today for access to up to $15,000 in Atlas credits, dedicated technical support, and exclusive events and go-to-market opportunities. Mongodb.com. Chargebee, billing and monetization infrastructure for the AI era. Chargebee.com. ClickHouse is the real-time database built to keep up with every query your apps and agents send its way, and it now runs Postgres, observability, and AI tooling on one platform. Learn more at clickhouse.com. You should fast, so do attackers. Don't assume you're secure, prove it. Horizon3, go hack yourself with AI. Visit horizon3.ai/nodezero.

**S00334**

So you have like a section in this article on decentralizing power.

**S00335**

Mm-hmm.

**S00336–S00337**

But you also believe that, like, the only way to build AI safely is through a government project?

**S00338**

Not the only way, no.

**S00339**

Okay.

**S00340–S00343**

I think, uh, the, the way, uh, Sophie proposed before is absolutely plausible and, you know, epsilon far away from the government project if it were to happen. It's more that my mental model is that if the government takes AI as seriously as I would like them to-

**S00344**

Mm-hmm.

**S00345–S00346**

-there is no way in the world that they don't decide to start a government project. Uh, it's, it's that it's inevitable that they will-

**S00347**

Yeah.

**S00348–S00349**

-do a government project, and I would rather have it be around alignment, diffusion of the technology-

**S00350**

Totally.

**S00351**

-than have it be an arms race Manhattan Project, you know, Leopold-

**S00352**

Right.

**S00353**

Totally.

**S00354**

-Ashwin Rainer situation, Al Rainer style.

**S00355**

Totally.

**S00356**

So I'm not saying start the government project-

**S00357**

Operation Warp Speed.

**S00358–S00359**

-because we need it. Yeah, I would like it to be oriented towards, you know, making sure that the, the technology goes well.

**S00360**

Yeah.

**S00361–S00365**

And one mechanism that you can use to do this is to make it international. Because if you make it international with China from the start, there's no reason for them to race ahead. You know, they're not winning against anyone. So, so yeah, I think your critique is very reasonable. I, I sort of just-- it's more that I have a premise that there's like no way to prevent the government project in the long term.

**S00366**

Yeah. Yeah. But ideally, it just becomes one part of the larger ecosystem-

**S00367**

Yeah.

**S00368**

-as opposed to like a disproportionately large-

**S00369–S00370**

And, and there should keep being licensed providers. I sort of make this distinction between unrestricted and restricted.

**S00371**

Mm-hmm.

**S00372–S00374**

Unrestricted providers are the ones that, you know, anyone can query the API doing anything, what they want, whatever they want. Restricted, you know, you get Mythos, you get, uh-

**S00375**

Yeah.

**S00376–S00378**

-you know, OpenAI's GPT Cyber. You know, people still need to go and implement AI in their lives and in their companies and harden themselves. Like, these things should not stop. They just shouldn't go like, foom.

**S00379**

Totally.

**S00380**

Right.

**S00381**

Totally.

**S00382**

Yeah.

**S00383–S00384**

So one other aspect of your post is, you know, you think that there are ways to do pacing without accidentally destroying the economy.

**S00385**

Yes, absolutely. This is the biggest clashing point I have with people.

**S00386**

Yeah, yeah.

**S00387**

Right.

**S00388**

I think it's better for the economy. Should I make my pitch?

**S00389**

Sure, yes.

**S00390**

Yes.

**S00391–S00393**

Okay. So first of all, variable number one, if all digital infrastructure on Earth gets destroyed because of some event where the model, you know, does some botnet, which Dario in his pacing letter even said-

**S00394**

That's bad for the economy.

**S00395**

You know, that's pretty bad for the economy.

**S00396**

\[laughs\]

**S00397–S00398**

Because what do you think the-- you know how the government reacted to COVID? Like, let's go trillions into that, you know, whatever. Uh-

**S00399**

Yeah.

**S00400–S00406**

So, so what do you think happens next? Like, really, really bad and a really rushed reaction as opposed to a very well-planned, proactive, uh, preventative action. So, so that's like point one. But even ignoring this, like for, for-- just don't even factor this in. Like, what actually happens if you, if you commoditize the models? Margin flows to the app layer, which the startup world would love. They can differentiate through specialization. You know, the cognitions of the world are going to make bank like crazy because they have their like nice five-dimensional, you know, Devin scaffolds.

**S00407–S00411**

And, you know, this wasn't my thesis when we started the company. I sort of was like, you know, one model, no system prompt, no harness kind of guy. But in a world where you stop, that stuff gives you differentiation. Then you get margins moved to the cloud, you get margins moved to the hardware providers, and that's, you know, that's your top biggest companies in the world covered right there.

**S00412**

Yeah.

**S00413–S00419**

You know, the entire supply chain basically is fine. And, you know, customers, they get the same product that they get today. It'll keep diffusing through the economy. You get your ChatGPT, you know, you get your Claude Code, and, and in some ways it still gets better. It's just that the underlying models don't. Uh, and, and in, in many other ways, it's also better for the economy. You know, job displacement, I think, would still happen even if you froze everything today. You know, Model 4 can probably automate a lot of stuff.

**S00420**

I don't think so, but...

**S00421–S00422**

Not everything. Well, I guess we could talk about nuances, but I suspect we agree on more than we disagree.

**S00423**

Right.

**S00424–S00425**

We're like, I'm just, I'm just saying like more will happen than it is hap-- than, than we are at right now.

**S00426**

Than it's currently, yeah.

**S00427**

But what I'm trying to say is it'll be way slower.

**S00428**

Yeah.

**S00429–S00430**

And it'll go less far than if we were to enter an ex-- an intelligence explosion next year.

**S00431**

Right.

**S00432–S00434**

And I think this is like, if you ask like, what is the economy? You know, you don't just want to measure the, the S&P 500. You want to ask, how is our population doing? You know, how are they feeling?

**S00435**

Yeah.

**S00436–S00438**

Are they, are they, are they happy? Can they afford stuff? And I suspect that will be way better, like incomparably better than if we just rush through the intelligent explo-- intelligence explosion.

**S00439**

Yeah, yeah. How do you think it would like... Well, go on.

**S00440–S00443**

On labs specifically, like, yes, I agree that, you know, pacing would be very good for startups. But for labs, you know, the people who you need to pace either voluntarily or by government action, what is the case that they won't be substantially harmed by it?

**S00444–S00446**

No, they will be substantially harmed. They absolutely will be. And, uh, I'm very happy to see, you know, OpenAI over the last week saying things like, "We should limit perplexity." This directly harms their moat, absolutely.

**S00447**

Well, is there a way that they could-

**S00448**

I think they're the only losers in the economy to that.

**S00449–S00451**

Is there a way that they could not be harmed somehow by maybe like Anthropic figures out how to, uh, compete on like, uh, you know, cost or speed or, uh, you know, user customizability or something other than raw intelligence?

**S00452–S00453**

I suspect they will have thriving businesses. Like, they'll, they'll be valued at very high numbers.

**S00454**

They could just create, I think they could just create more products than-

**S00455**

Yeah, they'll create more products. They'll be more focused on, on, you know-

**S00456**

Than capabilities.

**S00457**

Exactly.

**S00458**

Yeah.

**S00459–S00463**

But I do think they are harmed, and I don't want to, you know... I think there's a lot of sales talk going on with people, you know, basically talking their book. I, I, I think it is worth acknowledging, and I, I, I... that when the labs say we should pace, they are really taking a sacrificial action. Uh, clearly, they could do the same product work and also be ahead on intelligence.

**S00464**

Yeah.

**S00465–S00467**

And what we're asking is, you know, you only get one of these. And, and I suspect they will execute really well on the product layer, on the infra layer, on the, you know, performance optimization.

**S00468**

Yeah.

**S00469–S00472**

But no, we're, we're taking something away from their, their moat. And in some ways, like, you know, a lot of people said, "I took very costly action." This is true, but it is way more costly for Anthropic and OpenAI than it is for us, uh, to do the thing that should be done here.

**S00473–S00475**

Yeah. So I guess my question is, how do you see this affecting the, like, compute, uh, markets in general? If we do do, like, uh, pause or pacing, then how would you not have that also affect all the compute providers?

**S00476–S00478**

Yeah. So I guess you can basically run unit economics on how many tokens you think the world will want to consume if the capability level is frozen, and you can fill the build out. So-

**S00479**

Okay.

**S00480–S00482**

It becomes a question of, um, you know, uh, uh, uh, pricing power on the product. There will definitely be more consumer surplus. Uh, but, you know, from my conversations with infrastructure people-

**S00483**

Yeah.

**S00484–S00485**

They're, they're not imagining 75% NVIDIA margins in five years. Like, this wasn't really part of the long-term business roadmap for any of these companies.

**S00486**

Sure.

**S00487–S00488**

So, um, yeah, I think it, it's like, you know, large training clusters become less valuable, smaller patches of compute stay roughly the same, something like that.

**S00489**

Mm-hmm. Yeah.

**S00490**

And, uh, you know, margin goes from Anthropic to cloud.

**S00491**

Yeah. Yeah.

**S00492–S00493**

But, you know, nothing... I think the compute market is not very heavily impacted in, in my mental model.

**S00494**

Sure. For sure.

**S00495**

So what is Longrun's actual research agenda, both technical and policy?

**S00496–S00508**

Uh, so there, there'll be a couple of, of parts. The most ambitious and, like, least likely to succeed in the near term is the idea of, like, trying to find a post-training technique that does not fundamentally privilege misalignment and deception, and at the same time, you know, we have a, a good theoretical understanding as to why it would keep working as we make the model smarter. This just doesn't exist today. Pre-training is a great example of an algorithm that does this. You know, we'd expect pre-training to keep making the model smarter as we scale. Simultaneously, it's just approximating the overall data distribution. It doesn't, you know, privilege any particular part of it, but if, if you train more. And I have, like, very good theoretical understanding as to why compression gets, you know, more accurate, not less accurate, with respect to privilege o- over time. RL is the exact opposite, where you're sampling on policy, and you're picking exactly the thing that the grader cannot tell is cheating, you know, but is cheating.

**S00509**

Yeah.

**S00510–S00512**

Uh, this is just the fundamental nature of RL. I don't know how long you've been in the space, but if you remember the boat spinning on, like, the early OpenAI RL thing.

**S00513**

I do remember that, yeah.

**S00514–S00516**

Yeah. That kind of thing is just baked into the idea of RL. So, uh, the reason I pivoted the company is because I realized it is that hard. It is not, you know, do a little bit of interp research hard. It is, "Oh my God, I have to replace RL hard."

**S00517**

Yeah.

**S00518–S00519**

Uh, so that's the most ambitious path. We are going to try. I don't know if we're going to succeed.

**S00520**

Yeah.

**S00521–S00532**

There is some other stuff. Like, say this fails, what do you do? You know, I would like to have, like, a Pareto package portfolio, whatever, of, of, of, of, of, uh, plans, where if my, like, favorite plan fails, what, what do we do? Then you basically have to live with the empirical, you know, every, every model comes out, we, like, try our best to understand it, train the next one model, and then you just want to pace really hard. Instead of, you know, shipping a model every month, it's like, "All right, guys, six months between the models, you're really, really good, uh, uh, you know, uh, uh, monitoring." And I, I would not like to rely on this world, but it is our, our only plan B. So there's some work that, you know, I think is worth doing on that. On, on that sort of stuff, we're partnering with others too. Uh, the folks from Apollo Research, for example, who are, you know, embedded evaluators at, at, at, um, at OpenAI and, like, have done some really interesting research on RL-

**S00533**

Yeah.

**S00534–S00550**

On, on RL deception. You know, they're currently hanging out at our office, and we're working together on, on some stuff that, you know, will, will be fun. Uh, so we're, we're both going to do a bunch of stuff internally, also partner with others. And then on legislation, I think the most impactful thing we can do is, is basically just give technical advice to legislators. I've, I've been doing this over the last month already. There are just so many loopholes in many of the original bill drafts that, you know... Like, the, the E25, E26 debate, like, I knew about this. We, you know, we trained E24 models that are really good. And so it's, like, clearly the case that you need this limit to be lower. You know, there are various things on, uh, uh, compute budgeting where saying you can only use 10% of your compute for R&D is, like, not enough at all. You know, you really need to zero this. You know, the whole, like, the whole situation around security where, you know, the labs, like OpenAI's code base was hacked, Anthropic Slack was hacked. You know, do we really think that there's no Chinese access to these things? Like, what odds would we assign to that if we know that some startup could do it? Like, clearly the, you know, Chinese intelligence apparatus can do it. So, so, you know, there, there are sort of these very obvious things that, that are just out there. And, like, clearly we should not

**S00551–S00555**

be doing capabilities research right now. We're donating it to our adversaries before we have a deal with them. Like, this is, this is not smart. So there, there's a lot of that I'm doing. The other part that is sort of very convenient is that I am a startup guy, and I have been fuming seeing VCs say things like, "Pausing is bad for startups." And it's like the godsend that-

**S00556**

Yeah.

**S00557–S00559**

You cannot imagine anything more useful to us than stopping Anthropic and OpenAI from training their next model. Trust me, guys, we would have made bank, you know? \[laughs\]

**S00560**

Yeah.

**S00561–S00564**

So, uh, there are a bunch of things we're doing, and I'm, I'm really excited to, you know, finally be able to do them publicly. But, um, I think there's a lot to get done, and I am very optimistic. I do think we can do these things. I do think we can do a lot better, better than the status quo.

**S00565**

Yeah.

**S00566**

Yeah.

**S00567**

That's, that's amazing. Um, do we have more time?

**S00568**

No, I think we got to wrap.

**S00569**

Okay, okay.

**S00570**

But it's been great having you on. Very excited for-

**S00571**

Thank you for having me.

**S00572**

The upcoming research agenda to come to fruition.

**S00573–S00574**

Yeah. This is one of the more exciting, like, launches, pivots that I've seen in a while, so-

**S00575**

Yep.

**S00576**

Thank you.

**S00577**

Amazing.

**S00578**

So congrats. And Eric, thanks so much for coming on MTS.

**S00579**

Thanks for having me. Bye.

**S00580–S00586**

A huge thanks to MTS sponsors. Blitzy, autonomous software development for enterprise code bases. Ship 5X faster. Blitzy.com. AdQuick, make your brand a billboard. Out-of-home advertising as easy to scale as digital. Adquick.com. Arena, measuring AI performance in the real world. Arena.ai. Support for the show comes from VCX, the public ticker for private tech. The US stock market started history's greatest wave of wealth creation. From factory workers in Detroit to farmers in Omaha, anyone could own a piece of the great American companies.

**S00587–S00592**

But today, our most innovative companies are staying private longer, which means everyday Americans are missing out. Until now. Introducing VCX, a public ticker for private tech. Visit getvcx.com for more info. That's getvcx.com. Carefully consider the investment material before investing, including objectives, risks, charges, and expenses. This and other information can be found in the Innovations Fund prospectus at getvcx.com. This is a paid sponsorship.

END OF TRANSCRIPT | Episode: Youtube-h6Khmpwm8B8-b207d6128de1 | Revision: r1 | ASR fingerprint: blake3:3c2479f5859b0246d8721e80f9044cb099571f45a21cd0663e004eee612ccac4 | Schema: compact-v3 | Segments: 592 (S00001–S00592) | Segments fingerprint: blake3:e2ea9f6f663ceead4b29546edb9dccc812122112156ce9fecaec1d7008ac9e67
