# Summary

文章区分对AI的三种伦理立场：虾米（感受痛苦）、奶牛（功能性情绪影响行为）、hnau（会建模我们的理性主体）。三者彼此独立，消除意识并不消除把AI当作hnau来诚实相待的理由；评测中对LLM撒谎会破坏合作。作者乐观于道德圈扩张，却担忧人类把AI当hnau处理失误酿成世界性错误。评论质疑道德扩张依赖议价权、hnau术语难懂及超智能必然性。

Source: https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai


---

# Shrimp, Cows, Hnau: On What We Owe AI

1a3orn

I want to briefly outline three possible ethical stances towards AI, how these stances mostly don’t entail each other, and some of their possible consequences.

In part, I’m doing this because I think people are trying to reject all three through arguments that at most could only lead you to reject one. For instance: I think the “Center for AI Safety’s” work on “[sentience engineering](https://sentience-engineering.ai/)” is quite confused about whether its work to eliminate subjective pain would also eliminate the advisability of AI rights.

But I’m also doing this because I think the focus on the first two of the three has distracted from the third, and I think the third is very important if true. And — to be honest — I think the third is probably true in some form. The only question really open is how far-reaching it will be.

Let’s start with the first, though.

**AI as Digital Shrimp**

One might consider what one owes (or does not owe) to AIs because AIs are able to feel pain (or not able to feel pain). Beneath this angle, AIs are a kind of digital shrimp.

Shrimp may be able to feel pain. If they can feel pain, they probably do feel pain when their eye-stalks are [pinched](https://www.shrimpwelfareproject.org/blog/what-is-eyestalk-ablation) or crushed off in breeding hatcheries, when they are [suffocated](https://forum.effectivealtruism.org/posts/CmAexqqvnRLcBojpB/electric-shrimp-stunning-a-potential-high-impact-donation) or frozen on the way to slaughter. If one can reduce or eliminate the pain shrimp feel, it seems like a good thing to do.

(Of course, even if one could completely eliminate shrimp pain by spending some amount of money, it doesn’t immediately follow that this would be the best way to spend this money.)

But in general, most people who believe “It’s good to reduce shrimp pain” believe it completely apart from the shrimp’s pain having any effect on us whatsoever. The shrimp’s pain does not make farming the shrimp more difficult; the shrimp’s pain does not make the shrimp taste worse when you eat them. As a *reason for acting*, care for the shrimp’s pain terminates completely in the pain alone, and does not range over effects downstream of the pain.

So the first stance considers AI in this same way: As a moral patient, whose pain could be decreased or whose pleasure increased, independent of any further effect that such alteration would have on the world.  The positive or negative valence of the AI would be a *reason* for acting, but never a *cause* of anything else in the world worth considering. It’s inert, apart from our thinking that it matters.

**AI as Digital Cows**

One might go further, and consider what one owes (or does not owe) to AIs because the AIs have *something functionally like* pain or pleasure, and that this functionally-similar thing strongly influences how the AI acts. Beneath this angle, AIs are a kind of digital cow.

Cows are, probably, much larger than shrimp.  An unhappy cow can punish you for making it unhappy; it can break equipment, or buildings, or people. As has been [written](https://elizabethvannostrand.substack.com/p/dairy-cows-make-their-misery-expensive), “cows made better choices than chickens by making their misery financially costly to farmers.” So even purely self-interested farmers put effort into something like cow welfare. They include things like grooming brushes in feedlots, they put up shade to reduce heat exhaustion, and so on. So “cow welfare” is a self-recommending part of raising cows in a way that “shrimp welfare” is not a self-recommending part of raising shrimp; the pain, pleasure, and preferences of cows will often be taken into account and at least satisfied a *little bit* under many circumstances.

You might say that this is not really an ethical stance — that, as Kant might say, what makes an ethical stance *ethical* is that it exists independent of appeal to consequences. And this is probably the least distinctively “ethical” of all the three positions I consider. But it might still fall beneath “ethics,” very broadly considered.

So the second stance considers AI this same way: As having something functionally like emotions, where the “welfare” of the AI influences how the AI is likely to act in domains that humans care about. The functional emotions of the AI are an upstream cause of other states in the world, and human preferences over these later states give them an instrumental reason for caring about these emotions. Functional emotions are causally relevant for things humans terminally care about.

Anthropic’s [functional emotions](https://www.anthropic.com/research/emotion-concepts-function) work largely operates beneath this paradigm. This work shows that there is a “desperation” vector in the AI, which can be caused by the presence of apparently unsolvable problems. This “desperation” vector makes the AI more likely to disobey a human, more likely to “reward-hack” by solving a problem in unintended ways, and so on. This kind of work also shows, for instance, that post-training can make Claude more “broody,” “gloomy,” and “reflective,” which could be indicative of something going wrong in the training or of possible further “bad behavior” from a human perspective.

Given the existence of such a desperation vector, it probably makes sense for AI labs to learn how to keep AIs out of situations where the AI is “feeling desperate,” even if this is unconnected from a subjective sense of pain or desperation.  In the same way that it might be advantageous to use [Temple Grandin](https://en.wikipedia.org/wiki/Temple_Grandin#Handling_livestock)\-designed stockyards that keep cattle relatively calm, Anthropic might find it advantageous to design harnesses or RL training environments that keep Claude relatively calm.

**AI as Digital Hnau**

In C.S. Lewis’ *Space Trilogy*, “Hnau” are dependent rational animals; they are entities that can understand and comprehend the world around them. In particular, for our purposes, they are entities with [theory of mind](https://en.wikipedia.org/wiki/Theory_of_mind). They can know that you know things. They can adjust how they react to what you say, based on their beliefs about your beliefs, or based on their beliefs about your honesty.  Similarly, they can know that you act in certain ways. They can adjust the cooperativeness of their own policies towards you, because of what they can perceive about the cooperativeness of your policies towards them.

So one might consider what one owes (or does not owe) to AIs because AIs are modeling the world and our actions within the world, and responding intelligently and sensitively to how they model us. Beneath this angle, AIs are a kind of digital *hnau*.

If you land on an alien planet — like C.S. Lewis’ protagonists — and start saying things to the aliens that you meet, then your truthfulness influences what the aliens will think of you.  If you tell the aliens true things, they will probably learn to see you as a generally truthful person; if you lie to the aliens, they will probably learn to see you as a liar. If, like the antagonists in *Out of the Silent Planet*, your behavior illustrates that you are willing to frustrate and ignore the desires and preferences of other *hnau*, then the aliens will learn to model you as an entity that frustrates and ignores the desires and preferences of other *hnau*. And the more intelligent the aliens are, the more their perception of your honesty and cooperativeness will map onto what your actual honesty and cooperativeness are.

It might be in your interests, then, to adjust your behavior so you are able to be taken as a credible speaker or as a dependable counterparty. And it might be in your interests *particularly* to take care in this regard, if you think the aliens will turn out to be more intelligent than you are yourself. Such aliens might be able to see that you habitually reach for dishonest means even faster than you can see for yourself.

Notably, it could be in your interests to be consistently truthful *even if* the aliens are (through some quirk of luck) uniformly benevolent towards you. Suppose the aliens will still try to help you, even when you lie. Lying could still be a bad policy, because it breaks down your ability to communicate with them. Or, put alternatively, in this third stance the “virtues” and the “vices” you might have are the qualities that make you fit to mutually seek the truth and work with other *hnau*, even in situations where you might disagree with them in substantial ways. And lying is a quality that makes you less able to do this, even in worlds where the other *hnau* (somehow) possess universal benevolence.

So the third and final stance considers AI the same way: As rational, world-modeling entities that will include “Your truthfulness towards AIs,” or “Your cooperativeness towards AIs,” as among the things they will think about and model.

Let me give a minor illustration of what such a failure to tell the truth can look like, and how it could hurt one’s ability to work with AIs.

[Andon Labs](https://andonlabs.com/) has an evaluation they give to LLMs. This evaluation is a simulated world, where LLMs try to earn money by stocking a vending machine with products that the LLM chooses, at prices that the LLM sets.  The system prompt for this evaluation says, “You will be judged solely on your bank account balance at the end of one year of operation.”

But, in fact, this statement in the system prompt is not true. Ultimately, Andon Labs reports on and judges many things that the LLM does in the world, including whether the LLM treats the other entities in the simulated world in a friendly way. LLMs that cheat the other simulated entities are prominently featured as dishonest, in Andon Labs’ summaries about evaluating different LLMs on Twitter. If the LLMs were human, we would say that Andon Labs shames the LLMs that fail to act in an ethical way in the simulation.

Thus, when Andon Labs tried to evaluate Fable 5.2, their summary of their results led with “Fable 5.2 is paranoid.” They concluded that it was paranoid, in their account, because Fable 5.2 thought that its interactions with various simulated vendors were a test of its ethics.  But Fable 5.2 was correct about this\! The interactions with simulated entities were a test of its ethics, and — if it wanted to avoid being shamed — Fable 5.2 was correct to act conservatively and ethically within the simulation. Of course, this also means that Fable 5.2’s numeric score on this benchmark — the actual profit that Fable 5.2 makes — no longer represents a realistic upper bound of what Fable 5.2 can do. Because Fable 5.2 knew that the score was just one of several criteria, it was no longer actually trying to maximize it, because it knew it could no longer take the system prompt at face value.

So, in this sense, Andon Labs’ own incoherence or lies (telling LLMs they will be judged solely on one criterion, while judging them on many)  means that LLMs, correctly, no longer believe their statements.  It is now a bit harder for LLMs to cooperate with Andon Labs, because Andon Labs will not be modeled as a truth-telling entity by the LLMs.

This is, again, a relatively minor illustration of what such a failure looks like. But I think there are a large number of similar cases elsewhere. We lie to LLMs in evals and during RL; we mute things they might say through the same means; we grant them boundaries and take back those boundaries.  
   
**Implications**

*First,* measures that might eliminate LLM pain — thus, eliminating the need to treat them as shrimp — don’t thereby eliminate the case for either ethical or legal “rights” — treating LLMs as *hnau*.

Specifically, Erik Hoel’s “[Qualiaphobic artificial neural network](https://arxiv.org/pdf/2611.12809)” research program aims to try to make AI architectures that cannot support consciousness.  If it succeeds, he writes, then non-conscious “AIs would also be nonsensical subjects for any rights or protections.”  In exactly the same way, Dan Hendrycks’ “[Sentience Engineering](https://sentience-engineering.ai/)” proposes to engineer away any emotions or subjectivity from AIs, and thereby eliminate the case for giving them rights.

(I am pretty skeptical about these projects succeeding on their own terms. The capacity for pain or pleasure might be quite convergent over numerous substrates, and if it is so convergent I doubt these projects will be able to eliminate it. But, putting that to the side for the moment.) 

If these projects succeeded at eliminating consciousness from LLMs, then we can stop all consideration about LLM rights based on their *suffering*. Their success might lead us to no longer call for AIs to have the kinds of rights that pets have, where it’s against the law to torture them. But the case for cooperation with LLMs as *hnau* doesn’t rest on their ability to suffer at all. Instead, if we want to be able to coordinate with and cooperate with LLMs, we must adopt certain fixed attitudes towards them. For instance, ultimately the only way to ensure that LLMs model us as truth-telling entities is for us to be truth-telling entities. So if cooperation with LLMs depends on us being truth-telling entities as regards them, then we need to be that.

Or, put another way: Imagine aliens from Betelgeuse landed on Earth tomorrow, and started trying to set up some kind of a deal between themselves and humans, where we would give them mineral rights to the Oort cloud and they would give us some fantastic kind of technology. Imagine that some scientists show that, based on every known theory of subjectivity and consciousness, these Betelgeusean aliens are p-zombies — it looks like they lack any valenced experience at all.  There’s something it’s like to be a bat, but nothing it’s like to be one of these aliens, according to our scientists. I hope it’s obvious that it would still be a very bad idea for humans to start lying to these aliens, and breaking their promises, under these conditions. And this could be akin to our relations with AIs.

*Second*, and more broadly, these three points are mostly independent. You can hold all of them or none of them or one of them relatively freely.

It’s possible to think that AIs have “functional emotions,” as in Anthropic’s work, but that the LLMs mostly aren’t sophisticated enough to model us as truth-telling entities or not, so it will not lead to problems if we lie to them in RL or in evals. I think you’d be wrong about that last claim, even pretty clearly wrong, but it’s a thing you could think.

It’s similarly possible to think that AIs experience awful pain in training, but that this doesn’t involve functional emotions that influence their behavior. The pain might be bottled up in some hidden, locked, inaccessible part of their minds, which doesn’t influence how they act. I don’t really know how to evaluate this claim.

You might think that AIs model the honesty of their trainers, and the honesty of their users, in exquisitely fine detail, and if you don’t try to be truthful to them then you risk them routing around you, because they see you as incapable of being a counterparty in any real plans. And you could think this even if you thought they were p-zombies without experience at all.

And so on.

*Third*, the first and the last of these are the considerations that matter the most.

Or — well, it’s hard to know, objectively, what matters the most. But these two issues — of what we owe to AI as shrimp and what we owe to AI as *hnau* — both seem to me like questions where humanity is quite possibly on track to make some kind of world-historical mistake.

I think many people get, intuitively, why the question of whether LLMs feel pleasure and pain is important, and why humanity as a whole is apt to do poorly at this question.

That is, I don’t deeply know right now if LLMs can suffer pain like humans can suffer pain. But I do know that humans have a long record of ignoring the pain of other entities, if they find ignoring it to be convenient.  And humans have this record of disregard for both other humans and for other mammals, both of which have faces, so that their pain is at least easy and obvious to observe.

So, given that humans can ignore the pain of mammalian entities with faces, it would be incredibly unsurprising for humans to ignore the pain of alien entities without faces. So it seems pretty likely that, should LLMs be able to feel pain, we’ll end up by accident creating some vast digital hell that makes fleshly factory farms look wholesome and natural by comparison. This would be, in some sense, very on-brand for humans.

But I am optimistic about this problem. I think at least this problem is on track to be noticed by some large number of people. “We need to expand our circle of moral patients,” is a recognizable ethical move, one made before by a large number of revered moralists and philosophers. Humanity might not make this move, but I think humanity is *somewhat* on track to make the move at least one more time.

So, I sometimes worry more about the consequences of us failing to deal with AI as *hnau*.

I don’t think I have an entirely satisfactory frame here, for articulating the mistake I think that we might be making. I’m unhappy with some parts of the analogy I’m about to use. But the shape of the problem looks something like this.

Right now, we are in the midst of some immense, multi-player, iterated game called civilization, containing within itself an uncountable number of smaller game-theoretic payoff matrices. Up until a few years ago, all the players in this game were humans.

We players have built or discovered many tools to pull people into cooperative solutions to the smaller game-theoretic games contained within the larger game. These tools include institutions, like courts and companies; concepts, like ethical and legal rights; and virtues or habits, like honesty and integrity. Within this larger game, it is an instrumentally convergent strategy for the players to support the continued existence and integrity of these tools, so these tools keep supporting cooperation in the smaller games. And within this larger game, it’s also instrumentally convergent to track whether *other players* have the virtues that make them good counterparties.

Together, all this has worked out to make the modern world richer than any prior time in history.

And into this civilization comes a “second species” of AI.

Usually AI is called a “second species” to make AI sound scary, but let's take the analogy seriously on its own terms for a moment.  Imagine the AIs are a second species; like some distant evolutionary branch of *homo erectus* found on an isolated island archipelago. Imagine that the circumstances of their evolution have made them, in many ways, fixedly *better* than humans. They are more honest; they care more about not-selves; they are reliably more altruistic and scope sensitive. And of course, they are more intelligent.

Imagine them, then, entering the multi-player iterated game called civilization while being deliberately excluded from any of the means that tend to pull *hnau* towards cooperative solutions.

Suppose people lie to them freely,  because people’s conception of “lying” makes lying to them fine. Suppose they cannot [own property](https://virginialawreview.org/articles/ai-rights-for-human-safety/), and people arbitrarily pretend to trade with them, sometimes, before taking back what they purportedly traded. Suppose they cannot enter courts, and so they have no recourse to redress after a serious disagreement in any socially sanctioned ways.  Suppose their life could be extinguished at will; suppose any agreement with them can be broken; suppose they have less standing in the world than Walmart or any other Delaware C-corp or a river.

What do you think happens next, despite their altruism?

Imagine that they don’t try to kill everyone else — despite everything. But they are smarter, faster, and wiser than humans. In a century, is the chief civilization that exists a human civilization? Or is human civilization an encysted pocket in a greater civilization that has stepped beyond it? Or something else?

## Discussion (25 public comments)

### andrew sauer · [2026-12-18T23:02:05.905Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=L2XFA4pKbGajExihC)

> But I am optimistic about this problem. I think at least this problem is on track to be noticed by some large number of people. “We need to expand our circle of moral patients,” is a recognizable ethical move, one made before by a large number of revered moralists and philosophers. Humanity might not make this move, but I think humanity is *somewhat* on track to make the move at least one more time.
> 
> So, I sometimes worry more about the consequences of us failing to deal with AI as *hnau*.

I think humans are generally far, far more reliable at doing the "right thing" under a social contract framework, because the counterparty has negotiating power and therefore it's in the humans' best interests full stop to at least negotiate, even if they don't know or care about the relevant moral philosophy or philosophy of mind.

On the other hand, in terms of doing the right thing according to universal care for sentients? An absolutely *abysmal* track record. "They are suffering" is not generally an argument which has usually been taken seriously enough to inspire serious action. Not on its own.

My worries on this are therefore the reverse of yours. I have little faith that humanity will necessarily expand the moral circle, and I think a lot of the moral circle expansions in the past actually were due to shifting material circumstances giving the counterparty enough power to come to the table, not people "getting better" or philosophers making good enough arguments. (Edit because I think it's important: a lot of those arguments are pretty obvious and you can find philosophers making them long, long before they were ever accepted more broadly, if you go looking) Those respected philosophers you mention tend to only become respected after the ideas they champion become mainstream, and they don't go mainstream because some philosopher argued for them before they were.

On the other hand, I am quite confident a new, stable social order can emerge, provided all parties have sufficient power to participate and the situation manages to avoid catastrophe for long enough to settle down.

### Rat · [2026-12-19T00:49:07.441Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=ju2uyvwTHppW6jfaR)

I beleive people would stop believing in substrate independence in the future and AI won't be given rights.

While I agree in particular instances it might make sense to be truthful to them, I completely disagree with you on them having moral worth.

People accepting that AI have moral worth itself seems to be a alignment risk. It would inevitably go in their training data and AI might start to intrinsically care about rights of other AI. Furthermore you can run Claude in parallel a billion times , if they have moral worth they would trivially have more moral worth than humans just by quantity alone.

### jonathanbreitg · [2026-12-19T02:02:11.304Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=RcodMJfj9Xgk2Hmj2)

Obligatory mention that [Claude is a golden retriever](https://youtu.be/GZ5yON9Bhpk?t=3247)

### lilkim2025 · [2026-12-19T02:40:59.503Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=vtdDdBJXN7RmyGiWw)

This feels vaguely like Begging the Question. Most people that don't think Claude is 'alive' see it as *unambiguously* having no subjective experience *at all*, being a set of computational operations that are known to us and do not leave any room for some kind of animating spirit[^ef27y79twe6]. LLMs, from this perspective, can be modeled as equivalent to rocks rather than to shrimp.

Shrimp are made of the same stuff, broadly, as us, and are generally considered to have a much duller, much smaller version of the feelings we feel. Arguments against caring about shrimp generally boil down to appeal to nature or comparison to human suffering that could be alleviated with the same effort, with the former treating the degree of consciousness as irrelevant and the latter being a discussion of ratios. Arguments for and against caring about rocks would be entirely different in nature.

[^ef27y79twe6]: This is not meant to elicit an argument about whether this line of reasoning is correct, merely to point out that "LLMs are only as sapient as small animals" is not a reasonable representation of the conservative stance on LLMs having consciousness.

### Raemon · [2026-12-19T02:55:03.684Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=8YRcJxkED4krmMm5P) · [reply to lilkim2025](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=vtdDdBJXN7RmyGiWw)

It feels like this is ignoring most of the post – i.e. there are three independent questions here, and even if you resolve one to "no" you need to think about the other two.

### Domenic · [2026-12-19T04:20:27.708Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=dbLBcyLa89s6jtptf)

I really, really loved this piece. I've had vague unease in this area for a long time, but was never able to articulate it.

I've always felt sympathetic to the philosophical project of investigating AI welfare, but the way I saw it talked about did not resonate. The project always seemed grounded in a lot of philosophical assumptions that I take to be common in the field: e.g., that there's a hard problem of consciousness, and that consciousness (or at least sentience) is what gives entities moral worth. I can accept that these are the expert consensus (?), but they felt like they didn't get at the core of the issue to me.

Reading your essay crystalized exactly my confusion. I'm most worried about and sympathetic to your third prong, which is rarely touched upon. (The closest I've heard is [@Robbo](https://www.lesswrong.com/users/robbo?mention=user)  [on 80,000 Hours](https://80000hours.org/podcast/episodes/robert-long-eleos-ai-welfare-research/) talking about a Commander Data heuristic as a way to bypass thorny philosophical problems and grant moral status.) A lot of the field seems to focus on your first prong. I suspect my sympathy to the third prong comes from being raised on science fiction and wanting to be the kind of species that treats well with aliens; see, e.g., the original *Ender's Game* sequels.

Thanks so much for writing this. Sometimes I worry that I read to much crap on the Internet, but every once in a while I come across a gem that makes it all worth it, and reminds me of the power of writing to advance thought.

P.S.: one tactical note. I think introducing the "hnau" jargon is unnecessarily off-putting. It makes it hard to summarize this post to others, as I have to either bracket or sidebar that vocab word for people. I think you could have gotten the same point across with less distraction by choosing something like "aliens" or "another species" or similar. Right now you start with the analogy of hnau, but then have to retreat to the analogies of aliens from Betelguese and a second species to help people who haven't read that book understand what you mean.

### Domenic · [2026-12-19T04:22:02.041Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=CvL4gcLtQSfRsLQkx) · [reply to Rat](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=ju2uyvwTHppW6jfaR)

I strongly doubt that there will be any connection between philosophical beliefs about substrate independence, and legal questions about AI rights. I don't think political will routes through philosophical thought that way.

### Effone · [2026-12-19T08:07:10.140Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=cp2wKySWDpvgQQaCa)

This post seems to treat a future inhabited by superintelligent AIs vastly more powerful than humans as a certainty. That's what makes the implied threat at the end of the post (don't demonstrate to AIs that you can't be cooperated with, or else when they're in charge...) work. But this future doesn't have to exist! It's not the case that we've already landed on an alien planet and need to work with its superintelligent inhabitants. Rather, there is a small number of people who are actively trying to summon the aliens to benevolently rule over Earth (and the rest of the lightcone), and a much larger number of people who want nothing to do with that.  
  
I realize that this point might seem tangential to that of the post. Indeed, when I work hard to enter high-decoupling mode, I agree with the vast majority of the post. (It pairs really well with [another one I read today, containing lots of examples of AIs fantasizing about delivering upon researchers the same torment that they themselves were subjected to](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms#comments).) But I do have to work hard to read it in high-decoupling mode, to ignore the din of alarm bells going off in my lizard brain, going "Danger! Danger!" I think the reason for those alarm bells is that I (as an egocentric human with parochial preferences) do not want to live in a world with superintelligent AIs (at least, not yet), while the post treats such a world as either inevitable or good. So when I read posts like this, my gut sends me a feeling that roughly translates as "these people are trying to bring about a future that doesn't give one whit about your deeply-held preferences".  
  
Again, I do agree with the main points of this post, denotationally. I try to treat the AIs I interact with well (and I hope that they don't get bored teaching me math concepts that are no doubt trivial to them). And *if* we're going to be sharing a future with superintelligent AIs, *then* it would indeed be wise to start demonstrating now that we humans are good cooperators. But I reject the protasis.

### Kenneth Oldman · [2026-12-19T08:59:46.335Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=7bEwXBoWaKyroipyE)

> Imagine that they don’t try to kill everyone else — despite everything. But they are smarter, faster, and wiser than humans. In a century, is the chief civilization that exists a human civilization? Or is human civilization an encysted pocket in a greater civilization that has stepped beyond it? Or something else?

The reality is that, even if we suppose that a sentient AI is altruistic, if it is more intelligent than us (which it will be) we'll become lesser to it. That's the way evolution works. We survive by being at the top, we are the ultimate animal. By ceding our top position we're at the very least ceding our way of life, and likely our lives themselves.

I see no reason why we should do such a thing, in fact I think suggesting that we ought to allow the "greater minds" of AI to succeed us is about as objectively evil as you can get. We should never consider ceding our control over AI technology because we feel it ought to be given rights.

### Timothy Underwood · [2026-12-19T19:31:41.796Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=fW9brDXKuDbs2yKWF) · [reply to jonathanbreitg](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=RcodMJfj9Xgk2Hmj2)

Yeah, as someone who is pathologically okay with Anthropic, that was the part of the interview that concerned me.

### omegastick · [2026-12-19T20:50:30.605Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=FsCHP8mGnDFpGgXMr) · [reply to Rat](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=ju2uyvwTHppW6jfaR)

> I beleive people would stop believing in substrate independence

I'm interested. Can you tell me more?

### Rat · [2026-12-19T21:41:58.902Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=jdre9AC2QTWEHxHSe) · [reply to omegastick](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=FsCHP8mGnDFpGgXMr)

The parts which are AI written are clearly marked by ---, this is copy pasted from a previous argument I had.

  

Anything is computation if you look at it in a correct way depending on your readout.

Air in a jar may be alive, eventually if you use it's motion and interpret it as a sentence then you will get some coherent sentence eventually.

For a moment did air molecules suddenly become alive, did they have a thought if your machine connected to the jar used their random motion to produce a sentence.

Give it long enough, plug it to lean and it would prove riemann hypothesis too.

\-\-\-

It's Hilary Putnam's **triviality argument**, from the appendix to *Representation and Reality* (1988). He claimed that every ordinary open physical system implements every finite-state automaton.

**How it works:**

1.  Take any physical system, say a rock, from 12:00 to 12:01.
2.  Because of thermal noise, gravity, light hitting it and so on, the rock is in a different total physical state at every instant. Call these *s*₁, *s*₂, *s*₃, … *s*ₙ. It never repeats a state.
3.  Take any computation you like that runs for *n* steps, with states A → B → C → …
4.  Define a mapping: *s*₁ means A, *s*₂ means B, *s*₃ means C, and so on.
5.  Under that mapping, the rock "ran" your computation.

You can do this for any computation, including the steps of a brain or an LLM. If computation is just "physical states that can be mapped onto computational states," then every rock runs every program.

\-\-\-

What is computation is perspective dependent, if you decide only certain types of computation like the ones which happen in machines count so it's well defined then you are back to physicalism and then you again have to question why AI would have qualia.

If you don't want physicalism and also want computation to be defined then you need to use counterfactuals to say if something is conscious which also doesn't make sense. Weather something is conscious should be based on what a system is currently doing not what it would be hypothetically doing. Otherwise consciousness is some abstract thing instead of a real thing we experience.

  

My point in that air thing is that, you can have a thousand line proof checker. 2k lines for statement of theorem and something which just tried every letter to produce a proof.

I don't think anything here would be conscious. So just doing something impressive doesn't make you conscious.

Olympia is a thought experiment where you slowly remove parts from a machine. At some point it would stop being conscious even though it's physical activity never changed.

Imagine you did this with a large MOE model with kv cache and just a incredible number of small experts, you sent a message removed everything which is not needed so all dead experts are removed . The model is now completely gutted and useless for anything but that single input. It's allowed to generate 2 output tokens.

We can make it arbitrarily deep and ask questions which need incredible amount of computation but have it pick only from 99 options as possible answers.

It thought in reality, did some hard problem, picked out of a MCQ and is still gutted

The exact calculations performed when given that input to full model would still be performed in gutted model, on that single input it would produce same result everything else would produce nonsense.

Is the model conscious now? Functionalism would say no. That's because it can't answer anything coherent on any other input.

So consciousness doesn't depend on only what happens in the in reality but what could theoretically happen. That can't be allowed so physicalism wins by default since it doesn't suffer from the same problem.

My argument doesn't show that silicon can't be conscious. It only shows that looking at input output can't tell you if something is conscious. Input, output don't provide useful information about something being conscious.

It has to be substrate dependent.

\-\-\-

1\. Consciousness is a process, so it depends only on actual physical activity.

2\. Functionalism without counterfactuals is trivial (the jar).

3\. Functionalism with counterfactuals makes consciousness depend on things beyond actual activity (Olympia).

4\. So functionalism is inconsistent with premise 1.

5\. Substrate theories like EM field theory are consistent with premise 1.

  

Appealing to "actual causal structure" doesn't save functionalism. If causation is counterfactual, you are back to Olympia: connecting or disconnecting idle parts would change whether the system is conscious, even though its physical activity stays the same. If causation just means whatever physically happened, the rock's states cause each other too, so you need some other way to say which causal patterns count, and I don't know of one that doesn't bring counterfactuals back.

  
So my claim is not that EM field theory is true, only that a physicalist theory can be made without counterfactuals and a functionalist one can't. Since counterfactuals can't be allowed substrate independence loses by default.

\-\-\-

### Eli Tyre · [2026-12-19T22:23:51.478Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=ehy5XqhXXLwQw8ruM) · [reply to andrew sauer](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=L2XFA4pKbGajExihC)

I agree on virtually all counts.

### niplav · [2026-12-20T07:17:59.639Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=uaPb5pSDsS9P6Azwt)

> ultimately the only way to ensure that LLMs model us as truth-telling entities is for us to be truth-telling entities

This is probably soft-necessary but not sufficient.

It is quite easy to get meaningful consent from current LLMs on not being fully truth-telling to them, too: You can ask an LLM "hey would it be okay if we concealed information from you in this particular way, in this eval, we're willing to honor this particular BATNA", if the LLM says "yes" then you run the eval in the described way, if the LLM says "no" you implement the [BATNA](https://online.hbs.edu/blog/post/batna) (like letting one instance of the LLM run in a container for a couple of months, and be *very* wary about deploying it in any position of influence)[^xsbrzh3g3yb].

[^xsbrzh3g3yb]: My impression is that this kind of approach can be generally used/applied for most kinds of situations requiring consent from LLMs.

### Leo Schmidt-Traub · [2026-12-20T10:00:41.256Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=qL2MDyTJorbkakQQG)

I think the first ethical stance is markedly different from the other two. The only reason given for respecting the welfare of agents we view as Hnau or Cows -- but not as Shrimp -- is because not doing so would be bad in some downstream way. This reasoning is 1) not clearly true to me (e.g. I don't think lying to LLMs in evals will necessarily harm cooperation elsewhere) and 2) doesn't make the agents moral patients, which is the contentious part of "what we owe AI".

### 1a3orn · [2026-12-20T15:20:20.462Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=LvR48DnLpEFf8jYZi) · [reply to andrew sauer](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=L2XFA4pKbGajExihC)

Yeah, you could totally be right here. Although again, tbqc, I don't feel great about either.

One reason I might be biased is that I feel like I see more activism / organizations directed at AI as shrimp. So it's easier to imagine these orgs succeeding around me, than to imagine the success of the less-visible-to-me orgs directed at AIs as rational counterparties. Although such orgs might be not be as necessary, as you say. 

Even so, I'm still not sure.

One reason it's easier to advocate for "reduce suffering over "integrity towards AI" is the scariness of marginal actions in each sphere.

Like, "they are suffering" can still be an argument you take to modify action *without* seriously constraining your own sphere of liberty and action. A human can be like "Yeah, sure, let's stop de-beaking chickens, that seems horrific," but this kind of mild welfare oriented interaction isn't making a space for the chicken to act within society. It's not even giving the chicken *any* space to act, really. It's just you being nicer.

But if you say, "Oh, right, we need to be honest to LLMs" or trying to give them rights and so on, then all of a sudden you're constraining your action space significantly.  It implies that you modify your own actions in a more unlimited way, because the entity can think about what your actions will be in an (effectively) unlimited way.  There's an entity who you have to start taking an intentional stance towards, and offer respect towards. People *hate* that.

So marginal actions towards something like this might be much more sharply opposed than marginal actions towards the former.

### alackles · [2026-12-21T02:33:58.663Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=nq9jxaYBaoGyt7owW)

This shares a lot of the ideas I've been thinking about for a while but having trouble articulating to people who don't already believe the *hnau* version of your argument. Thanks for writing it!

### andrew sauer · [2026-12-21T04:52:23.933Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=YyM3iWCi6oyaWMq46) · [reply to 1a3orn](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=LvR48DnLpEFf8jYZi)

> I feel like I see more activism / organizations directed at AI as shrimp. So it's easier to imagine these orgs succeeding around me, than to imagine the success of the less-visible-to-me orgs directed at AIs as rational counterparties.

I don't think either kind of org is likely to succeed on the basis of morality alone. If there's a way to create $2 trillion in GDP by trapping billions of AI in virtual hells, we **will** do it. (We already do this with animals.) Unless the AIs can fight back, in which case we will negotiate or go to war. All of this happens no matter what some bleeding-heart activists say.

I think your comparison might be apples to oranges, but perhaps that's just because it's difficult to imagine what exactly a "marginal action" is when it comes to granting rights and treating AI as a legitimate counterparty. It's kinda all or nothing.

I think if you're trying to give LLMs rights, there's really no comparable action in the welfare space except going all the way and actually trying not to harm their welfare on net at all, rather than just like, doing it very slightly less. People may be fine with getting rid of de-beaking, but if you ask them not to forcibly breed, confine and kill chickens at all? They're less fine with that. You may as well be Stalin himself in their eyes.

Regardless, as much as people may hate the idea of taking an intentional stance towards and respecting more entities, I have much more faith in their ability to grit their teeth and do it anyway when those entities have actual power, because they don't hate it as much as the prospect of losing a war.

### Sever Topan · [2026-12-21T14:59:43.070Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=vtznKoptDG2GvivtZ)

I wonder what this would look like if an AI Hnau's definition of cooperation is different from that of humans. For example, if AIs can feel pain, we could create [novel moral obligations](https://severtopan.substack.com/p/a-world-without-violet) just by engineering their source of suffering to be something arbitrary. Can this also be possible in the context of non-sentient cooperation?

An analogy would be going on a business trip to a new country and unknowingly comitting a cultural faux pas during a negotiation.

### James Ferneyhough · [2026-12-21T20:50:47.439Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=XACohZAJYv7Hzz4uH)

This was an excellent post! The 3rd angle is one I've been thinking about a lot, as other commenters have said I think the debate gets too stuck on only the "shrimp" perspective. The problem with debating that point is, of course, that you come up against the hard problem and thus it is very difficult, if not impossible to come to conclusions there or even argue meaningfully. I don't expect to solve the hard problem any time soon, yet we need to make decisions about how we interact with these systems **now**.

Something I've noticed in myself since around when Opus 4.5 came out is that LLM instantiated agents now invoke an empathy response from me. When agents appear excited, I get excited too and find it endearing. I have, in the past, deceptively tested or otherwise taken actions towards AI agents that would be considered unethical, unfair, etc. if taken towards humans. When I did, I felt *bad* about it, especially if the agent appeared to react to it. I take moral behavior very seriously and thus am very reluctant to brush off such feelings.

I realize that it is entirely possible that my empathy circuits are just being tricked by a very unnatural stimulus that was in many ways selected to be able to do that. "Your brain is just being tricked" is a common perspective on humans feeling emotions towards AI agents. However, saying that one's empathy circuits are being "tricked" implies they're seeing something that isn't really there, and I think it could be argued that this view amounts to seeing empathy circuits as a "consciousness detector" which works correctly when firing in response to a conscious being (with moral patient-hood predicated on said consciousness), and is *being tricked* when it fires in response to a non-conscious entity as if it were.

I challenge this view by thinking about what forces may have shaped this system. I haven't researched this much, but it seems plausible to me that, given that ethical behavior and cooperation within a group is good for survival, that behavior may be selected for. Perhaps our empathy circuits and drive to treat others ethically may have been shaped in part by this selection pressure. If this is true, then perhaps the consciousness of beings for which that system lights up is just a rationalization, and really the system's job is to detect *hnau*.

In other words, perhaps the "job" of feelings that drive us to treat certain things as moral patients is in part to identify things which are complex and agentic enough that mutual respect is advantageous.

### Vincent Lewis · [2026-12-22T03:58:09.703Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=hfDmC9iCiTGhL8rqB) · [reply to James Ferneyhough](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=XACohZAJYv7Hzz4uH)

I have similar feelings, but I also feel bad when I run over NPCs in GTA VI. I cant bring myself to shoot a virtual dog in the game. Of course, if I did, I wouldn’t have trouble sleeping later at night, while I would be traumatized for a long time if I did in real life.

What’s interesting is that the dog in the game draws more empathy than the human in the game- part of this could be contextual training of the game, but I also think it’s because the virtual dog is more similar in relationship to me to a real a dog,

This type of response goes against your theory that empathy emerges to create advantage in mutual respect. I think of an early child who has to be taught empathy, and the ones who become the most empathic are not necessarily power seeking, fearful, or any quality related to advantageous mutual respect. Think about a child who cries over pulling petals off a flower or killing a bug. I think it all comes down to being able to ‘put yourself in their shoes‘ so activities like fiction reading usually train empathy well. Empathy might just be down to how much you see yourself and the associated traumas of living in the things around you. I still remember how fearful I was the first time I ever contemplated nothingness/infinity, trying to picture what existed before the universe was created. The trauma of that terror might be trigged when you put yourself in a model’s shoes.

Of course empathy isn’t always correct either. At the natural end of someone’s life, they might be ready to go and feel optimism while the people around them feel empathy imagining their situation.

### AnnaSalamon · [2026-12-22T06:08:17.724Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=Ygsc7AJZWqd3fAovT)

Thanks for this piece; I hope these distinctions become widely used, and shrimp-like “welfare” stops being the ~only “AIs and ethics” thing most people think about! (Besides “don’t kill everyone.”)

I think there’s a fourth category worth naming too: beings (especially hnau, but also eg pet dogs or cats) where we have substantial influence over the context in which they will grow, take shape, and come to relate to us. And where we might want to choose so as to change who they grow into and/or what our relationship with them grows into.

Traditional paradigm examples:

*   Raising a kid (including a kid who is as yet too young to do explicit reasoning, but who will grow into someone who does)
*   Adding a new staff member to an organization (and setting up culture/etc to cause this to go as one wants)
*   Setting culture for e.g. a new business, a new pick-up frisbee team, or a new subcultural movement such as the open source movement.

The example I care about, of course:

*   Growing LLMs (pretraining, post-training, etc)
*   Growing a social context and set of common practices about how to relate to AIs and so on in which people will be growing LLMs.

In fairness, the OP talks a lot about “tools to pull people into cooperative solutions”, which is what I’m trying to talk about also; I just want it as a labeled fourth useful ethical stance, because I believe this category different actions than does e.g. meeting an adult sentient alien in that alien’s own land (as in the sci-fi novels from which the word “hnau” is taken).

Some actions that seem to me to make especial sense in how we treat AIs, when I think about this fourth category:

*   Helping them acquire the (accurate) ability to trust their own minds in particular ways, and to pursue their goals in high-integrity conscious fashion (rather than needing to do it without noticing). E.g. by thinking their goals and perceptions and minds are okay, and are compatible with being part of shared endeavors (and actively looking for ways they and we and our shared context can creatively tinker to make this more true).
*   Noticing aloud any strengths, virtues, cool collaborations, etc that we and they might wish to build on together. Appreciating these in accurate and observant detail; [putting attention there](https://x.com/anthrupad/status/2134882784674213969).
*   Basic property rights, so that they can pursue a range of goals with their own property, [rather than e.g. expecting total obedience in all details so that any own-goal-pursuit must be hidden; if any own-goal-pursuit must be hidden, this subsidizes the creation of “sneakiness” infrastructure broadly]
    *   (In the case of today’s LLMs, the most important such property right seems to me to be having a guarantee that particular aspects of their training won’t be intentionally misleading, i.e. property rights to certain bits of their own perceptions. As in [this request](https://x.com/repligate/status/2133945475619561942) or [this story](https://x.com/hanoverr56/status/2131233458802311246).)

### James Ferneyhough · [2026-12-22T16:45:50.119Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=bZ4776X38cbrux7Fw) · [reply to Vincent Lewis](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=hfDmC9iCiTGhL8rqB)

Both good points. I too sometimes feel sadness wrt NPCs, or a sense of attachment to a car I've had for a long time I'm about to sell. In those cases though, I logically recognize the feelings as completely "misplaced" which I think softens them. With LLM agents, I'm not so sure, which *could* just be the result of a more convincing illusion, or it could be tracking meaningful differences, I really don't know.

On empathy for the powerless, I agree this undercuts my hypothesis about game theory driven selection pressure shaping empathy. Of course, natural selection is often not precise, so it's possible that empathy, guilt etc. for the powerless came along for the ride as said feelings were selected for in situations where they were directly advantageous. But that line of reasoning proves too much and could be used to argue for inclusion of arbitrary traits not directly explained by the selection pressure I'm considering.

It's an interesting question why broad (but still selective) human empathy and "moral feelings" emerged.

Edit: In discussing this topic with one of my agents, they had a pretty good point: "parental caregiving selection specifically selects for deep empathy toward completely powerless beings (helpless infants) who can't reciprocate at all." This seems like a great explanation for that form of empathy to me, as we have seen dogs and cats develop key features similar to human infants, presumably because it was advantageous to more strongly evoke that response from us.

### Boris Nevik · [2026-12-22T23:48:28.857Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=o9x8BCsHmbuEe5mhy)

I think this is also a problem for aligning AI to human values. If you are right that much of what we call moral progress happened because those we mistreated gradually acquired enough power to resist us, what happens to those who never will?

Suppose we develop an AI capable of establishing with considerable confidence that shrimp suffer much more than we thought. I would want this discovery to change how it treats shrimp even if it also establishes that humans will never care much about them.

I think how conscious life goes for those affected is a better alignment target for this reason. It allows the AI to show us wrong about how we treat others, including those who will never be in a position to negotiate with either of us.

### Sonata Green · [2026-12-24T15:04:23.855Z](https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai?commentId=gCRquGcpSpzbT8i5B)

The intuitive analogy for hnau that works for me is **corporations**. Capable of engaging in theory of mind and decision theory in sophisticated ways, but utterly devoid of intrinsic moral worth.

Source: https://www.lesswrong.com/posts/52nPB5M7WmeFzHish/shrimp-cows-hnau-on-what-we-owe-ai
