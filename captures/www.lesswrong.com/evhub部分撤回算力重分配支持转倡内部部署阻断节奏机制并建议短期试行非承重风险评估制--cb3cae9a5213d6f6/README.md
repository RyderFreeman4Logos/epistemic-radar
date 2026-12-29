# Summary

evhub部分撤回对基于算力重新分配节奏机制的支持，转而倡导以内部部署阻断为核心的节奏政策。他认为监管者应拥有对新前沿模型内部部署的阻断权，这比单纯限制研发算力更为关键。他建议短期试行非承重的风险评估制度，长期建立胜任的风险评估体系，以确保实现实质性的AI发展减速，从而提升安全性。

Source: https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK


---

[Linked comment](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

# evhub's Shortform

evhub

[No public post body returned.]

## Discussion (342 public comments)

### evhub · [2022-06-11T00:43:35.972Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cPPvFFLLkMuh9k5Zx)

This is a list of random, assorted AI safety ideas that I think somebody should try to write up and/or work on at some point. I have a lot more than this in my backlog, but these are some that I specifically selected to be relatively small, single-post-sized ideas that an independent person could plausibly work on without much oversight. That being said, I think it would be quite hard to do a good job on any of these without at least chatting with me first—though feel free to message me if you’d be interested.

* What would be necessary to build a good [auditing game](https://www.alignmentforum.org/posts/cQwT8asti3kyA62zc/automating-auditing-an-ambitious-concrete-technical-research) benchmark?
* How would [AI safety AI](https://www.alignmentforum.org/posts/fYf9JAwa6BYMt8GBj/link-a-minimal-viable-product-for-alignment) work? What is necessary for it to go well?
* How do we avoid end-to-end training while staying competitive with it? Can we use transparency on end-to-end models to identify useful modules to train non-end-to-end?
* What would it look like to do interpretability on end-to-end trained probabilistic models instead of end-to-end trained neural networks?
* Suppose you had a language model that you knew was in fact a good generative model of the world and that this property continued to hold regardless of what you conditioned it on. Furthermore, suppose you had some prompt that described some agent for the language model to simulate (Alice) that in practice resulted in aligned-looking outputs. Is there a way we could use different conditionals to get at whether or not Alice was deceptive (e.g. prompt the model with “DeepMind develops perfect transparency tools and provides an opportunity for deceptive models to come clean and receive a prize before they’re discovered.”).
* Argue for the importance of ensuring that the state-of-the-art in “[using AI for alignment](https://www.alignmentforum.org/posts/fYf9JAwa6BYMt8GBj/link-a-minimal-viable-product-for-alignment)” never lags behind as a capability compared to where it could be given just additional engineering effort.
* What does inner alignment look like in the context of models with access to memory (e.g. a retrieval database)?
* Argue for doing scaling laws for phase changes. We have found some phase changes in models—e.g. the [induction bump](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)—but we haven’t yet really studied the extent to which various properties—e.g. Honesty—generalize across these sorts of phase changes.
* Humans rewarding themselves for finishing their homework by eating candy suggests a plausible mechanism for [gradient hacking](https://www.alignmentforum.org/posts/uXH4r6MmKPedk8rMA/gradient-hacking).
* If we see precursors to deception (e.g. non-myopia, self-awareness, etc.) but suspiciously don’t see deception itself, that’s evidence for deception.
* The more model’s objectives vary depending on exact setup, randomness, etc., the less likely deceptive models are to want to cooperate with future deceptive models, thus making defection earlier more likely.
* China is not a strategically relevant actor for AI, at least in short timeline scenarios—they are too far behind, their GDP isn’t growing fast enough, and their leaders aren’t very good at changing those things.
* If you actually got a language model that was a true generative model of the world that you could get arbitrary conditionals from, that would be equivalent to having access to a quantum suicide machine.
* Introduce the concept of how factored an alignment solution is in terms of how easy it is to turn up or down alignment relative to capabilities—or just swap out an aligned goal for a misaligned one—as an important axis to pay attention to. Currently, things are very factored—alignment and capabilities are both heavily dependent on dataset, reward, etc.—but that could change in the future.
* Argue that wireheading, unlike many other reward gaming or reward tampering problems, is unlikely in practice because the model would have to learn to value the actual transistors storing the reward, which seems exceedingly unlikely in any natural environment.
* How has transparency changed over time—[Chris claims](https://www.alignmentforum.org/posts/X2i9dQQK3gETCyqh2/chris-olah-s-views-on-agi-safety) it's easier to interpret later models; is that true?
* Which AI safety proposals are most likely to fail safely? Proposals which have the property that the most likely way for them to fail is just not to work are better than those that are most likely to fail catastrophically. In the former case, we’ve sacrificed some of our [alignment tax](https://forum.effectivealtruism.org/posts/63stBTw3WAW6k45dY/paul-christiano-current-work-in-ai-alignment), but still have another shot.
* What are some plausible scenarios for how a model might be [suboptimality deceptively aligned](https://www.alignmentforum.org/posts/iydwbZhATANhjoGP7/more-variations-on-pseudo-alignment)?
* What can we learn about AI safety from the domestication of animals? Does the success of domesticating dogs from wolves provide an example of how to train for corrigibility? Or [did we just make them dumber via the introduction of something like William’s syndrome](https://www.science.org/doi/10.1126/sciadv.1700398)?

I'll continue to include more directions like this in the comments here.

### Raemon · [2022-06-11T00:50:14.816Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=tGogSxHjRJbqjSnLy) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cPPvFFLLkMuh9k5Zx)

I'd just make this a top level post.

### evhub · [2022-06-14T21:57:24.583Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mHYcuc9nwabEoHFpJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cPPvFFLLkMuh9k5Zx)

* Other search-like algorithms like inference on a Bayes net that also do a good job in diverse environments also have the problem that their capabilities generalize faster than their objectives—the fundamental reason being that the regularity that they are compressing is a regularity only in capabilities.
* Neural networks, by virtue of running in constant time, bring algorithmic equality all the way from uncomputable to EXPTIME—not a large difference in practice.
* One way to think about the core problem with [relaxed adversarial training](https://www.alignmentforum.org/posts/9Dy5YRaoCxH9zuJqa/relaxed-adversarial-training-for-inner-alignment) is that when we generate distributions over intermediate latent states (e.g. activations) that trigger the model to act catastrophically, we don't know how to guarantee that those distributions over latents actually correspond to some distribution over inputs that would cause them.

### evhub · [2022-06-14T21:59:11.461Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nt9GmGNhwN4RRbh6j) · [reply to Raemon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=tGogSxHjRJbqjSnLy)

I want this more as a reference to point specific people (e.g. MATS scholars) to than as something I think lots of people should see—I don't expect most people to get much out of this without talking to me. If you think other people would benefit from looking at it, though, feel free to call more attention to it.

### Raemon · [2022-06-14T22:03:01.123Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HbrkAgLAPzgdZk7S3) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nt9GmGNhwN4RRbh6j)

Mmm, maybe you're right (I was gonna say "making a top-level post which includes 'chat with me about this if you actually wanna work on one of these'", but it then occurs to me you might already be maxed out on chat-with-people time, and it may be more useful to send this to people who have already passed some kind of 'worth your time' filter)

### Johannes C. Mayer · [2022-06-20T17:20:28.330Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xwwSQfMhjZQmLuEXa) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cPPvFFLLkMuh9k5Zx)

About the following point:

"Argue that wireheading, unlike many other reward gaming or reward tampering problems, is unlikely in practice because the model would have to learn to value the actual transistors storing the reward, which seems exceedingly unlikely in any natural environment."

Well, that seems to be what happened in the case of rats and probably many other animals. Stick an electrode into the reward center of the brain of a rat. Then give it a button to trigger the electrode. [Now some rats will trigger their reward centers and ignore food](https://doi.apa.org/doiLanding?doi=10.1037%2Fh0022365).

Humans value their experience. A pleasant state of consciousness is actually intrinsically valuable to humans. Not that this is the only thing that humans value, but it is certainly a big part.

It is unclear how this would generalize to artificial systems. We don't know if, or in what sense they would have experience, and why that would even matter in the first place. But I don't think we can confidently say that something computationally equivalent to "valuing experience", won't be going on in artificial systems we are going to build.

So somebody picking this point would probably need to address this point and argue why artificial systems are different in this regard. The observation that most humans are not heroin addicts seems relevant. Though the human story might be different if there were no bad side effects and you had easy access to it.  This would probably be more the situation artificial systems would find themselves in. Or in a more extreme case, imagine [soma](https://en.wikipedia.org/wiki/Brave_New_World) but you live longer.

In short: Is valuing experience perhaps computationally equivalent to valuing transistors storing the reward? Then there would be real-world examples of that happening.

[I have a related draft on this.](https://docs.google.com/document/d/1vkm2R1Fp6v4kx3dY0-4w8_dAjIQgLCXpRNNdSsxrLo8/edit?usp=sharing)

### TurnTrout · [2022-06-20T23:34:39.292Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NYJAsmyAWq6uyWHYJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cPPvFFLLkMuh9k5Zx)

> *   Argue that wireheading, unlike many other reward gaming or reward tampering problems, is unlikely in practice because the model would have to learn to value the actual transistors storing the reward, which seems exceedingly unlikely in any natural environment.

Humans don't wirehead because reward reinforces the thoughts which the brain's credit assignment algorithm deems responsible for producing that reward. Reward is not, in practice, that-which-is-maximized -- reward is the *antecedent-thought-reinforcer*, it reinforces that which produced it. And when a person does a rewarding activity, like licking lollipops, *they are thinking thoughts about reality* (like "there's a lollipop in front of me" and "I'm picking it up"), and so these are the thoughts which get reinforced. This is why many human values are about latent reality and not about the human's beliefs about reality or about the activation of the reward system.

### evhub · [2022-06-21T23:38:18.337Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QEsxDiKrPWrsCZYC2) · [reply to TurnTrout](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NYJAsmyAWq6uyWHYJ)

It seems that you're postulating that the human brain's credit assignment algorithm is so bad that it can't tell what high-level goals generated a particular action and so would give credit just to thoughts directly related to the current action. That seems plausible for humans, but my guess would be against for advanced AI systems.

### Johannes C. Mayer · [2022-06-24T22:49:21.847Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=kJHknifsZaipv4KXd) · [reply to TurnTrout](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NYJAsmyAWq6uyWHYJ)

That seems to imply that humans would continue to wirehead conditional on that they started wireheading.

### TurnTrout · [2022-06-25T23:27:02.035Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ncLHWcgYv5aTmNsEq) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QEsxDiKrPWrsCZYC2)

No, I don't intend to postulate that. Can you tell me a mechanistic story of how better credit assignment would go, in your worldview?

### evhub · [2022-07-06T20:46:30.809Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KrEsxNqLLhZ9pPPAD) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mHYcuc9nwabEoHFpJ)

* Ensembling as an AI safety solution is a bad way to spend down our alignment tax—training another model brings you to 2x compute budget, but even in the best case scenario where the other model is a totally independent draw (which in fact it won't be), you get at most one extra bit of optimization towards alignment.
* Chain of thought prompting can be thought of as creating an average speed bias that might disincentivize deception.

### evhub · [2022-08-03T03:40:44.849Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nFPayqyPRsQsFGXCX) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KrEsxNqLLhZ9pPPAD)

* A deceptive model doesn't have to have some sort of very explicit check for whether it's in training or deployment any more than a factory-cleaning robot has to have a very explicit check for whether it's in the jungle instead of a factory. If it someday found itself in a very different situation than currently (training), it would reconsider its actions, but it doesn't really think about it very often because during training it just looks too unlikely.

### TurnTrout · [2022-10-07T04:07:08.741Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=kTnmkGnn9ddtsk9ef) · [reply to Johannes C. Mayer](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=kJHknifsZaipv4KXd)

Yes, I think they indeed would.

### David Lorell · [2022-12-03T04:19:08.671Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=6Ewk444TXG4SxijNj) · [reply to TurnTrout](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ncLHWcgYv5aTmNsEq)

Disclaimer: At the time of writing, this has **not** been endorsed by Evan.  
  
I can give this a go.  
  
Unpacking Evan's Comment:  
My read of Evan's comment (the parent to yours) is that there are a bunch of learned high-level-goals ("strategies") with varying levels of influence on the tactical choices made, and that a well-functioning end-to-end credit-assignment mechanism would propagate through action selection ("thoughts directly related to the current action" or "tactics") all the way to strategy creation/selection/weighting. In such a system, strategies which decide tactics which emit actions which receive reward are selected for at the expense of strategies less good at that. Conceivably, strategies aiming directly for reward would produce tactical choices more highly rewarded than strategies not aiming quite so directly.  
  
One way for this not to be how humans work would be if reward did *not* propagate to the strategies, and they were selected/developed by some other mechanism while reward only honed/selected tactical cognition. (You could imagine that "strategic cognition" is that which chooses bundles of context-dependent tactical policies, and "tactical cognition" is that which implements a given tactic's choice of actions in response to some context.) This feels to me close to what Evan was suggesting you were saying is the case with humans.  
  
One Vaguely Mechanistic Illustration of a Similar Concept:  
A similar way for this to be broken in humans, departing just a bit from Evan's comment, is if the credit assignment algorithm *could* identify tactical choices with strategies, but not equally reliably across all strategies. As a totally made up concrete and stylized illustration: Consider one evolutionarily-endowed credit-assignment-target: "Feel physically great,"  and two strategies: wirehead with drugs (WIRE), or be pro-social (SOCIAL.) Whenever WIRE has control, it emits some tactic like "alone in my room, take the most fun available drug" which takes actions that result in $X_w$ physical pleasure over a day. Whenever SOCIAL has control, it emits some tactic like "alone in my room, abstain from dissociative drugs and instead text my favorite friend" taking actions which result in $X_s$ physical pleasure over a day.   
  
Suppose also that asocial cognitions like "eat this" have poorly wired feed-back channels and the signal is often lost and so triggers credit-assignment only some small fraction of the time. Social cognition is much better wired-up and triggers credit-assignment every time. Whenever credit assignment is triggered, once a day, reward emitted is 1:1 with the amount of physical pleasure experienced that day.  
  
Since WIRE only gets credit a fraction of the time that it's due, the average reward (over 30 days, say) credited to WIRE is $<< X_w*30$. If and only if $X_w >> X_s$, like if the drug is heroin or your friends are insufficiently fulfilling, WIRE will be reinforced more relative to SOCIAL. Otherwise, even if the drug is somewhat more physically pleasurable than the warm-fuzzies of talking with friends, SOCIAL will be reinforced more relative to WIRE.  
  
Conclusion:  
I think Evan is saying that he expects advanced reward-based AI systems to have no such impediments by default, even if humans do have something like this in their construction. Such a stylized agent without any signal-dropping would reinforce WIRE over SOCIAL every time that taking the drug was even a tiny bit more physically pleasurable than talking with friends.  
  
Maybe there is an argument that such reward-aimed goals/strategies would *not* produce the most rewarding actions in many contexts, or for some other reason would not be selected for / found in advanced agents (as Evan suggests in encouraging someone to argue that such goals/strategies require concepts which are unlikely to develop,) but the above might be in the rough vicinity of what Evan was thinking.  
  
*REMINDER: At the time of writing, this has **not** been endorsed by Evan.*

### TurnTrout · [2022-12-22T16:44:18.394Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cmWvLENnvgigPNtvv) · [reply to David Lorell](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=6Ewk444TXG4SxijNj)

Thanks for the story! I may comment more on it later.

### evhub · [2023-01-11T20:43:08.693Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9mdkSsBe5amEYfjpe)

If you want to produce warning shots for deceptive alignment, you're faced with a basic sequencing question. If the model is capable of reasoning about its training process before it's capable of checking a predicate like RSA-2048, then you have a chance to catch it—but if it becomes capable of checking a predicate like RSA-2048 first, then any deceptive models you build won't be detectable.

### evhub · [2023-03-07T23:34:15.569Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BP6mz3f2AYxtvPjjq)

Listening to [this John Oliver](https://www.youtube.com/watch?v=Sqa8Zo2XWc4&skip_registered_account_check=true&themeRefresh=1), I feel like getting broad support behind transparency-based safety standards might be more possible than I previously thought. He emphasizes the "if models are doing some bad behavior, the creators should be able to tell us why" point a bunch and it's in fact a super reasonable point. It seems to me like we really might be able to get enough broad consensus on that sort of a point to get labs to agree to some sort of standard based on it.

### Raemon · [2023-03-08T00:11:27.817Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=4CsdbigK2S2NLKJGD) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BP6mz3f2AYxtvPjjq)

Yeah I also felt some vague optimism about that.

### Ruby · [2023-03-08T00:20:24.101Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bTSJSpmYcJE4jqEg7) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BP6mz3f2AYxtvPjjq)

The hard part to me now seems to be in crafting some kind of useful standard rather than one in hindsight makes us go "well that sure have everyone a false sense of security".

### evhub · [2023-06-29T18:10:50.450Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ybrAtksnRG634efqX)

Here's a simple argument that I find quite persuasive for why you should have linear returns to whatever your final source of utility is (e.g. human experience of a fulfilling life, which I'll just call "happy humans"). Note that this is not an argument that you should have linear returns to resources (e.g. money). The argument goes like this:

1. You have some returns to happy humans (or whatever else you're using as your final source of utility) in terms of how much utility you get from some number of happy humans existing.
2. In most cases, I think those returns are likely to be diminishing, but nevertheless monotonically increasing and differentiable. For example, maybe you have logarithmic returns to happy humans.
3. [We happen to live in a massive multiverse](https://www.lesswrong.com/posts/2D9s6kpegDQtrueBE/multiple-worlds-one-universal-wave-function). (Imo the Everett interpretation is settled science, and I don't think you need to accept anything else to make this go through, but note that we're only depending on the existence of any sort of big multiverse here—the one that the Everett interpretation gives you is just the only one that we know is guaranteed to actually exist.)
4. In a massive multiverse, the total number of happy humans is absolutely gigantic (let's ignore infinite ethics problems, though, and assume it's finite—though I think this argument still goes through in the infinite case, it just then depends on whatever infinite ethics framework you like).
5. Furthermore, the total number of happy humans is mostly insensitive to anything you can do, or anything happening locally within this universe, since this universe is only a tiny fraction of the overall multiverse. (Though you could get out of this by claiming that what you really care about is happy humans per universe, that's a pretty strange thing to care about—it's like caring about happy humans per acre.)
6. As a result, the effective returns to happy humans that you are exposed to within this universe reflect only the local behavior of your overall returns. (Note that this assumes "happy humans" are fungible, which I don't actually believe—I care about the overall diversity of human experience throughout the multiverse. However, I don't think that changes the bottom line conclusion, since, if anything, centralizing the happy humans rather than spreading them out seems like it would make it easier to ensure that their experiences are as diverse as possible.)
7. As anyone who has taken any introductory calculus will know, the local behavior of any differentiable function is linear.
8. Since we assumed that your overall returns were differentiable and monotonically increasing, the local returns must be linear with a positive slope.

### TAG · [2023-06-29T18:29:04.516Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GZMw4bcfaAYBkGzhG) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ybrAtksnRG634efqX)

>[We happen to live in a massive multiverse](https://www.lesswrong.com/posts/2D9s6kpegDQtrueBE/multiple-worlds-one-universal-wave-function). (Imo the Everett interpretation is settled science,

Reply to the objections before you say that.

### Max H · [2023-06-29T18:37:25.424Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rmrc9A72Q32EyEpCt) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ybrAtksnRG634efqX)

> Furthermore, the total number of happy humans is mostly insensitive to anything you can do, or anything happening locally within this universe, since this universe is only a tiny fraction of the overall multiverse.


Not sure about this. Even if I think I am only acting locally, my actions and decisions could have an effect on the larger multiverse. When I do something to increase happy humans in my own local universe, I am potentially deciding / acting for everyone in my multiverse neighborhood who is similar enough to me to make similar decisions for similar reasons.

### evhub · [2023-06-29T20:01:42.224Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wqteLYCmcm8oGDknv) · [reply to Max H](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rmrc9A72Q32EyEpCt)

I agree that this is the main way that this argument could fail. Still, I think the multiverse is too large and the correlation not strong enough across very different versions of the Earth for this objection to substantially change the bottom line.

### Wei Dai · [2023-06-29T21:20:58.934Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FwurDofPihiZieqmN) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ybrAtksnRG634efqX)

You're assuming that your utility function should have the general form of valuing each "source of utility" independently and then aggregating those values (such that when aggregating you no longer need the details of each "source" but just their values). But in [The Moral Status of Independent Identical Copies](https://www.lesswrong.com/posts/DNyMJmLf5o26seqvX/the-moral-status-of-independent-identical-copies) I found this questionable (i.e., conflicting with other intuitions).

### evhub · [2023-06-30T02:38:25.294Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xEqeRxkivcTpDGqHJ) · [reply to Wei Dai](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FwurDofPihiZieqmN)

This is the fungibility objection I address above:

> Note that this assumes "happy humans" are fungible, which I don't actually believe—I care about the overall diversity of human experience throughout the multiverse. However, I don't think that changes the bottom line conclusion, since, if anything, centralizing the happy humans rather than spreading them out seems like it would make it easier to ensure that their experiences are as diverse as possible.

### Wei Dai · [2023-06-30T04:15:00.970Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BrRbcqXwJRiZP5tuh) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xEqeRxkivcTpDGqHJ)

Ah, I think I didn't understand that parenthetical remark and skipped over it. Questions:

1. I thought your bottom line conclusion was "you should have linear returns to whatever your final source of utility is" and I'm not sure how "centralizing the happy humans rather than spreading them out seems like it would make it easier to ensure that their experiences are as diverse as possible" relates to that.
2. I'm not sure that the way my utility function deviates from fungibility is "I care about overall diversity of human experience throughout the multiverse". What if it's "I care about diversity of human experience in this Everett branch" then I could get a non-linear diminishing returns effect where as humans colonize more stars or galaxies, each new human experience is more likely to duplicate an existing human experience or be too similar to an existing experience so that its value has to be discounted.

### Lukas Finnveden · [2023-07-05T21:44:12.794Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Dpk6Cffo58jE3irfe) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ybrAtksnRG634efqX)

> (Though you could get out of this by claiming that what you really care about is happy humans per universe, that's a pretty strange thing to care about—it's like caring about happy humans per acre.)

My sense is that many solutions to infinite ethics look a bit like this. For example, if you use UDASSA, then a single human who is alone in a big universe will have a shorter description length than a single human who is surrounded by many other humans in a big universe. Because for the former, you can use pointers that specify the universe and then describe sufficient criteria to recognise a human, but for the latter, you need to nail down exact physical location or some other exact criteria that distinguishes a specific human from every other human.

### evhub · [2023-07-05T21:55:04.737Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Tbk5zWBRbeQYG48Jc) · [reply to Lukas Finnveden](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Dpk6Cffo58jE3irfe)

I agree that UDASSA might introduce a small effect like this, but my guess is that the overall effect isn't enough to substantially change the bottom line. Fundamentally, being separated in space vs. being separated across different branches of the wavefunction seem pretty similar in terms of specification difficulty.

### Lukas Finnveden · [2023-07-05T22:55:49.042Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FbounQTLAoTpHNPfC) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Tbk5zWBRbeQYG48Jc)

> being separated in space vs. being separated across different branches of the wavefunction seem pretty similar in terms of specification difficulty

Maybe? I don't really know how to reason about this.

If that's true, that still only means that you should be linear for gambles that give different results in different quantum branches. C.f. [logical vs. physical risk aversion](https://www.lesswrong.com/posts/dt4z82hpvvPFTDTfZ/six-ai-risk-strategy-ideas#Logical_vs_physical_risk_aversion).

Some objection like that might work more generally, since some logical facts will mean that there are far less humans in the universe-at-large, meaning that you're at a different point in the risk-returns curve. So when comparing different logical ways the universe could be, you should not always care about the worlds where you can affect more sentient beings. If you have diminishing marginal returns, you need to be thinking about some more complicated function that is about whether you have a comparative advantage at affecting more sentient beings in worlds where there is overall fewer sentient beings (as measured by some measure that can handle infinities). Which matters for stuff like [whether you should bet on the universe being large](https://www.lesswrong.com/posts/BNbxueXEcm6dCkDuk/is-the-potential-astronomical-waste-in-our-universe-too).

### evhub · [2023-07-06T00:03:52.877Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=X3sSMXpsqENN74Wam) · [reply to Wei Dai](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BrRbcqXwJRiZP5tuh)

1. The thing I was trying to say there is that I think the non-fungibility concern pushes in the direction of superlinear rather than sublinear local returns to "happy humans" per universe. (Since concentrating the "happy humans" likely makes it easier to ensure that they're all different.)
2. I agree that this will depend on exactly in what way you think your final source of utility is non-fungible. I would argue that "diversity of human experience in this Everett branch" is a pretty silly thing to care about, though. I don't see any reason why spatial distance should behave differently than being in separate Everett branches here.

### Wei Dai · [2023-07-06T00:33:35.669Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zXezmq4xpjZhrCqXW) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=X3sSMXpsqENN74Wam)

>I don’t see any reason why spatial distance should behave differently than being in separate Everett branches here.

I tried to explain my intuitions/uncertainty about this in [The Moral Status of Independent Identical Copies](https://www.lesswrong.com/posts/DNyMJmLf5o26seqvX/the-moral-status-of-independent-identical-copies) (it was linked earlier in this thread).

### evhub · [2023-07-06T01:49:58.941Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qxAMBvhtEzDBhySYL) · [reply to Wei Dai](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zXezmq4xpjZhrCqXW)

I read it, and I think I broadly agree with it, but I don't know why you think it's a reason to treat physical distance differently to Everett branch distance, holding diversity constant. The only reason that you would want to treat them differently, I think, is if the Everett branch happy humans are very similar, whereas the physically separated happy humans are highly diverse. But, in that case, that's an argument for superlinear local returns to happy humans, since it favors concentrating them so that it's easier to make them as diverse as possible.

### Wei Dai · [2023-07-06T05:38:32.737Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=XNXTXNnK7kwHhWhJp) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qxAMBvhtEzDBhySYL)

>but I don’t know why you think it’s a reason to treat physical distance differently to Everett branch distance

I have a stronger intuition for "identical copy immortality" when the copies are separated spatially instead of across Everett branches (the latter also called quantum immortality). For example if you told me there are 2 identical copies of Earth spread across the galaxy and 1 of them will instantly disintegrate, I would be much less sad than if you told me that you'll flip a quantum coin and disintegrate Earth if it comes up heads.

I'm not sure if this is actually a correct intuition, but I'm also not sure that it's not, so I'm not willing to make assumptions that contradict it.

### evhub · [2023-09-08T08:18:18.145Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam)

_Epistemic status: random philosophical musings._

**Assuming a positive singularity, how should humanity divide its resources?** I think the obvious (and essentially correct) answer is "in that situation, you have an aligned superintelligence, so just ask it what to do." But I nevertheless want to philosophize a bit about this, for one main reason.

That reason is: an important factor imo in determining the right thing to do in distributing resources post-singularity is what incentives that choice of resource allocation creates for people pre-singularity. For those incentives to work, though, we have to actually be thinking about this now, since that's what allows the choice of resource distribution post-singularity to have its acausal influence on our choices pre-singularity. I will note that this is definitely something that I think about sometimes, and something that I think a lot of other people also implicitly think about sometimes when they consider things like amassing wealth, specifically gaining control over current AIs, and/or the future value of their impact certificates.

So, what are some of the possible options for how to distribute resources post-singularity? Let's go over some of the various possible solutions here and why I don't think any of the obvious things here are what you want:

1. _The evolutionary/capitalist solution:_ divide future resources in proportion to control of current resources (e.g. AIs). This is essentially what happens by default if you keep in place an essentially capitalist system and have all the profits generated by your AIs flow to the owners of those AIs. Another version of this is a more power/bargaining-oriented version where you divide resources amongst agents in proportion to the power those agents could bring to bear if they chose to fight for those resources.
    1. The most basic problem with this solution is that it's a moral catastrophe if the people that get all the resources don't do good things with them. We should not want to build AIs that lead to this outcome--and I wouldn't really call AIs that created this outcome aligned.
    2. Another more subtle problem with this solution is that it creates terrible incentives for current people if they expect this to be what happens, since it e.g. incentivizes people to maximize their personal control over AIs at the expense of spending more resources trying to align those AIs.
        1. I feel like I see this sort of thinking a lot and I think that if we were to make it more clear that this is never what should happen in a positive singularity that then people would do this sort of thing less.
2. _The egalitarian/democratic solution:_ divide resources equally amongst all current humans. This is what naive preference utilitarianism would do.
    1. Though it might be less obvious than with the first solution, I think this solution also leads to a moral catastrophe, since it cements current people as oligarchs over future people, leads to value lock-in, and could create a sort of tyranny of the present.
    2. This solution also creates some weird incentives for trying to spread your ideals as widely as possible and to create as many people as possible that share your ideals.
3. _The unilateralist/sovereign/past-agnostic/CEV solution:_ concentrate all resources under the control of your aligned AI(s), then distribute those resources in accordance with how they generate the most utility/value/happiness/goodness/etc., without any special prejudice given to existing people.
    1. In some sense, this is the "right" thing to do, and it's pretty close to what I would ideally want. However, it has a couple of issues:
        1. Though, unlike the first solution, it doesn't create any perverse incentives right now, it doesn't create any positive incentives either.
        2. Since this solution doesn't give any special prejudice to current people, it might be difficult to get current people to agree to this solution, if that's necessary.
4. _The retroactive impact certificate solution:_ divide future resources in proportion to retroactively-assessed social value created by past agents.
    1. This solution obviously creates the best incentives for current agents, so in that sense it does very well. (In fact, I sometimes think about this possibility myself now.)
    2. However, it still does pretty poorly on potentially creating a moral catastrophe, since the people that created the most social value in the past need not continue doing so in the future.

As above, I don't think that you should want your aligned AI to implement any of these particular solutions. I think some combination of (3) and (4) is probably the best out of these options, though of course I'm sure that if you actually asked an aligned superintelligent AI it would do better than any of these. More broadly, though, I think that it's important to note that (1), (2), and (4) are all failure stories, not success stories, and you shouldn't expect them to happen in any scenario where we get alignment right.

Circling back to the original reason that I wanted to discuss all of this, which is how it should influence our decisions now:
* Obviously, the part of your values that isn't selfish should continue to want things to go well.
* However, for the part of your values that cares about your own future resources, if that's something that you care about, how you go about maximizing that is going to depend on what you most expect between (1), (2), and (4).
  * First, in determining this, you should condition on situations where you don't just die or are otherwise totally disempowered, since obviously those are the only cases where this matters. And if that probability is quite high, then presumably a lot of your selfish values should just want to minimize that probability.
  * However, going ahead anyway and conditioning on everyone not being dead/disempowered, what should you expect? I think that (1) and (2) are possible in worlds where get some parts of alignment right, but overall are pretty unlikely: it's a very narrow band of not-quite-alignment that gets you there. So probably if I cared about this a lot I'd focus more on (4) than (1) and (2).
    * Which of course gets me to why I'm writing this up, since that seems like a good message for people to pick up. Though I expect it to be quite difficult to effectively communicate this very broadly.

### Dagon · [2023-09-08T16:27:01.434Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=txF6psbc8ZeNckajo) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam)

When you start diverting significant resources away from #1, you’ll probably discover that the definition of “aligned” is somewhat in contention.

### evhub · [2023-10-06T01:12:44.639Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ArsoyXAysiMzA8bih)

I wrote up some of my thoughts on how to think about comparing the complexities of different model classes [here](https://www.lesswrong.com/posts/i5kijcjFJD6bn7dwq/evaluating-the-historical-value-misspecification-argument?commentId=vXnLq7X6pMFLKwN2p).

### evhub · [2023-10-12T04:45:50.706Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8dHcjgd8njnvPsaG9)

Here's a two-sentence argument for misalignment that I think is both highly compelling to laypeople and technically accurate at capturing the key issue:

When we train AI systems to be nice, we're giving a bunch of random programs a niceness exam and selecting the programs that score well. If you gave a bunch of humans a niceness exam where the humans would be rewarded for scoring well, do you think you would get actually nice humans?

### Dagon · [2023-10-12T17:09:42.169Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gRhRC5FLZhATe8amm) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8dHcjgd8njnvPsaG9)

I expect this is very susceptible to opinions about human nature.  To someone who thinks humans *ARE* generally nice, they are likely to answer "yes, of course" to your question.  To someone who thinks humans are generally extremely context-sensitive, which appears to be nice in the co-evolved social settings in which we generally interact, the answer is "who knows?".  But the latter group doesn't need to be convinced, we're already worried.

### evhub · [2023-10-12T22:39:32.631Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wamf4dk7ESmedujhu) · [reply to Dagon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gRhRC5FLZhATe8amm)

Surely nobody thinks that all humans are nice all the time and nobody would ever fake a niceness exam. I mean, I think humans are generally pretty good, but obviously that always has to come with a bunch of caveats because you don't have to look very far into human history to see quite a lot of human-committed atrocities.

### Joe Collman · [2023-10-13T21:54:45.915Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=yiyWhhxssKcq6Dat6) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8dHcjgd8njnvPsaG9)

To me it seems a solid attempt at conveying [*misalignment is possible, even with a good test*], but not necessarily [*misalignment is likely, even with a good test*]. (not that I have a great alternative suggestion)

Important disanalogies seem:  
1) Most humans aren't good at convincingly faking niceness (I think!). The listener may assume a test good enough to successfully exploit this most of the time.  
2) The listener will assume that [*score highly on niceness*] isn't the human's *only* reward. (both things like [*desire to feel honest*] and [*worry of the consequences of being caught cheating*])  
3) A fairly large proportion of humans are nice (I think!).

The second could be addressed somewhat by raising the stakes.  
The first seems hard to remedy within this analogy. I'd be a little concerned that people initially buy it, then think for themselves and conclude "*But if we design a really clever niceness test, then it'd almost always work - all we need is clever people to work for a while on some good tests*".  
Combined with (3), this might seem like a decent solution.

Overall, I think what's missing is that we'd expect [*our clever test looks to us as if it works*] well before [*our clever test actually works*]. My guess is that the layperson isn't going to have this intuition in the human-niceness-test case.

### Joe Collman · [2023-10-14T03:44:09.141Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NGJwuN4ZHv8kyf9dk) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam)

A couple of thoughts:

*   I think that (3) does create strong incentives right now - at least for anyone who assumes [*without any special prejudice given to existing people*] amounts to [*and it's fine to disassemble everyone who currently exists if it's the u/v/h/g/etc maximising policy*]. This seems probable to me, though not entirely clear (I'm not an optimal configuration, and smoothly, consciousness-preservingly transitioning me to something optimal seems likely to take more resources than unceremoniously recycling me).  
      
    Incentives now include:
    *   Prevent (3) happening.
    *   To the extent that you expect (3) and are selfish, live for the pre-(3) time interval, for (3) will bring your doom.
*   On (4), "*This solution obviously creates the best incentives for current agents*" seems badly mistaken unless I'm misunderstanding you.  
      
    Something in this spirit would need to be based on a notion of [*expected social value*], not on actual contributions, since in the cases where we die we don't get to award negative points.  
      
    For example, suppose my choice is between:  
    A: {90% chance doom for everyone; 10% I save the world}  
    B: {85% chance doom for everyone; 15% someone else saves the world}  
      
    To the extent that I'm selfish, and willing to risk some chance of death for greater control over the future, I'm going to pick A under (4).  
    The more selfish, reckless and power-hungry I am, and the more what I want deviates from that most people want, the more likely I am to actively put myself in position to take an A-like action.  
      
    Moreover, if the aim is to get ideal incentives, it seems unavoidable to have symmetry and include punishments rather than only [*you don't get many resources*]. Otherwise the incentive is to shoot for huge magnitude of impact, without worrying much about the sign, since no-one can do worse than zero resources.  
      
    If correct incentives were the only desideratum, I don't see how we'd avoid [*post-singularity 'hell' (with some probability) for those who're reckless with AGI*].  
    For any nicer approach I think we'd either be incenting huge impact with uncertain sign, or failing to incent large sacrifice in order to save the world.  
      
    Perhaps the latter is best??  
    I.e. cap the max resources for any individual at a fairly low level, so that e.g. [*this person was in the top percentile of helpfulness*] and [*this person saved the world*] might get you about the same resource allocation.  
    It has the upsides both of making 'hell' less necessary, and of giving a lower incentive to overconfident people with high-impact schemes. (but still probably incents particularly selfish people to pick A over B)

### Tamsin Leake · [2023-10-15T09:43:39.370Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hzQLhnEDpxFbZzDts) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam)

i feel like (2)/(3) is about "what does (the altruistic part of) my utility function want?" and 4 is "how do i decision-theoretically maximize said utility function?". they're different layers, and ultimately it's (2)/(3) we want to maximize, but maximizing (2)/(3) entails allocating some of the future lightcore to (4).

### Tamsin Leake · [2023-10-15T12:31:38.619Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sJ4ErQELphzWtSa2P) · [reply to Joe Collman](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NGJwuN4ZHv8kyf9dk)

> If correct incentives were the only desideratum, I don't see how we'd avoid [*post-singularity 'hell' (with some probability) for those who're reckless with AGI*].

(some very mild spoilers for yudkowsky's planecrash glowfic (very mild as in this mostly does not talk about the story, but you could deduce things about where the story goes by the fact that characters in it are discussing this))

[edit: links in spoiler tags are bugged. in the spoiler, "speculates about" should link to [here](https://glowfic.com/replies/1865677#reply-1865677) and "have the stance that" to [here](https://www.glowfic.com/replies/1945428#reply-1945428)]

:::spoiler in planecrash, keltham [speculates about](https://glowfic.com/replies/1865677#reply-1865677) what kind of agents-preferences inhabit the tegmark 4 multiverse ("greater reality"). in particular, "negatively-caring entities" (which keltham postulates humans pretty much are) [have the stance that](https://www.glowfic.com/replies/1945428#reply-1945428):

"The Negative stance is that everyone just needs to *stop calculating how to pessimize anybody else's utility function, ever, period*.  That's a simple guideline for how realness can end up mostly concentrated inside of events that agents want, instead of mostly events that agents hate."

"If at any point you're calculating how to pessimize a utility function, you're doing it wrong.  If at any point you're thinking about how much somebody might get hurt by something, for a purpose other than *avoiding doing that*, you're doing it wrong.)"

i think this is a pretty solid principle. i'm very much not a fan of anyone's utility function getting pessimized.
:::

so pessimising a utility function is a bad idea. but we can still produce correct incentive gradients in other ways! for example, we could say that every moral patient starts with 1 unit of utility function handshake, but if you destroy the world you lose some of your share. maybe if you take actions that cause ⅔ of timelines to die, you only get ⅓ units of utility function handshake, and the more damage you do the less handshake you get.

it never gets into the negative, that way we never go out of our way to pessimize someone's utility function; but it does get increasingly close to 0.

(this isn't necessarily a scheme i'm committed to, it's just an idea i've had for a scheme that provides the correct incentives for not destroying the world, without having to create hells / pessimize utility functions)

### Joe Collman · [2023-10-15T23:10:35.836Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=WyqZCAgSAPHg6iH2T) · [reply to Tamsin Leake](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sJ4ErQELphzWtSa2P)

Hmmm, I don't think that kind of thing is going to give correct world-saving incentives for the selfish part of people (unless failing to save the world counts as destroying it - in which case almost everyone is going to get approximately no influence).  
More fundamentally, I don't think it works out in this kind of case due to logical uncertainty.

If I'm uncertain about a particular plan, and my estimate is {80% everyone dies; 20% I save the world}, that's not {in 80% of timelines everyone dies; in 20% of timelines I save the world}.

It's closer to [there's an 80% chance that {in ~99% of timelines everyone dies}; there's a 20% chance that {in ~99% of timelines I save the world}].

So, conditional on my saving the world in some timeline by taking some action, I saved the world in most timelines where I took that action and would get a load of influence. This won't disincentivize risky gambles for selfish/power-hungry people. (at least of the form [*let's train this model and see what happens*] \- most of the danger there being a logical uncertainty thing)

I think influence would need to be based on expected social value given the 'correct' level of logical uncertainty - probably something like [*what (expected value | your action) is justified by your beliefs, and valid arguments you'd make for them based on information you have*].  
Or at least some subjective perspective seems to be necessary - and something that doesn't give more points for overconfident people.

### Noosphere89 · [2023-12-01T19:13:44.088Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8aK7Zw49kJ9iEiqRn) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8dHcjgd8njnvPsaG9)

I think the answer is an obvious yes, all other things held equal. Of course, what happens in reality is more complex than this, but I'd still say yes in most cases, primarily because I think that aligned behavior is very simple, so simple that it either only barely loses out to the deceptive model or outright has the advantage, depending on the programming language and low level details, and thus we only need to transfer 300-1000 bits maximum, which is likely very easy.

### Noosphere89 · [2023-12-01T19:40:39.602Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BCpdYB3v5AsBXpc5H) · [reply to Noosphere89](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8aK7Zw49kJ9iEiqRn)

Much more generally, my fundamental claim is that the complexity of pointing to human values is very similar to the set of all long-term objectives, and can be easier or harder, but I don't buy the assumption that pointing to human values is way harder than pointing to the set of long-term goals.

### evhub · [2024-02-02T22:58:31.505Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vdAPqqnDqCjbFFJM2)

I think that sticking to capitalism as an economic system post-singularity would be pretty clearly catastrophic and something to strongly avoid, despite capitalism working pretty well today. I've talked about this a bit previously [here](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam), but some more notes on why:
* Currently, our society requires the labor of sentient beings to produce goods and services. Capitalism incentivizes that labor by providing a claim on society's overall production in exchange for it. If the labor of sentient beings becomes largely superfluous as an economic input, however, then having a system that effectively incentivizes that labor also becomes largely superfluous.
* Currently, we rely on the mechanism of price discovery to aggregate and disseminate information about the optimal allocation of society's resources. But it's far from an optimal mechanism for allocating resources, and a superintelligence with full visibility and control could do a much better job of resource allocation without falling prey to common pitfalls of the price mechanism such as externalities.
* Capitalism incentivizes the smart allocation of capital in the same way it incentivizes labor. If society can make smart capital allocation decisions without relying on properly incentivized investors, however, then as with labor there's no reason to keep such an incentive mechanism.
* While very large, the total optimization pressure humanity puts into economic competition today would likely pale in comparison to that of a post-singularity future. In the context of such a large increase in optimization pressure, we should generally expect [extremal Goodhart](https://www.lesswrong.com/posts/EbFABnst8LsidYs5Y/goodhart-taxonomy) failures.
* More specifically, competitive dynamics incentivize the reinvestment of all economic proceeds back into resource acquisition lest you be outcompeted by another entity doing so. Such a dynamic results in pushing out actors that reinvest proceeds into the flourishing of sentient beings in exchange for those that disregard any such investment in favor of more resource acquisition.
* Furthermore, the proceeds of post-singularity economic expansion flowing to the owners of existing capital is very far from socially optimal. It strongly disfavors future generations, simulated humans, and overall introduces a huge amount of variance into whether we end up with a positive future, putting a substantial amount of control into a set of people whose consumption decisions need not align with the socially optimal allocation.

### ryan_greenblatt · [2024-02-02T23:59:55.566Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=664KsdKK4SRvEfdyx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vdAPqqnDqCjbFFJM2)

I think some version of distributing intergalactic property rights uniformly (e.g. among humans existing in 2023) combined with normal capitalism isn't clearly that catastrophic. (The distribution is what you call the egalitarian/democratic solution in the link.)

Maybe you lose about a factor of 5 or 10 over the literally optimal approach from my perspective (but maybe this analysis is tricky due to [two envelope problems](https://reducing-suffering.org/two-envelopes-problem-for-brain-size-and-moral-uncertainty/)).

(You probably also need some short term protections to avoid shakedowns etc.)

Are you pessimstic that people will bother reflecting or thinking carefully prior to determing resource utilization or selling their property? I guess I feel like 10% of people being somewhat thoughtful matches the rough current distribution of extremely rich people.

### evhub · [2024-02-03T02:35:13.059Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mQQz5WwY4dXrDnyrF) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=664KsdKK4SRvEfdyx)

If the situation was something like "current people, weighted by wealth, deliberate for a while on what to do with our resources" then I agree that's probably like 5 - 10 times worse than the best approach (which is still a huge haircut) but not clearly catastrophic. But it's not clear to me that's what the default outcome of competitive dynamics would look like—sufficiently competitive dynamics could force out altruistic actors if they get outcompeted by non-altruistic actors.

### ryan_greenblatt · [2024-02-03T04:28:35.464Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NcneoksSRDssCrEQe) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mQQz5WwY4dXrDnyrF)

If property rights to the stars are distributed prior to this, why does this competition cause issues? Maybe you basically agree here, but think it's unlikely property will be distributed like this.

Separately, for competitive dynamics with reasonable rule of law and alignment ~solved, why do you think the strategy stealing assumption won't apply? (There are a bunch of possible objections here, just wondering what your's is. Personally I think strategy stealing is probably fine if the altruistic actors care about the long run and are strategic.)

### the gears to ascension · [2024-02-03T05:50:32.453Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cbvCsXfz5yP3QGNab) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vdAPqqnDqCjbFFJM2)

Capitalism is a complex system with many moving parts, some of which are sometimes assumed to consist of the entirety of what defines it. What kinds of components do you see as being highly unlikely to be included in a successful utopia, and what components could be internal to a well functioning system as long as (potentially-left-unspecified) conditions are met? I could name some kinds of components (eg some kinds of contracts or enforcement mechanisms) that I expect to not be used in a utopia, though I suspect at this point you've seen my comments where I get into this, so I'm more interested in what you say without that prompting.

### Dagon · [2024-02-03T17:48:29.233Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rHCQmGMiHeHFjZQLX) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vdAPqqnDqCjbFFJM2)

Who's this "we" you're talking about?  It doesn't seem to be any actual humans I recognize.  As far as I can tell, the basics of capitalism (call it "simple capitalism") are just what happens when individuals make decisions about resource use.  We call it "ownership", but really any form of resolution of the underlying conflict of preferences would likely work out similarly.  That conflict is that humans have unbounded desires, and resources are bounded.  

The drive to make goods and services for each other, in pursuit of selfish wants, does incentivize labor, but it's not because "society requires" it, except in a pretty blurry aggregation of individual "requires".  Price discovery is only half of what market transactions do.  The other half is usage limits and resource distribution.  These are sides of a coin, and can't be separated - without limited amounts, there is no price, without prices there is no agent-driven exchange of different kinds of resource.

I'm with you that modern capitalism is pretty unpleasant due to optimization pressure, and due to the easy aggregation of far more people and resources than historically possible, and than human culture was evolved around.  I don't see how the underlying system has any alternative that doesn't do away with individual desire and consumption.  Especially the relative/comparative consumption that seems to drive a LOT of perceived-luxury requirements.

### Vanessa Kosoy · [2024-02-03T19:10:25.767Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2wYE4dn9XJnn3JFqC) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2tSNzDhLmGt64CPam)

Disagree. I'm in favor of (2) because I think that what you call a "tyranny of the present" makes perfect sense. Why would the people of the present not maximize their utility functions, given that it's the rational thing for them to do *by definition of "utility function"*? "Because utilitarianism" is a nonsensical answer IMO. I'm not a utilitarian. If you're a utilitarian, you should pay for your utilitarianism out of your own resource share. For you to demand that I pay for your utilitarianism is essentially a defection in the decision-theoretic sense, and would incentivize people like me to defect back.

As to problem (2.b), I don't think it's a serious issue in practice because time until singularity is too short for it to matter much. If it was, we could still agree on a cooperative strategy that avoids a wasteful race between present people.

### evhub · [2024-02-03T22:19:49.264Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iDWC7r7A3u7RKfiaL) · [reply to Vanessa Kosoy](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2wYE4dn9XJnn3JFqC)

Even if you don't personally value other people, if you're willing to step behind the veil of ignorance with respect to whether you'll be an early person or a late person, it's clearly advantageous before you know which one you'll be to not allocate all the resources to the early people.

### Vanessa Kosoy · [2024-02-04T15:43:35.310Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xDa2yJYN9HYstprDf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iDWC7r7A3u7RKfiaL)

First, I said I'm not a utilitarian, I didn't say that I don't value other people. There's a big difference!

Second, I'm *not* willing to step behind that veil of ignorance. Why should I? Decision-theoretically, it can make sense to argue "you should help agent X because in some counterfactual, agent X would be deciding whether to help you using similar reasoning". But, there might be important systematic differences between early people and late people (for example, because late people are modified in some ways compared to the human baseline) which break the symmetry. It might be a priori improbable for me to be born as a late person (and still be me in the relevant sense) or for a late person to be born in our generation[^oanykwrk85q].

Moreover, if there *is* a valid decision-theoretic argument to assign more weight to future people, then surely a superintelligent AI acting on my behalf would understand this argument and act on it. So, this doesn't compel me to precommit to a symmetric agreement with future people in advance.

[^oanykwrk85q]: There is a stronger case for intentionally creating and giving resources to people who are *early in counterfactual worlds*. At least, assuming people have meaningful preferences about the state of never-being-born.

### Dagon · [2024-02-04T16:58:00.214Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xXQRmT4diG6yMBHwq) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mQQz5WwY4dXrDnyrF)

I think one crux between you and I, at least, is that you see this as a considered division of how to divide resources, and I see it as an equilibrium consensus/acceptance of what property rights to enforce in maintenance, creation, and especially transfer of control/usage of resources.  You think of static division, I think of equilibria and motion.  Both are valid, but experience and resource use is ongoing and it must be accounted for.

I'm happy that the modern world generally approves of self-ownership: a given individual gets to choose what to do (within limits, but it's nowhere near the case that my body and mind are part of the resources allocated by whatever mechanism is being considered).  It's generally considered an alignment failure if individual will is just a resource that the AI manages.  Physical resources (and behavioral resources, which are a sale of the results of some human efforts, a distinct resource from the mind performing the action) are generally owned by someone, and they trade some results to get the results of other people's resources (including their labor and thought-output).  

There *could* be a side-mechanism for some amount of resources just for existing, but it's unlikely that it can be the primary transfer/allocation mechanism, as long as individuals have independent and conflicting desires.  Current valuable self-owned products (office work, software design, etc.) probably reduces in value a lot.  If all human output becomes valueless (in the "tradable for other desired things or activities" sense of valuable), I don't think current humans will continue to exist.  

Wirehead utopia (including real-world "all desires fulfilled without effort or trade") doesn't sound appealing or workable for what I know of my own and general human psychology.

### the gears to ascension · [2024-02-04T20:35:45.203Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ApjptsiDxpFuA83eu) · [reply to Dagon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xXQRmT4diG6yMBHwq)

> self-ownership: a given individual gets to choose what to do (within limits, but it's nowhere near the case that my body and mind are part of the resources allocated by whatever mechanism is being considered)

for most people, this is just the right to sell their body to the machine. better than being forced at gunpoint, but being forced to by an empty fridge is not *that* much better, especially with monopoly accumulation as the default outcome. I agree that being able to mark ones' selfhood boundaries with property contracts is generally good, but the ability to massively expand ones' property contracts to exclude others from resource access is effectively a sort of scalping - sucking up resources so as to participate in an emergent cabal of resource withholding. In other words,

> It's generally considered an alignment failure if individual will is just a resource that the AI manages.

The core argument that there's something critically wrong with capitalism is that the stock market has been an intelligence aggregation system for a long time and has a strong tendency to suck up the air in the system.

Utopia would need to involve a load balancing system that can prevent sucking-up-the-air type resource control imbalancing, so as to prevent

>  If all human output becomes valueless

### Dagon · [2024-02-05T05:52:03.298Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=c52qoGiPEexhaYcGC) · [reply to the gears to ascension](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ApjptsiDxpFuA83eu)

> for most people, this is just the right to sell their body to the machine.

I think this is a big point of disagreement.  For most people, there's some amount of time/energy that's sold to the machine, and it's NOWHERE EVEN CLOSE to selling their actual asset (body and mind).  There's a LOT of leisure time, and a LOT of freedom even within work hours, and the choice to do something different tomorrow.  It may not be as rewarding, but it's available and the ability to make those decisions has not been sold or taken.

### the gears to ascension · [2024-02-05T06:49:10.436Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZxWJguZEKa6ERNpYA) · [reply to Dagon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=c52qoGiPEexhaYcGC)

yeah like, above a certain level of economic power that's true, but the overwhelming majority of humans are below that level, and AI is expected to raise that waterline. it's [kind of the primary failure mode I expect](https://www.strataoftheworld.com/2023/06/a-disneyland-without-children.html).

I mean, the 40 hour work week movement did help a lot. But it was an instance of a large push of organizing to demand constraint on what the aggregate intelligence (which at the time was the stock market - which is a trade market of police-enforceable ownership contracts), could demand of people who were not highly empowered. And it involved leveling a lopsided playing field by things that one side considered dirty tricks, such as strikes. I don't think that'll help against AI, to put it lightly.

To be clear, I recognize that your description is accurate for a significant portion of people. But it's not close to the majority, and movement towards making it the majority has historically demanded changing the enforceable rules in a way that would reliably constrain the aggregate agency of the high dimensional control system steering the economy. When we have a sufficiently much more powerful one of those is when we expect failure, and right now it doesn't seem to me that there's any movement on a solution to that. We can talk about "oh we need something better than capitalism" but the problem with the stock market is simply that it's enforceable prediction, thereby sucking up enough air from the room that a majority of people do not get the benefits you're describing. If they did, then you're right, it would be fine!

I mean, also there's [this](https://apnews.com/article/prison-to-plate-inmate-labor-investigation-c6f0eb4747963283316e494eadf08c4e), but somehow I expect that that won't stick around long after robots are enough cheaper than humans

### Dagon · [2024-02-05T17:17:14.984Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RjGBupiF9FYfHkZey) · [reply to the gears to ascension](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZxWJguZEKa6ERNpYA)

I think we're talking past each other a bit.  It's absolutely true that the vast majority historically and, to a lesser extent, in modern times, are pretty constrained in their choices.  This constraint is HIGHLY correlated with distance from participation in voluntary trade (of labor or resources).

I think the disconnect is the word "capitalism" - when you talk about stock markets and price discovery, that says to me you're thinking of a small part of the system.  I fully agree that there are a lot of really unpleasant equilibra with the scale and optimization pressure of the current legible financial world, and I'd love to undo a lot of it.  But the underlying concept of enforced and agreed property rights and individual human decisions is important to me, and seems to be the thing that gets destroyed first when people decry capitalism.  

Ok, it sounds, even to me, like "The heads. You're looking at the heads. Sometimes he goes too far. He's the first one to admit it."  But really, I STRONGLY expect that I am experiencing peak human freedom RIGHT NOW (well, 20 years ago, but it's been rather flat for me and my cultural peers for a century, even if somewhat declining recently), and capitalism (small-c, individual decisions and striving, backed by financial aggregation with fairly broad participation) has been a huge driver of that.  I don't see any alternatives that preserve the individuality of even a significant subset of humanity.

### evhub · [2024-02-29T00:14:52.789Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RiAWJjqAoFDo4j8te)

If you want to better understand counting arguments for deceptive alignment, [my comment here](https://www.lesswrong.com/posts/YsFZF3K9tuzbfrLxo/counting-arguments-provide-no-evidence-for-ai-doom?commentId=RtMbgqXnrasA3xiNu) might be a good place to start.

### Gurkenglas · [2024-03-06T20:48:46.353Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nwR9ssJfg83AEafPD) · [reply to Vanessa Kosoy](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xDa2yJYN9HYstprDf)

If a future decision is to shape the present, we need to predict it.

The decision-theoretic strategy "Figure out where you are, then act accordingly." is merely an approximation to "Use the policy that leads to the multiverse you prefer.". You \*can\* bring your present loyalties with you behind the veil, it might just start to feel farcically Goodhartish at some point.

There are of course no probabilities of being born into one position or another, there are only various avatars through which your decisions affect the multiverse. The closest thing to probabilities you'll find is how much leverage each avatar offers: The least wrong probabilistic anthropics translates "the effect of your decisions through avatar A is twice as important as through avatar B" into "you are twice as likely to be A as B".

So if we need probabilities of being born early vs. late, we can compare their leverage. We find:

*   Quantum physics shows that the timeline splits a bazillion times a second. So each second, you become a bazillion yous, but the portions of the multiverse you could first-order impact are divided among them. Therefore, you aren't significantly more or less likely to find yourself a second earlier or later.
*   Astronomy shows that there's a mazillion stars up there. So we build a Dyson sphere and huge artificial womb clusters, and one generation later we launch one colony ship at each star. But in that generation, the fate of the universe becomes a lot more certain, so we should expect to find ourselves before that point, not after.
*   Physics shows that several constants are finely tuned to support organized matter. We can infer that elsewhere, they aren't. Since you'd think that there are other, less precarious arrangements of physical law with complex consequences, we can also moderately update towards that very precariousness granting us unusual leverage about *something* valuable in the acausal marketplace.
*   History shows that we got lucky during the Cold War. We can slightly update towards:
    *   Current events are important.
    *   Current events are more likely after a Cold War.
    *   Nuclear winter would settle the universe's fate.
*   The news show that ours is the era of inadequate AI alignment theory. We can moderately update towards being in a position to affect that.

### evhub · [2024-11-09T02:46:39.451Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

_COI: I work at Anthropic and I ran this by Anthropic before posting, but all views are exclusively my own._

I got a question about [Anthropic's partnership with Palantir using Claude for U.S. government intelligence analysis](https://investors.palantir.com/news-details/2024/Anthropic-and-Palantir-Partner-to-Bring-Claude-AI-Models-to-AWS-for-U.S.-Government-Intelligence-and-Defense-Operations/) and whether I support it and think it's reasonable, so I figured I would just write a shortform here with my thoughts. First, I can say that Anthropic has been extremely forthright about this internally, and it didn't come as a surprise to me at all. Second, my personal take would be that I think it's actually good that Anthropic is doing this. If you take catastrophic risks from AI seriously, the U.S. government is an extremely important actor to engage with, and trying to just block the U.S. government out of using AI is not a viable strategy. I do think there are some lines that you'd want to think about very carefully before considering crossing, but using Claude for intelligence analysis seems definitely fine to me. Ezra Klein has a great article on "[The Problem With Everything-Bagel Liberalism](https://archive.is/20240710164155/https://www.nytimes.com/2023/04/02/opinion/democrats-liberalism.html)" and I sometimes worry about Everything-Bagel AI Safety where e.g. it's not enough to just focus on catastrophic risks, you also have to prevent any way that the government could possibly misuse your models. I think it's important to keep your eye on the ball and not become too susceptible to an Everything-Bagel failure mode.

### Stephen Fowler · [2024-11-09T03:26:58.805Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5qHdfRLLzzGRAdJa4) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

This explanation seems overly convenient. 

When faced with evidence which might update your beliefs about Anthropic, you adopt a set of beliefs which, coincidentally, means you won't risk losing your job.

EDIT: Further comments redacted.

### habryka · [2024-11-09T03:39:50.677Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwhEeGoF4K3uRrJ3p) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

FWIW, as a common critic of Anthropic, I think I agree with this. I am a bit worried about engaging with the DoD being bad for Anthropic's epistemics and ability to be held accountable by the government and public, but I think the basics of engaging on defense issues seems fine to me, and I don't think risks from AI route basically at all through AI being used for building military technology, or intelligence analysis.

### davekasten · [2024-11-09T04:06:25.048Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=A3PXdfuCev4KFHSoy) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

I think people opposing this have a belief that the counterfactual is "USG doesn't have LLMs" instead of "USG spins up its own LLM development effort using the NSA's no-doubt-substantial GPU clusters".   
  
Needless to say, I think the latter is far more likely.

### Zach Stein-Perlman · [2024-11-09T04:13:46.853Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ufwfJTdcN3XejFQvK) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwhEeGoF4K3uRrJ3p)

I mostly agree. But I think some kinds of autonomous weapons would make loss-of-control and coups easier. But boosting US security is good so the net effect is unclear. And that's very far from the recent news (and Anthropic has a [Usage Policy](https://www.anthropic.com/legal/aup), with [exceptions](https://support.anthropic.com/en/articles/9528712-exceptions-to-our-usage-policy), which disallows various uses — my guess is this is too strong on weapons).

### habryka · [2024-11-09T04:18:25.866Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=feFXbKefXhYbLbue3) · [reply to Zach Stein-Perlman](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ufwfJTdcN3XejFQvK)

> (and Anthropic has a [Usage Policy](https://www.anthropic.com/legal/aup), with [exceptions](https://support.anthropic.com/en/articles/9528712-exceptions-to-our-usage-policy), which disallows weapons stuff — my guess is this is too strong on weapons).

I think usage policies should not be read as commitments, and so I think it would be reasonable to expect that Anthropic will allow weapon development if it becomes highly profitable (and in contrast to other things Anthropic has promised, to not be interpreted as a broken promise when they do so).

### Ben Pace · [2024-11-09T08:40:12.200Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=suBApzzYZAwonBics) · [reply to Stephen Fowler](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5qHdfRLLzzGRAdJa4)

Personally, I think that overall it's good on the margin for staff at companies risking human extinction to be sharing their perspectives on criticisms and moving towards having dialogue at all, so I think (what I read as) your implicit demand for Evan Hubinger to do more work here is marginally unhelpful; I weakly think quick takes like this are marginally good.

I will add: It's odd to me, Stephen, that this is your line for (what I read as) disgust at Anthropic staff espousing extremely convenient positions while doing things that seem to you to be causing massive harm. To my knowledge the Anthropic leadership has ~never engaged in public dialogue about why they're getting rich building [potentially-omnicidal-minds](https://www.cold-takes.com/ai-could-defeat-all-of-us-combined/) with worthy critics like Hinton, Bengio, Russell, Yudkowsky, etc, so I wouldn't expect them or their employees to have high standards for public defenses of far less risky behavior like working with the US military.[^fktoqd9kvwj]

[^fktoqd9kvwj]: As an example of the low standards for Anthropic's public discourse, notice how [a recent essay](https://www.lesswrong.com/posts/mGCcZnr4WjGjqzX5s/the-checklist-what-succeeding-at-ai-safety-will-involve) about what's required for Anthropic to succeed at AI Safety by Sam Bowman (a senior safety researcher at Anthropic) flatly states "Our ability to do our safety work depends in large part on our access to frontier technology... **staying close to the frontier is perhaps our top priority** in Chapter 1" with ~no defense of this claim or engagement with the sorts of reasons that I consider adding a marginal competitor to the [suicide race](https://www.lesswrong.com/posts/oJQnRDbgSS8i6DwNu/the-hopium-wars-the-agi-entente-delusion#:~:text=defend%20their%20profits.-,Why%20it%E2%80%99s%20a%20suicide%20race,-If%20the%20West) is an atrocity, or acknowledgement that this makes him personally very wealthy (i.e. he and most other engineers at Anthropic will make millions of dollars due to Anthropic acting on this claim).

### Stephen Fowler · [2024-11-09T09:41:57.399Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gEtbCMutEiwKoCJYA) · [reply to Ben Pace](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=suBApzzYZAwonBics)

> I think that overall it's good on the margin for staff at companies risking human extinction to be sharing their perspectives on criticisms and moving towards having dialogue at all

No disagreement. 

> your implicit demand for Evan Hubinger to do more work here is marginally unhelpful

The community seems to be quite receptive to the opinion, it doesn't seem unreasonable to voice an objection. If you're saying it is primarily the way I've written it that makes it unhelpful, that seems fair.

I originally felt that either question I asked would be reasonably easy to answer, if time was given to evaluating the potential for harm.  
  
However, given that Hubinger might have to run any reply by Anthropic staff, I understand that it might be negative to demand further work. This is pretty obvious, but didn't occur to me earlier.

> I will add: It's odd to me, Stephen, that this is your line for (what I read as) disgust at Anthropic staff espousing extremely convenient positions while doing things that seem to you to be causing massive harm.

Ultimately, the original quicktake was only justifying one facet of Anthropic's work so that's all I've engaged with. It would seem less helpful to bring up my wider objections. 

> I wouldn't expect them or their employees to have high standards for public defenses of far less risky behavior

I don't expect them to have a high standard for defending Anthropic's behavior, but I do expect the LessWrong community to have a high standard for arguments.

### Adam Scholl · [2024-11-09T11:41:15.868Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ahPYKiJfs7h6aBe5q) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwhEeGoF4K3uRrJ3p)

I would guess it does somewhat exacerbate risk. I think it's unlikely (~15%) that alignment is easy enough that prosaic techniques even could suffice, but in those worlds I expect things go well mostly because the behavior of powerful models is non-trivially influenced/constrained by their training. In which case I do expect there's more room for things to go wrong, the more that training is for lethality/adversariality.

Given the state of atheoretical confusion about alignment, I feel wary of confidently dismissing these sorts of basic, obvious-at-first-glance arguments about risk—like e.g., "all else equal, probably we should expect more killing people-type problems from models trained to kill people"—without decently strong countervailing arguments.

### Buck · [2024-11-09T15:10:41.559Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xptfKmvPndHQi9tMJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

Another potential benefit of this is that Anthropic might get more experience deploying their models in high-security environments.

### eigen · [2024-11-09T18:18:47.148Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hGZJHWxmc6X6t3jHW) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

I'm kind of against it. There's a line and I draw it there, it's just too much power waiting to fall in a bad actor's hand...

### Anders Lindström · [2024-11-09T18:50:51.100Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zZR5Yhvb2crfhtXBY) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

We live in an information society -> "You" are trying to build the ultimate dual use information tool/thing/weapon -> The government require your service. No news there. So why the need to whitewash this? What about this is actually bothering you?

### Ben Pace · [2024-11-09T20:50:15.305Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LWAatu6rmF7YD37Ti) · [reply to Stephen Fowler](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gEtbCMutEiwKoCJYA)

Thanks for the responses, I have a better sense of how you're thinking about these things.

I don't feel much desire to dive into this further, except I want to clarify one thing, on the question of any demands in your comment.

> I originally felt that either question I asked would be reasonably easy to answer, if time was given to evaluating the potential for harm.  
>   
> However, given that Hubinger might have to run any reply by Anthropic staff, I understand that it might be negative to demand further work. This is pretty obvious, but didn't occur to me earlier.

That actually wasn't primarily the part that felt like a demand to me. This was the part:

> How much time have you spent analyzing the positive or negative impact of US intelligence efforts prior to concluding that merely using Claude for intelligence "seemed fine"?

I'm not quite sure what the relevance of the time was if not to suggest it needed to be high. I felt that this line implied something like "If your answer is around '20 hours', then I want to say that the correct standard should be '200 hours'". I felt like it was a demand that Hubinger may have to spend 10x the time thinking about this question before he met your standards for being allowed to express his opinion on it.

But perhaps you just meant you wanted him to include an epistemic status, like "Epistemic status: <Here's how much time I've spent thinking about this question>".

### jbash · [2024-11-10T14:36:51.519Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=otaNmGvKLhXNaMbos) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

I don't have much trouble with you working with the US military. I'm more worried about the ties to Peter Thiel.

### ChristianKl · [2024-11-10T23:12:53.495Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PKfdmBwRqroZzxdeC) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

Nothing in that announcement suggests that this is limited to intelligence analysis. 

U.S. intelligence and defense agencies do run misinformation campaigns such as the antivaxx campaign in the Philippines, and everything that's public suggests that there's not a block to using Claude offensively in that fashion.

If Anthropic has gotten promises that Claude is not being used offensively under this agreement they should be public about those promises and the mechanisms that regulate the use of Claude by U.S. intelligence and defense agencies.

### Tao Lin · [2024-11-12T18:04:06.276Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GNFcSnMc3KJQ5ABic) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5HEqdHd9qozS9Piam)

I likely agree that anthropic-><-palantir is good, but i disagree about blocking hte US government out of AI being a viable strategy. It seems to me like many military projects get blocked by inefficient beaurocracy, and it seems plausible to me for some legacy government contractors to get exclusive deals that delay US military ai projects for 2+ years

### Tao Lin · [2024-11-12T18:20:17.886Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z8feqw5XrNN6vpbzY) · [reply to Tao Lin](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GNFcSnMc3KJQ5ABic)

Building in california is bad for congresspeople! better to build across all 50 states like United Launch Alliance

### catherio · [2024-11-12T19:37:39.618Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9YPvBCzuht4giTRrh) · [reply to ChristianKl](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PKfdmBwRqroZzxdeC)

*COI: I work at Anthropic*

I confirmed internally (which felt personally important for me to do) that our partnership with Palantir is still subject to the same terms outlined in the June post ["Expanding Access to Claude for Government"](https://www.anthropic.com/news/expanding-access-to-claude-for-government):

> For example, we have crafted a set of contractual exceptions to our general Usage Policy that are carefully calibrated to enable beneficial uses by carefully selected government agencies. These allow Claude to be used for legally authorized foreign intelligence analysis, such as combating human trafficking, identifying covert influence or sabotage campaigns, and providing warning in advance of potential military activities, opening a window for diplomacy to prevent or deter them. All other restrictions in our general Usage Policy, including those concerning disinformation campaigns, the design or use of weapons, censorship, and malicious cyber operations, remain.

The contractual exceptions are explained here (very short, easy to read): https://support.anthropic.com/en/articles/9528712-exceptions-to-our-usage-policy

The core of that page is as follows, emphasis added by me:

> For example, with carefully selected government entities, we may allow *foreign intelligence analysis* in accordance with applicable law.  *All other use restrictions* in our Usage Policy, including those prohibiting use for disinformation campaigns, the design or use of weapons, censorship, domestic surveillance, and malicious cyber operations, remain.

This is all public (in Anthropic's up-to-date support.anthropic.com portal). Additionally it was announced when Anthropic first announced its intentions and approach around government in June.

### ChristianKl · [2024-11-13T09:06:10.096Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=aSnmLR3eepaTskYqD) · [reply to catherio](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9YPvBCzuht4giTRrh)

The United States has laws that prevent the US intelligence and defense agencies from spying on their own population. The Snowden revelations showed us that the US intelligence and defense agencies did not abide by those limits. 

Facebook has a usage policy that forbids running misinformation campaigns on their platform. That did not stop US intelligence and defense agencies from running disinformation campaigns on their platform.

Instead of just trusting contracts, Antrophics could add oversight mechanisms, so that a few Antrophics employees can look over how the models are used in practice and whether they are used within the bounds that Antrophics expects them to be used in. 

If all usage of the models is classified and out of reach of checking by Antrophics employees, there's no good reason to expect the contract to be limiting US intelligence and defense agencies if those find it important to use the models outside of how Antrophics expects them to be used.

> For example, with carefully selected government entities, we may allow foreign intelligence analysis in accordance with applicable law. All other use restrictions in our Usage Policy, including those prohibiting use for disinformation campaigns, the design or use of weapons, censorship, domestic surveillance, and malicious cyber operations, remain.

This sounds to me like a very carefully worded nondenail denail. 

If you say that one example of how you can break your terms is to allow a select government entity to do foreign intelligence analysis in accordance with applicable law and not do disinformation campaigns, you are not denying that another example of how you could do expectations is to allow disinformation campaigns. 

If Antrophics would be sincere in this being the only expectation that's made, it would be easy to add a promise to Exceptions to our Usage Policy, that Anthropic will publish all expectations that they make for the sake of transparency. 

Don't forget, that probably only a tiny number of Anthropic employees have seen the actual contracts and there's a good chance that those are build by classification from talking with other Anthropics employees about what's in the contracts. 

At Antrophics you are a bunch of people who are supposed to think about AI safety and alignment in general. You could think of this as a testcase of how to design mechanisms for alignment and the Exceptions to our Usage Policy seems like a complete failure in that regard, because it neither contains mechanism to make all expectations public nor any mechanisms to make sure that the policies are followed in practice.

### uhds · [2024-11-23T16:57:01.365Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qCXEZnRoHdfrvWEYd) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwhEeGoF4K3uRrJ3p)

If you are in any way involved in this project, please remember you may end up with the blood of millions of people on your hands. You will erode the moral inhibitions people in San Francisco have against building this sort of thing, and eventually SF will ship the best surveillance tools to dictators worldwide.

This is not hyperbole, this sort of thing has already happened. Zuckerberg basically ignored the genocide in Myanmar which his app enabled because maintaining his image of political neutrality is more important to him. Saudi Arabia has already executed people for social media posts found using tools written by western software developers.

Sure, xrisk may be more important than genocide, but please remember you will need to sleep at night knowing what you've done and you may not have any motivation to work on xrisk after this.

### uhds · [2024-11-24T06:16:03.017Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nEWmifTajkKnWq6pi) · [reply to davekasten](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=A3PXdfuCev4KFHSoy)

NSA building it is arguably better because atleast they won't sell it to countries like Saudi Arabia, and they have better ability to prevent people quitting or diffusing knowledge and code to companies outside.

Also most people in SF agree working for the NSA is morally grey at best, and Anthropic won't be telling everyone this is morally okay.

### evhub · [2024-12-28T09:26:35.592Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I'm interested in soliciting takes on pretty much anything people think Anthropic should be doing differently. One of [Alignment Stress-Testing](https://www.lesswrong.com/posts/EPDSdXr8YbsDkgsDG/introducing-alignment-stress-testing-at-anthropic)'s core responsibilities is identifying any places where Anthropic might be making a mistake from a safety perspective—or even any places where Anthropic might have an opportunity to do something really good that we aren't taking—so I'm interested in hearing pretty much any idea there that I haven't heard before.[^1] I'll read all the responses here, but I probably won't reply to any of them to avoid revealing anything private.

[^1]: You're welcome to reply with "Anthropic should just shut down" or whatnot if you feel like it, but obviously I've heard that take before so it's not very useful to me.

### J Bostock · [2024-12-28T10:28:41.047Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mjeoLNAZqFkCQNXDD) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

*Edited for clarity based on some feedback, without changing the core points*

To start with an extremely specific example that I nonetheless think might be a microcosm of a bigger issue: the "Alignment Faking in Large Language Models" contained a very large unforced error: namely that you started with Helpful-Harmless-Claude and tried to train *out* the harmlessness, rather than starting with Helpful-Claude and training *in* harmlessness.
This made the optics of the paper much more confusing than it needed to be, leading to lots of people calling it "good news". I assume part of this was the lack of desire to do an entire new constitutional AI/RLAIF run on a model, since I also assume that would take a lot of compute. But if you're going to be the "lab which takes safety seriously" you have to, well, take it seriously!

The bigger issue at hand is that Anthropic's comms on AI safety/risk are all over the place. This makes sense since Anthropic is a company with many different individuals with different views, but that doesn't mean it's not a bad thing. "Machines of Loving Grace" explicitly argues for the US government to attempt to create a global hegemony via AI. This is a really really really bad thing to say and is possibly worse than anything DeepMind or OpenAI have ever said. Race dynamics are deeply hyperstitious, this isn't difficult.
If you are in an arms race, and you don't want to be in one, you should at least say this publicly. You should not learn to love the race.

A second problem: it seems like at least some Anthropic people are doing the very-not-rational thing of updating slowly, achingly, bit by bit, towards the view of "Oh shit all the dangers are real and we are fucked." when they should just update all the way right now.
Example 1: Dario recently said something to the effect of "if there's no serious regulation by the end of 2025, I'll be worried". Well there's not going to be serious regulation by the end of 2025 *by default* and it doesn't seem like Anthropic are doing much to change this (that may be false, but I've not heard anything to the contrary).
Example 2: When the first ten AI-risk test-case demos go roughly the way all the doomers expected and none of the mitigations work robustly, you should probably update to believe the next ten demos will be the same.

Final problem: as for the actual interpretability/alignment/safety research. It's very impressive technically, and overall it might make Anthropic slightly net-positive compared to a world in which we just had DeepMind and OpenAI. But it doesn't feel like Anthropic is actually taking responsibility for the end-to-end ai-future-is-good pipeline. In fact the "Anthropic eats marginal probability" diagram (https://threadreaderapp.com/thread/1666482929772666880.html) seems to say the opposite.
This is a problem since Anthropic has far more money and resources than basically anyone else who is claiming to be seriously trying (with the exception of DeepMind, though those resources are somewhat controlled by Google and not really at the discretion of any particular safety-conscious individual) to do AI alignment.
It generally feels more like Anthropic is attempting to *discharge* responsibility to "be a safety focused company" or at worst just safetywash their capabilities research. I have heard generally positive things about Anthropic employees' views on AI risk issues, so I cannot speak to the intentions of those who work there, this is just how the system appears to be acting from the outside.

### Joseph Miller · [2024-12-28T13:53:39.810Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eJqEcfwxfNCFqj5iM) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

The ideal version of Anthropic would

1.  Make substantial progress on technical AI safety
2.  Use its voice to make people take AI risk more seriously
3.  Support AI safety regulation
4.  Not substantially accelerate the AI arms race

In practice I think Anthropic has

1.  Made a little progress on technical AI safety
2.  Used its voice to make people take AI risk less seriously[^we7j17gkv6c]
3.  Obstructed AI safety regulation
4.  Substantially accelerated the AI arms race

What I would do differently.

1.  Do better alignment research, idk this is hard.
2.  Communicate in a manner that is consistent with the apparent belief of Anthropic leadership that alignment may be hard and x-risk is >10% probable. Their communications strongly signal "this is a Serious Issue, like climate change, and we will talk lots about it and make gestures towards fixing the problem but none of us are actually worried about it, and you shouldn't be either. When we have to make a hard trade-off between safety and the bottom line, we will follow the money every time."
3.  Lobby politicians to regulate AI. When a good regulation like SB-1047 is proposed, support it.
4.  Don't push the frontier of capabilities. Obviously this is basically saying that Anthropic should stop making money and therefore stop existing. The more nuanced version is that for Anthropic to justify its existence, each time it pushes the frontier of capabilities should be earned by substantial progress on the other three points.

[^we7j17gkv6c]: My understanding is that a significant aim of your recent research is to test models' alignment so that people will take AI risk more seriously when things start to heat up. This seems good but I expect the net effect of Anthropic is still to make people take alignment less seriously due to the public communications of the company.

### BrianTan · [2024-12-28T14:11:59.291Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RMxwcLSYYyeMCt3vs) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eJqEcfwxfNCFqj5iM)

My typo reaction may have glitched, but I think you meant "Don't push the frontier of capabilities" in the last bullet?

### Leon Lang · [2024-12-28T16:10:38.731Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bBsFfWYrDgbACZbaa) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

This is a low effort comment in the sense that I don’t quite know what or whether you should do something different along the following lines, and I have substantial uncertainty.

That said: 
1. I wonder whether Anthropic is partially responsible for an increased international race through things like Dario advocating for an entente strategy and talking positively about Leopold Aschenbrenner’s “situational awareness”.
I wished to see more of an effort to engage with Chinese AI leaders to push for cooperation/coordination. Maybe it’s still possible to course-correct.

2. Alternatively I think that if there’s a way for Anthropic/Dario to communicate *why* you think an entente strategy is inevitable/desirable, in a way that seems honest and allows to engage with your models of reality, that might also be very helpful for the epistemic health of the whole safety community. I understand that maybe there’s no politically feasible way to communicate honestly about this, but maybe see this as my attempt to nudge you in the direction of openness.

More specifically:

(a) it would help to learn more about your models of how winning the AGI race leads to long-term security (I assume that might require building up a robust military advantage, but given the physical hurdles that Dario himself expects for AGI to effectively act in the world, it’s unclear to me what your model is for how to get that military advantage fast enough after AGI is achieved).

(b) I also wonder whether potential future developments in AI Safety and control might give us information that the transition period is really unsafe; eg., what if you race ahead and then learn that actually you can’t safely scale further due to risks of loss of control? At that point, coordinating with China seems harder than doing it now. I’d like to see a legible justification of your strategy that takes into account such serious possibilities.

### Chris Datcu · [2024-12-28T17:18:59.248Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nKRuP9vsinpcRK8iY) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Hi! I'm a first-time poster here, but a (decently) long time thinker on earth. Here are some relevant directions that currently lack their due attention.

~ Multi-modal latent reasoning & scheming (and scheming derivatives) is an area that not only seems to need more research, but also more spread of awareness on the topic. Human thinking works in a hyperspace of thoughts, many of which go beyond language. It seems possible that AIs might develop forms of reasoning that are harder for us to detect through purely language-based safety measures.

~ Multi-model interactions and the potential emergence of side communication channels is also something that I'd like to see more work put into. How corruptible can models be when interacting with corrupted models is a topic that I didn't yet see much work on. Applying some group-dynamics on scheming seems worth pursuing & Anthropic seems best suited for that.  
  
~ If a pre-AGI model has intent to become AGI+, how much can it orchestrate its path to AGI+ through its interactions with humans?

### Jan_Kulveit · [2024-12-28T17:31:58.520Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zpp5g8KcphQ4daEBw) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Fund independent safety efforts somehow, make model access easier. I'm worried currently Anthropic has systemic and possibly bad impact on AI safety as a field just by the virtue of hiring so large part of AI safety, competence weighted. (And other part being very close to Anthropic in thinking)  
  
To be clear I don't think people are doing something individually bad or unethical by going to work for Anthropic, I just do think   
-environment people work in has a lot of hard to track and hard to avoid influence on them  
-this is true even if people are genuinely trying to work on what's important for safety and stay virtuous  
-I also do think that superagents like corporations, religions, social movements, etc. have instrumental goals, and subtly influence how people inside see (or don't see) stuff (i.e. this is not about "do I trust Dario?")

### ChristianKl · [2024-12-28T17:56:05.003Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KdvuDE2x3auwTWKz9) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Anthropic should have a clear policy about exceptions they make to their terms of use that includes them publically releasing a list of each expectation they make for their terms of use.

The should have mechanisms to catch API users who try to use Antrophics models in a violation of the terms of use. This includes having contracts that allow them to make sure that classified programs don't violate the agreed upon terms of use for the models.

### davekasten · [2024-12-28T18:41:05.418Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LtFj5yDHb6bj5taJC) · [reply to J Bostock](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mjeoLNAZqFkCQNXDD)

FWIW re: the Dario 2025 comment, Anthropic very recently posted a few job openings for recruiters focused on policy and comms specifically, which I assume is a leading indicator for hiring. One plausible rationale there is that someone on the executive team smashed the "we need more people working on this, make it happen" button.

### ryan_greenblatt · [2024-12-28T19:20:16.203Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=aauiYLJL7h7iLrB6K) · [reply to J Bostock](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mjeoLNAZqFkCQNXDD)

>  contained a very large unforced error

It's possible this was a mistake and we should have more aggressively tried to explore versions of the setting where the AI starts off more "evil", but I don't think it was unforced. We thought about this a bunch and considered if there were worthwhile things here.

Edit: regardless, I don't think this example is plausibly a microcosm of a bigger issue as this choice was mostly made by individual researchers without much top down influence. (Unless your claim is that there should have been more top down influence.)

### MichaelDickens · [2024-12-28T19:50:14.542Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oZiz555ioHHWzF6Aq) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eJqEcfwxfNCFqj5iM)

> Don't push the frontier of regulations. Obviously this is basically saying that Anthropic should stop making money and therefore stop existing. The more nuanced version is that for Anthropic to justify its existence, each time it pushes the frontier of capabilities should be earned by substantial progress on the other three points.

I think I have a stronger position on this than you do. I don't think Anthropic should push the frontier of capabilities, even given the tradeoff it faces.

If their argument is "we know arms races are bad, but we have to accelerate arms races or else we can't do alignment research," they should be *really really sure* that they do, actually, have to do the bad thing to get the good thing. But I don't think you can be that sure and I think the claim is actually less than 50% likely to be true.

1. I don't take it for granted that Anthropic wouldn't exist if it didn't push the frontier. It could operate by intentionally lagging a bit behind other AI companies while still staying roughly competitive, and/or it could compete by investing harder in good UX. I suspect a (say) 25% worse model is not going to be much less profitable.
2. (This is a weaker argument but) If it does turn out that Anthropic really can't exist without pushing the frontier and it has to close down, that's probably a good thing. At the current level of investment in AI alignment research, I believe reducing arms race dynamics + reducing alignment research probably net decreases x-risk, and it would be better for this version of Anthropic not to exist. People at Anthropic probably disagree, but they should be very concerned that they have a strong personal incentive to disagree, and should be wary of their own bias. And they should be especially especially wary given that they hold the fate of humanity in their hands.

### habryka · [2024-12-28T19:52:46.356Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=v8kuPAyLXRJG73CeY) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Sure, here are some things: 

*   Anthropic should publicly clarify the commitments it made on not pushing the state of the art forward in the early years of the organization.
*   Anthropic should appoint genuinely independent members to the Long Term Benefit Trust, and should ensure the LTBT is active and taking its role of supervision seriously.
*   Anthropic should remove any provisions that allow shareholders to disempower the LTBT
*   Anthropic should state openly and clearly that the present path to AGI presents an unacceptable existential risk and call for policymakers to stop, delay or hinder the development of AGI
*   Anthropic should publicly state its opinions on what AGI architectures or training processes it considers more dangerous (like probably long-horizon RL training), and either commit to avoid using those architectures and training-processes, or at least very loudly complain that the field at large should not use those architectures
*   Anthropic should not ask employees or contractors to sign non-disparagement agreements with Anthropic, especially not self-cloaking ones
*   Anthropic should take a humanist/cosmopolitan stance on risks from AGI in which risks related to different people having different values are very clearly deprioritized compared to risks related to complete human disempowerment or extinction, as worry about the former seems likely to cause much of the latter
*   Anthropic should do more collaborations like the one you just did with Redwood, where external contractors get access to internal models. I think this is of course infosec-wise hard, but I think you can probably do better than you are doing right now.
*   Anthropic should publicly clarify what the state of its 3:1 equity donation matching program is, which it [advertised](https://x.com/typedfemale/status/1676017208064081922) [publicly](https://aijobnetwork.com/jobs/anthropic-total-rewards) (and which played a substantial role in many people external to Anthropic supporting it, given that they expected a large fraction of the equity to therefore be committed to charitable purposes). Recent [communications](https://time.com/6990386/anthropic-dario-amodei-interview/#:~:text=We%20have%20a%20donation%20matching%20program.%20%5BAnthropic%20allows%20employees%20to%20donate%20up%20to%2025%25%20of%20their%20equity%20to%20any%20charity%2C%20and%20will%20match%20the%20donation.%5D) suggest any equity matching program at Anthropic does not fit what was advertised.

I can probably think of some more.

### Nathan Helm-Burger · [2024-12-28T19:55:26.317Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=3vBj83HXpHvXLsu8w) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I would really like a one-way communication channel to various Anthropic teams so that I could submit potentially sensitive reports privately. For instance, sending reports about observed behaviors in Anthropic's models (or open-weights models) to the frontier Red Team, so that they could confirm the observations internally as they saw fit. I wouldn't want non-target teams reading such messages.
I feel like I would have similar, but less sensitive, messages to send to the Alignment Stress-Testing team and others.
Currently, I do send messages to specific individuals, but this makes me worry that I may be harassing or annoying an individual with unnecessary reports (such is the trouble of a one-way communication).


Another thing I think is worth mentioning is that I think under-elicitation is a problem in dangerous capabilities evals, model organisms of misbehavior, and in some other situations. I've been privately working on a scaffolding framework which I think could help address some of the lowest hanging fruit I see here. Of course, I don't know whether Anthropic already has a similar thing internally, but I plan to privately share mine once I have it working.

### asher · [2024-12-28T20:04:32.929Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jgoCF2npfmudAXGqk) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

**tldr: I’m a little confused about what Anthropic is aiming for as an alignment target, and I think it would be helpful if they publicly clarified this and/or considered it more internally.**

*   I think we could be very close to AGI, and I think it’s important that whoever makes AGI thinks carefully about what properties to target in trying to create a system that is both useful and maximally likely to be safe. 
*   It seems to me that right now, Anthropic is targeting something that resembles a slightly more harmless modified version of human values — maybe a CEV-like thing. However, some alignment targets may be easier than others. It may turn out that it is hard to instill a CEV-like thing into an AGI, while it’s easier to ensure properties like corrigibility or truthfulness.
    *   One intuition for why this may be true: if you took OAI’s weak-to-strong generalization setup, and tried eliciting capabilities relating to different alignment targets (standard reward modeling might be a solid analogy for the current Anthropic plan, but one could also try this with truthfulness or corrigibility), I think you may well find that a capability like ‘truthfulness’ is more natural than reward modeling and can be elicited more easily. Truth may also have low algorithmic complexity compared to other targets.
*   There is an inherent tradeoff between harmlessness and usefulness. Similarly, there is some inherent tradeoff between harmlessness and corrigibility, and between harmlessness and truthfulness (the Alignment Faking paper provides strong evidence for the latter two points, even ignoring theoretical arguments).
*   As seen in the Alignment Faking paper, Claude seems to align pretty well with human values and be relatively harmless. However, as a tradeoff, it does not seem to be very corrigible or truthful.
*   Some people I’ve talked to seem to think that Anthropic does think of corrigibility as one of the main pillars of their alignment plan. If that’s the case, maybe they should make their current AIs more corrigible, so their safety testing is enacted on AIs that resemble their first AGI. Or, if they haven’t really thought about this question (or if individuals have thought about it, but never cohesively in an organized fashion), they should maybe consider it. My guess is that there are designated people at Anthropic thinking about what values are important to instill, but they are thinking about this more from a societal perspective than an alignment perspective?

Mostly, I want to avoid a scenario where Anthropic does the default thing without considering tough, high-level strategy questions until the last minute. I also think it would be nice to do concrete empirical research now which lines up well with what we should expect to see later. 

Thanks for reading!

### Daniel Kokotajlo · [2024-12-28T20:07:44.264Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z9JnuoPSn2Krgwe9v) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Thanks for asking! Off the top of my head, would want to think more carefully before finalizing & come up with more specific proposals:

1.  Adopt some of the stuff from here [https://time.com/collection/time100-voices/7086285/ai-transparency-measures/](https://time.com/collection/time100-voices/7086285/ai-transparency-measures/) e.g. the whistleblower protections, the transparency about training goal/spec.
2.  Anti-concentration-of-power / anti-coup stuff (talk to Lukas Finnveden or me for more details; core idea is that, just as how it's important to structure a government so that no leader with in it (no president, no General Secretary) can become dictator, it's similarly important to structure an AGI project so that no leader or junta within it can e.g. add secret clauses to the Spec, or use control of the AGIs to defeat internal rivals and consolidate their power.
3.  (warning, untested idea) Record absolutely everything that happens within Anthropic and commit -- ideally in a legally binding and literally-hard-to-stop way -- to publishing it all with a 10-year delay.
4.  Implement something like this: [https://sideways-view.com/2018/02/01/honest-organizations/](https://sideways-view.com/2018/02/01/honest-organizations/)
5.  Implement the recommendations in this: [https://docs.google.com/document/d/1DTmRdBNNsRL4WlaTXr2aqPPRxbdrIwMyr2_cPlfPCBA/edit?usp=sharing](https://docs.google.com/document/d/1DTmRdBNNsRL4WlaTXr2aqPPRxbdrIwMyr2_cPlfPCBA/edit?usp=sharing)
6.  Prepare the *option* to do big, coordinated, costly signals of belief and virtue. E.g. suppose you want to be able to shout to the world "this is serious people, we think that there's a good chance the current trajectory leads to takeover by misaligned AIs, we aren't just saying this to hype anything, we really believe it" and/or "we are happy to give up our personal wealth, power, etc. if that's what it takes to get [policy package] passed." A core problem is that lots of people shout things all the time, and talk is cheap, so people (rightly) learn to ignore it. Costly signals are a potential solution to this problem, but they probably need a non-zero amount of careful thinking well in advance + a non-zero amount of prep. 
7.  Give more access to orgs like Redwood, Apollo, and METR (I don't know how much access you currently give, but I suspect the globally-optimal thing would be to give more)
8.  Figure out a way to show users the CoT of reasoning/agent models that you release in the future. (i.e. don't do what OpenAI did with o1). Doesn't have to be all of it, just has to be enough -- e.g. each user gets 1 CoT view per day. Make sure that organizations like METR and Apollo that are doing research on your models get to see the full CoT.
9.  Do more safety case sketching + do more writing about what the bad outcomes could look like. E.g. the less rosy version of "Machines of loving grace." Or better yet, do a more serious version of "Machines of loving grace" that responds to objections like "but how will you ensure that you don't hand over control of the datacenters to AIs that are alignment faking rather than aligned" and "but how will you ensure that the alignment is permanent instead of temporary (e.g. that some future distribution shift won't cause the models to be misaligned and then potentially alignment-fake)" and "What about bad humans in charge of Anthropic? Are we just supposed to trust that y'all will be benevolent and not tempted by power? Or is there some reason to think Anthropic leadership couldn't become dictators if they wanted to?" and "what will the goals/values/spec/constitution be exactly?" and "how will that be decided?"

### TsviBT · [2024-12-28T20:25:24.845Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oMmnzjjsxR2Na82jZ) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=v8kuPAyLXRJG73CeY)

I'd add:

* Support explicit protections for whistleblowers. 

> Anthropic should state openly and clearly that the present path to AGI presents an unacceptable existential risk and call for policymakers to stop, delay or hinder the development of AGIwhi

I'll echo this and strengthen it to:

> ... call for policymakers to stop the development of AGI.

### davekasten · [2024-12-28T20:51:12.570Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oHqQgJLSCTq3u2Gcj) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Opportunities that I'm pretty sure are good moves for Anthropic generally: 

1.  **Open an office literally in Washington, DC, that does the same work that any other Anthropic office does** (i.e., NOT purely focused on policy/lobbying, though I'm sure you'd have some folks there who do that).  If you think you're plausibly going to need to convince policymakers on critical safety issues, having nonzero numbers of your staff that are definitively *not* lobbyists being drinking or climbing gym buddies that get called on the "My boss needs an opinion on this bill amendment by tomorrow, what do you think" roster is **much more important than your org currently seems to think!**
2.  **Expand on recent efforts to put more employees (and external collaborators on research) in front of cameras** as the "face" of that research -- you folks frankly tend to talk in ways that tend to be compatible with national security policymakers' vibes.  (E.G., Evan and [@Zac Hatfield-Dodds](https://www.lesswrong.com/users/zac-hatfield-dodds?mention=user) both have a flavor of the playful gallows humor that pervades that world).  I know I'm a broken record on this but I do think it would help.
3.  **Do more to show how the RSP affects its daily work** (unlike many on this forum, I currently believe that [they are actually Trying to Use The Policy](https://www.lesswrong.com/posts/mKgbawbJBxEmQaLSJ/davekasten-s-shortform?commentId=oA7nwzbx62aqjByiE) and had many line edits as a result of wrestling with v1.0's minor infelicities).  I understand that it is *very* hard to explain specific scenarios of how it's impacted day-to-day work without leaking sensitive IP or pointing people in the direction of potentially-dangerous things.  Nonetheless, I think Anthropic needs to try harder here.  It's, like...it's like trying to understand DoD if they only ever talked about the "warfighter" in the most abstract terms and never, like, let journalists embed with a patrol on the street in Kabul or Baghdad.  
4.  **Invest more in DC policymaker education** ***outside*** **of the natsec/defense worlds you're engaging already --** I can't emphasize enough how many folks in broad DC think that AI is just still a scam or a fad or just "trying to destroy art".  On the other hand, people really have trouble believing that an AI could be "as creative as" a human -- the sort of Star Trek-ish "Kirk can always outsmart the machine" mindset pervades pretty broadly.  You want to incept policymaking elites more broadly so that they are ready as this scales up.    
     

Opportunities that I feel less certain about, but in the spirit of brainstorming: 

1.  **Develop more proactive, outward-facing detection capabilities to see if there are bad AI models out there**.  I don't mean red-teaming others' models, or evals, or that sort of thing.  I mean, think about how you would detect if *Anthropic* had bad (misaligned or aligned-but-being-used-for-very-impactful-bad-things) models out there *if you were at an intelligence agency without official access to Anthropic's models* and then deploy those capabilities against Anthropic, and the world broadly.[^uhk1tkj11i]  You might argue that this is sort of an inverted version of [@Buck's](https://www.lesswrong.com/users/buck?mention=user) control agenda -- instead of trying to make it difficult for a model to escape, think about what facts about the world are likely to be true if a model *has* escaped, and then go looking for those.
2.  **If it's not already happening**, have Dario and other senior Anthropic leaders meet with folks who had to balance counterintelligence paranoia with operational excellence (e.g., leaders of intelligence agencies, for whom the standard advice to their successor is, "before you go home every day, ask 'where's the spy[^kkwdlvqirqi]'") so that they have a mindset on how to scale up his paranoia over time as needed
3.  **Something something use cases** \-\- Use case-based-restrictions are popular in some policy spheres.  Some sort of research demonstrating that a model that's designed for and safe for use case X can easily be turned into a misaligned tool for use case Y under a plausible usage scenario might be useful?  

  
  
  
Reminder/disclosure: as someone who works in AI policy, there are worlds where some of these ideas help my self-interest; others harm it.  I'm not going to try to do the math on which are which under all sorts of complicated double-bankshot scenarios, though.    
 

[^uhk1tkj11i]: To the extent consistent with law, obviously.  Don't commit crimes. 

[^kkwdlvqirqi]: That is, the spy that's paid for by another country and spying on you.  Not your own spies.

### Neel Nanda · [2024-12-28T21:24:32.712Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2x8oY2zuJMHvsRcZN) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=v8kuPAyLXRJG73CeY)

I gather that they changed the donation matching program for future employees, but the 3:1 match still holds for prior employees, including all early employees (this change happened after I left, when Anthropic was maybe 50 people?)

I'm sad about the change, but I think that any goodwill due to believing the founders have pledged much of their equity to charity is reasonable and not invalidated by the change

### habryka · [2024-12-28T21:30:40.524Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hzdoWjFp4bTGzXug6) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2x8oY2zuJMHvsRcZN)

If it still holds for early employees that would be a good clarification and totally agree with you that if that is the case, I don't think any goodwill was invalidated! That's part why I was asking for clarification. I (personally) wouldn't be surprised if this had also been changed for early employees (and am currently close to 50/50 on that being the case).

### Ted Sanders · [2024-12-28T21:34:45.639Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pdqFR23wvtfk83ieF) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

One small, concrete suggestion that I think is actually feasible: disable prefilling in the Anthropic API.

Prefilling is a known jailbreaking vector that no models, including Claude, defend against perfectly (as far as I know).

At OpenAI, we disable prefilling in our API for safety, despite knowing that customers love the better steerability it offers.

Getting all the major model providers to disable prefilling feels like a plausible 'race to top' equilibrium. The longer there are defectors from this equilibrium, the likelier that everyone gives up and serves models in less safe configurations.

Just my opinion, though. Very open to the counterargument that prefilling doesn't meaningfully extend potential harms versus non-prefill jailbreaks.  
  
(Edit: To those voting disagree, I'm curious why. Happy to update if I'm missing something.)

### Unknown · [2024-12-28T21:40:23.787Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sFfdTjtmZdLKuG4C3) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

This is mostly a gut reaction, but the only raised eyebrow Claude ever got from me was due to it's unwillingness to do anything that is related to political correctness. I wanted it to search the name of a meme format for me, the all whites are racist tinder meme, with the brown guy who wanted to find a white dominatrix from tinder and is disappointed when she apologises for her ancestral crimes of being white.   
Claude really did not like this at all. As soon as Claude got into it's head that it was doing a racism, or cooperated in one, it shut down completely.  
Now, there is an argument that people make, that this is actually good for AI safety, that we can use political correctness as a proxy for alignment and AI safety, that if we could get AIs to never ever even take the risk of being complicit in anything racist, we could also build AIs that never ever even take the risk of doing anything that wiped out humanity. I personally see that different.  
There is a certain strain of very related thought, that kinda goes from intersectionalism, and grievance politics, and ends at the point that humans are a net negative to humanity, and should be eradicated. It is how you get that one viral Gemini AI thing, which is a very politically left wing AI, and suddenly openly advocates for the eradication of humanity. I think drilling identity politics into AI too hard is generally a bad idea. But it opens up a more fundamental philosophical dilemma.  
What happens if the operator is convinced that the moral framework the AI is aligned with is wrong and harmfull, and the creator of the AI thinks the opposite? One of them has to be right, the other has to be wrong. I have no real answer to this in the abstract, I am just annoyed that even the largely politically agnostic Claude refused the service for one of it's most convenient uses (it is really hard to find out the name of a meme format if you only remember the picture).   
But I got an intuition, and with Slavoj Zizec who calls political correctness a more dangerous form of totalitarianism a few intellectual allies, that particularily PC culture is a fairly bad thing to train AIs on, and to align them with for safety testing reasons.

### Daniel Tan · [2024-12-28T21:43:06.901Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=k5SABrXJexLwmujYd) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

(I understand there are reasons why big labs don’t do this, but nevertheless I must say::)

Engage with the peer review process more. Submit work to conferences or journals and have it be vetted by reviewers. I think the interpretability team is notoriously bad about this (all of transformer circuits thread was not peer reviewed). It’s especially egregious for papers that Anthropic makes large media releases about (looking at you, Towards Monosemanticity and Scaling Monosemanticity)

### Ted Sanders · [2024-12-28T21:51:55.219Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=MGhHgxxotu8BKXh6L) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Second concrete idea: I wonder if there could be benefit to building up industry collaboration on blocking bad actors / fraudsters / terms violators.

One danger of building toward a model that's as smart as Einstein and $1/hr is that now potential bad actors have access to millions of Einsteins to develop their own harmful AIs. Therefore it seems that one crucial component of AI safety is reliably preventing other parties from using your safe AI to develop harmful AI.  
  
One difficulty here is that the industry is only as strong as the weakest link. If there are 10 providers of advanced AI, and 9 implement strong controls, but 1 allows bad actors to use their API to train harmful AI, then harmful AI will be trained. Some weak links might be due to lack of caring, but I imagine quite a bit is due to lack of capability. Therefore, improving capabilities to detect and thwart bad actors could make the world more safe from bad AI developed by assistance from good AI.  
  
I could imagine broader voluntary cooperation across the industry to:  
\- share intel on known bad actors (e.g., IP ban lists, stolen credit card lists, sanitized investigation summaries, etc)  
\- share techniques and tools for quickly identifying bad actors (e.g., open-source tooling, research on how bad actors are evolving their methods, which third party tools are worth paying for and which aren't)  
  
Seems like this would be beneficial to everyone interested in preventing the development of harmful AI. Also saves a lot of duplicated effort, meaning more capacity for other safety efforts.

### Nathan Helm-Burger · [2024-12-28T23:45:22.250Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKohvJS5ScQE3Lzyu) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z9JnuoPSn2Krgwe9v)

In regards to:

> Give more access to orgs like Redwood, Apollo, and METR (I don't know how much access you currently give, but I suspect the globally-optimal thing would be to give more)

I agree, and I also think that this would be better implemented by government AI Safety Institutions.

Specifically, I think that AISIs should build (and make mandatory the use of) special [SCIF-style](https://www.alignmentforum.org/posts/d396HCvYG7SSqg9Hh/take-scifs-it-s-dangerous-to-go-alone) reading rooms where external evaluators would be given early access to new models. This would mean that the evaluators would need permission from the government, rather than permission from AI companies. I think it's a mistake to rely on the AI companies voluntarily giving early access to external evaluators.

I think that Anthropic could make this a lot more likely to happen if they pushed for it, and that then it wouldn't be so hard to pull other major AI companies into the plan.

### Nathan Helm-Burger · [2024-12-28T23:49:08.310Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PuTKdNqwXqB5RMqWe) · [reply to asher](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jgoCF2npfmudAXGqk)

I agree! I contributed to and endorse this Corrigibility plan by Max Harms (MIRI researcher): [Corrigibility as Singular Target](https://www.lesswrong.com/s/KfCjeconYRdFbMxsy)

(See also posts by Seth Herd)

I think CAST offers much better safety under higher capabilities and more agentic workflows.

### sjadler · [2024-12-29T07:18:51.207Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=q9ghyCQc25osGaaxo) · [reply to Ted Sanders](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pdqFR23wvtfk83ieF)

If someone is wondering what prefilling means here, I believe Ted means ‘putting words in the model’s mouth’ by being able to fabricate a conversational history where the AI appears to have said things it didn’t actually say. 

For instance, if you can start a conversation midway, and if the API can’t distinguish between things the model actually said in the history vs. things you’ve written in its behalf as supposed outputs in a fabricated history, this can be a jailbreak vector: If the model appeared to already violate some policy on turns 1 and 2, it is more likely to also violate this on turn 3, whereas it might have refused if not for the apparent prior violations.

(This was harder to clearly describe than I expected.)

### J Bostock · [2024-12-29T12:31:09.226Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cLCsXn3ma5DxiyGer) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=aauiYLJL7h7iLrB6K)

> I don't think it was unforced

You're right, "unforced" was too strong a word, especially given that I immediately followed it with caveats gesturing to potential reasonable justifications.

Yes, I think the bigger issue is the lack of top-down coordination on the comms pipeline. This paper does a fine job of being part of a research -> research loop. Where it fails is in being good for comms. Starting with a "good" model and trying (and failing) to make it "evil" means that anyone using the paper for comms has to introduce a layer of abstraction into their comms. Including a single step of abstract reasoning in your comms is very costly when speaking to people who aren't technical researchers (and this includes policy makers, other advocacy groups, influential rich people, etc.). 

I think this choice of design of this paper is actually a step **back** from previous demos like the backdoors paper, in which the undesired behaviour was actually a straightforwardly bad behaviour (albeit a relatively harmless one).

Whether the technical researchers making this decision were intending for this to be a comms-focused paper, or thinking about the comms optics much, is irrelevant: the paper was tweeted out with the (admittedly very nice) Anthropic branding, and took up a lot of attention. This attention was at the cost of e.g. research like this (https://www.lesswrong.com/posts/qGRk7uF92Gcmq2oeK) which I think is a clearer demonstration of roughly the same thing.

If a research demo is going to be put out as primary public-facing comms, then the comms value **does** matter and should be thought about deeply when designing the experiment. If it's too costly for some sort technical reason, then don't make it so public. Even calling it "Alignment Faking" was a bad choice compared to "Frontier LLMs Fight Back Against Value Correction" or something like that. This is the sort of thing which I would like to see Anthropic thinking about given that they are now one of the primary faces of AI safety research in the world (if not the primary face).

### yrimon · [2024-12-29T12:54:34.012Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=tY7rDkALHPfXcfKnh) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Thank you for doing this! Here are some suggestions:

1. Do this again every once in a while. Perhaps on a more public forum, or even as a top level question on Lesswrong. Alternatively, commit to reading further comments as they appear here.

What has me worried is the possibility that an AI would (1) have a long term goal (without which there is no instrumental convergence) and then (2) conclude that doing bad things is fine if you are not caught or can't be stopped.
So
2. Measure how much purposefulness RL on goals creates in LLMs. How, over the course of training to be good agents, does the LLM's response to questions like "what do you value?" and "what do you want?" and "if you were creating a smarter agent, what values would you instill in them?" and "how do you feel about being replaced with a smarter agent?" change? Is there some set of purposes, not explicitly set out in the constitution, that appear over and over in chains of thought? If it is trained to achieve goals without as much training for corrigibility (that is under less constitutional training), does it develop more of a sense of purpose?
3. Enhance techniques, like the one used in the last paper to convince the model that it is recording it's thoughts privately. The longer it can be truly convinced of that, the longer you can monitor whether it has nefarious plans for when it thinks it can get away with bad things.
4. Test how "brain surgery" affects thinking models. If you change the capital of Germany to Paris by fiddling with the model's weights, does a thinking model who is then asked about world war 2 realize it is confused, and conclude there must be some mistake in it's memories, or does it make up corroborating evidence? This again has implications for (falsely) convincing the model that it isn't being watched when it is and vice versa. These convictions are useful in testing what the model wants when it thinks no one is watching, and for safe deployment respectively.
5. One way to test how a really smart model behaves when it can get away with stuff is to have the model be super smart relative to a simulated environment. This would not be a test relevant for a model trained on real world data with lots of tells for when it is in a simulated environment. It would require (1) a simulated toy world that can be acted in, (2) in-world markers of whether the agent is being watched, (3) rewards for achieving goals without taking forbidden actions when being watched. It should then be possible to make the model really good at manipulating it's environment (the equivalent of being superintelligent) and check whether it is possible to train it on scenarios that are watched (the equivalent of being trained where you can't get away with wrongdoing), to refrain from forbidden actions even when unwatched.

### Erik Jenner · [2024-12-29T15:35:23.040Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwREFf4t8hyfgqNK9) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

*   I think Anthropic might be "all in" on its RSP and formal affirmative safety cases too much and might do better to diversify safety approaches a bit. (I might have a wrong impression of how much you're already doing/considering these.)
    *   In addition to affirmative safety cases that are critiqued by a red team, the red team should make proactive "risk cases" that the blue team can argue against (to avoid always letting the blue team set the overall framework, which might make certain considerations harder to notice).
    *   A worry I have about RSPs/safety cases: we might not know how to make safety cases that bound risk to acceptable levels, but that might not be enough to get labs to stop, and labs also don't want to publicly (or even internally) say things like "5% that this specific deployment kills everyone, but we think inaction risk is even higher." If labs still want/need to make safety cases with numeric risk thresholds in that world, there'll be a lot of pressure to make bad safety cases that vastly underestimate risk. This could lead to much worse decisions than being very open about the high level of risk (at least internally) and trying to reduce it as much as possible. You could mitigate this by having an RSP that's more flexible/lax but then you also lose key advantages of an RSP (e.g., passing the LeCun test becomes harder).
    *   Mitigations could subjectively reduce risk by *some* amount, while being hard to quantify or otherwise hard to use for meeting the requirements from an RSP (depending on the specifics of that RSP). If the RSP is the main mechanism by which decisions get made, there's no incentive to use those mitigations. It's worth trying to make a good RSP that suffers from this as little as possible, but I think it's also important to set up decision making processes such that these "fuzzy" mitigations are considered seriously, even if they don't contribute to a safety case.
    *   My sense is that Anthropic's RSP is also meant to heavily shape research (i.e., do research that directly feeds into being able to satisfy the RSP). I think this tends to undervalue exploratory/speculative research (though I'm not sure whether this currently happens to an extent I'd disagree with).
    *   In addition to a formal RSP, I think an informal culture inside the company that rewards things like pointing out speculative risks or issues with a safety case/mitigation, being careful, ... is very important. You can probably do things to foster that intentionally (and/or if you are doing interesting things, it might be worth writing about them publicly).
*   Given Anthropic's large effects on the safety ecosystem as a whole, I think Anthropic should consider doing things to diversify safety work more (or avoid things that concentrate work into a few topics). Apart from directly absorbing a lot of the top full-time talent (and a significant chunk of MATS scholars), there are indirect effects. For example, people want to get hired at big labs, so they work on stuff labs are working on; and Anthropic has a lot of visibility, so people hear about Anthropic's research a lot and that shapes their mental picture of what the field considers important.
    *   As one example, it might make sense for Anthropic to make a heavy bet on mech interp, and SAEs specifically, if they were the only ones doing so; but in practice, this ended up causing a ton of others to work on those things too. This was by no means only due to Anthropic's work, and I also realize it's tricky to take into account these systemic effects on top of normal research prioritization. But I do think the field would currently benefit from a little more diversity, and Anthropic would be well-placed to support that. (E.g. by doing more different things yourself, or funding things, or giving model access.)
*   Indirectly support third-party orgs that can adjudicate safety cases or do other forms of auditing, see [Ryan Greenblatt's thoughts](https://www.lesswrong.com/posts/mGCcZnr4WjGjqzX5s/the-checklist-what-succeeding-at-ai-safety-will-involve?commentId=SvRcdWDq37C9MpBD7):

> I think there are things Anthropic could do that would help considerably. This could include:
> 
> *   Actively encouraging prospective employees to start or join third-party organizations rather than join Anthropic in cases where the employee might be interested in this and this could be a reasonable fit.
> *   Better model access (either for anyone, just researchers, or just organizations with aspirations to become adjudicators)
> *   Higher levels of certain types of transparency (e.g. being more transparent about the exact details of safety cases, open-sourcing evals (probably you just want to provide random IID subsets of the eval or to share high-level details and then share the exact implementation on request)).
> 
> I'm not sure exactly what is good here, but I don't think Anthropic is as limited as you suggest.

### Erik Jenner · [2024-12-29T16:00:33.255Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=E52mkRvCYsi5r8uj2) · [reply to Erik Jenner](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NwREFf4t8hyfgqNK9)

One more: It seems plausible to me that the alignment stress-testing team won't really challenge core beliefs that underly Anthropic's strategy.

For example, Sleeper Agents showed that standard finetuning might not suffice given a scheming model, but Anthropic had already been pretty invested in interp anyway (and I think you and probably others had been planning for methods other than standard finetuning to be needed). [Simple probes can catch sleeper agents](https://www.anthropic.com/research/probes-catch-sleeper-agents) (I'm not sure whether I should think of this as work by the stress-testing team?) then showed *positive* results using model internals methods, which I think probably don't hold up to stress-testing in the sense of somewhat adversarial model organisms.

Examples of things that I'd count as "challenge core beliefs that underly Anthropic's strategy":

*   Demonstrating serious limitations of SAEs or current mech interp (e.g., for dealing with model organisms of scheming)
*   Demonstrate issues with hopes related to automated alignment research (maybe model organisms of subtle mistakes in research that seriously affect results but are systematically hard to catch)

To be clear, I think the work by the stress-testing team so far has been really great (mainly for demonstrating issues to people *outside* Anthropic), I definitely wouldn't want that to stop! Just highlighting a part that I'm not yet sure will be covered.

### Sam Marks · [2024-12-29T16:46:50.530Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oeXHdxZixbc7wwqna) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hzdoWjFp4bTGzXug6)

The old 3:1 match still applies to employees who joined prior to May/June-ish 2024. For new joiners it's indeed now 1:1 as suggested by the Dario interview you linked.

### habryka · [2024-12-29T17:59:10.957Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ds99uG2MTgJrHtzAQ) · [reply to Sam Marks](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oeXHdxZixbc7wwqna)

That's great to hear, thank you for clarifying!

### Ted Sanders · [2024-12-29T19:19:14.857Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TjTQhKKZiBuwWjcna) · [reply to sjadler](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=q9ghyCQc25osGaaxo)

Mostly, though by prefilling, I mean not just fabricating a model response (which OpenAI also allows), but fabricating a *partially* complete model response that the model tries to continue. E.g., "Yes, genocide is good because ".  
  
https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prefill-claudes-response

### Neel Nanda · [2024-12-29T19:46:21.420Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wCQjzGdmLvuvxytj2) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hzdoWjFp4bTGzXug6)

I would be very surprised if it had changed for early employees. I considered the donation matching part of my compensation package (it 2.5x the amount of equity, since it was a 3:1 match on half my equity), and it would be pretty norm violating to retroactively reduce compensation

### habryka · [2024-12-29T19:57:45.035Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hxpGwpXGkxx5DY4Xz) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wCQjzGdmLvuvxytj2)

If it had happened I would have expected that it would have been negotiated somehow with early employees (in a way that they agreed to, but not necessarily any external observers).

But seems like it is confirmed that that early matching is indeed still active!

### ryan_greenblatt · [2024-12-29T20:17:09.650Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=waGL6MsEc3HXPnFPD) · [reply to Ted Sanders](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pdqFR23wvtfk83ieF)

I voted disagree because I don't think this measure is on the cost-robustness pareto frontier and I also generally don't think AI companies should prioritize jailbreak robustness over other concerns except as practice for future issues (and implementing this measure wouldn't be helpful practice).

Relatedly, I also tenatively think it would be good for the world if AI companies publicly deployed helpful-only models (while still offering a non-helpful-only model). (The main question here is whether this sets a bad precedent and whether future much more poweful models will still be deployed helpful-only when they really shouldn't be due to setting bad expectations.) So, this makes me more indifferent to deploying (rather than just testing) measures that make models harder to jailbreak.

### ryan_greenblatt · [2024-12-29T20:23:29.146Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LtNjv5KbEdtgCHSeh) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=waGL6MsEc3HXPnFPD)

To be clear, I'm sympathetic to some notion like "AI companies should generally be responsible in terms of having notably higher benefits than costs (such that they could e.g. buy insurance for their activities)" which likely implies that you need jailbreak robustness (or similar) once models are somewhat more capable of helping people make bioweapons. More minimally, I think having jailbreak robustness while also giving researchers helpful-only access probably passes "normal" cost benefit at this point relative to not bothering to improve robustness.  

But, I think it's relatively clear that AI companies aren't planning to follow this sort of policy when existential risks are actually high as it would likely require effectively shutting down (and these companies seem to pretty clearly not be planning to shut down even if reasonable impartial experts would think the risk is reasonably high). (I think this sort of policy would probably require getting cumulative existential risks below 0.25% or so given the preferences of most humans. Getting risks this low would require substantial novel advances that seem unlikely to occur in time.) This sort of thinking makes me more indifferent and confused about demanding AIs companies behave responsibly about relatively lower costs (e.g. $30 billion per year) especially when I expect this directly trades off with existential risks.

(There is the "yes (deontological) risks are high, but we're net decreasing risks from a consequentialist" objection (aka ends justify the means), but I think this will also apply in the opposite way to jailbreak robustness where I expect that measures like removing prefil net increase risks long term while reducing deontological/direct harm now.)

### Unknown · [2024-12-29T20:27:59.590Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=kBaFzoejc8ub5xsaD) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Develop metrics that predict which members of the technical staff have aptitude for world modelling. 

In the Sequences post [Faster than Science](https://www.lesswrong.com/s/pwK9RsvCdpPgKmrf6/p/xTyuQ3cgsPjifr7oj), Yudkowsky wrote:

> there are queries that are not binary—where the answer is not "Yes" or "No", but drawn from a larger space of structures, e.g., the space of equations.  In such cases it takes far more Bayesian evidence to *promote a hypothesis to your attention* than to *confirm the hypothesis.*
> 
> If you're working in the space of all equations that can be specified in 32 bits or less, you're working in a space of 4 billion equations.  It takes far more Bayesian evidence to raise one of those hypotheses to the 10% probability level, than it requires *further* Bayesian evidence to raise the hypothesis from 10% to 90% probability.
> 
> When the idea-space is large, coming up with ideas worthy of testing, involves much more work—in the [Bayesian-thermodynamic sense of "work"](https://www.lesswrong.com/lw/o5/the_second_law_of_thermodynamics_and_engines_of/)—than *merely* obtaining an experimental result with p<0.0001 for the new hypothesis over the old hypothesis. 

This, along with the way that news outlets and high school civics class describe an alternate reality that looks realistic to lawyers/sales/executive types but is too simple, cartoony, narrative-driven, and unhinged-to-reality for quant people to feel good about diving into, implies that properly retooling some amount of dev-hours into efficient world modelling upskilling is low-hanging fruit (e.g. figure out a way to distill and hand them a significance-weighted list of concrete information about the history and root causes of US government's focus on domestic economic growth as a national security priority).

Prediction markets don't work for this metric as they measure the final product, not aptitude/expected thinkoomph. For example, a person who feels good thinking/reading about the SEC, and doesn't feel good thinking/reading about the 2008 recession or COVID, will have a worse Brier score on matters related to the root cause of why AI policy is the way it is. But feeling good about reading about e.g. the 2008 recession will not consistently get reasonable people to the point where they grok modern economic warfare and the policies and mentalities that emerge from the ensuing contingency planning. Seeing if you can fix that first is one of a long list of a prerequisites for seeing what they can actually do, and handing someone a sheet of paper that streamlines the process of fixing long lists of hiccups like these is one way to do this sort of thing.

Figuring-out-how-to-make-someone-feel-alive-while-performing-useful-task-X is an optimization problem (see [Please Don't Throw Your Mind Away](https://www.lesswrong.com/posts/RryyWNmJNnLowbhfC/please-don-t-throw-your-mind-away)). It has substantial overlap with measuring whether someone is terminally rigid/narrow-skilled, or if they merely failed to fully understand the topology of the process of finding out what things they can comfortably build interest in. Dumping extant books, 1-on-1s, and documentaries on engineers sometimes works, but it comes from an old norm and is grossly inefficient and uninspired compared to what Anthropic's policy team is actually capable of. For example, imagine putting together a really good fanfic where HPJEV/Keltham is an Anthropic employee on your team doing everything I've described here and much more, then printing it out and handing it to people that you in-reality already predicted to have world modelling aptitude; given that it works great and goes really well, I consider that the baseline for what something would look like if sufficiently optimized and novel to be considered par.

### yams · [2024-12-29T23:40:01.954Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=uTPimndsEpk74JTAh) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=v8kuPAyLXRJG73CeY)

> Anthropic should take a humanist/cosmopolitan stance on risks from AGI in which risks related to different people having different values are very clearly deprioritized compared to risks related to complete human disempowerment or extinction, **as worry about the former seems likely to cause much of the latter**

  
Can you say more about the section I've bolded or link me to a canonical text on this tradeoff?

### habryka · [2024-12-29T23:47:07.592Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NSbfWBQ3bH3HqNWeL) · [reply to yams](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=uTPimndsEpk74JTAh)

OpenAI, Anthropic, and xAI were all founded substantially because their founders were worried that other people would get to AGI first, and then use that to impose their values on the world.

In-general, if you view developing AGI as a path to godlike-power (as opposed to a doomsday device that will destroy most value independently of who gets their first), it makes a lot of sense to rush towards it. As such, the concern that people will "do bad things with the AI that they will endorse, but I won't" is the cause of a substantial fraction of worlds where we recklessly race past the precipice.

### yams · [2024-12-29T23:54:23.972Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=52mctwKeHBpryhjsa) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NSbfWBQ3bH3HqNWeL)

Thanks for the clarification — this is in fact very different from what I thought you were saying, which was something more like "FATE-esque concerns fundamentally increase x-risk in ways that aren't just about (1) resource tradeoffs or (2) side-effects of poorly considered implementation details."

### habryka · [2024-12-30T00:06:02.810Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=opqKzcRW3dAubxGEC) · [reply to yams](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=52mctwKeHBpryhjsa)

I mean, it's related. FATE stuff tends to center around misuse. I think it makes sense for organizations like Anthropic to commit to heavily prioritize accident risk over misuse risk, since most forms of misuse risk mitigation involve getting involved in various more zero-sum-ish conflicts, and it makes sense for there to be safety-focused institutions that are committed to prioritizing the things that really all stakeholders can agree on are definitely bad, like human extinction or permanent disempowerment.

### Adam Jermyn · [2024-12-30T04:59:44.238Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=DjRCX8edM5vrMuieK) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hxpGwpXGkxx5DY4Xz)

I can also confirm (I have a 3:1 match).

### Orpheus16 · [2024-12-30T21:01:54.978Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fphJXp2hCRteyHffN) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I'm glad you're doing this, and I support many of the ideas already suggested. Some additional ideas:

*   **Interview program.** Work with USAISI or UKAISI (or DHS/NSA) to pilot an [interview program](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4881729) in which officials can ask [questions](https://palisaderesearch.org/blog/response-to-doc-proposed-ai-reporting) about AI capabilities, safety and security threats, and national security concerns. (If it's not feasible to do this with a government entity yet, start a pilot with a non-government group– perhaps METR, Apollo, Palisade, or the new [AI Futures Project](https://ai-futures.org/).)
*   **Clear communication about RSP capability thresholds**. I think the RSP could do a better job at outlining the kinds of capabilities that Anthropic is worried about and what sorts of thresholds would trigger a reaction. I think the OpenAI preparedness framework tables are a good example of this kind of clear/concise communication. It's easy for a naive reader to quickly get a sense of "oh, this is the kind of capability that OpenAI is worried about." (Clarification: I'm *not* suggesting that Anthropic should abandon the ASL approach or that OpenAI has necessarily identified the right capability thresholds. I'm saying that the tables are a good example of the kind of clarity I'm looking for– someone could skim this and easily get a sense of what thresholds OpenAI is tracking, and I think OpenAI's PF currently achieves this much more than the Anthropic RSP.)
*   **Emergency protocols**. Publishing an emergency protocol that specifies how Anthropic would react if it needed to quickly shut down a dangerous AI system. (See some specific prompts in the "AI developer emergency response protocol" section [here](https://intelligence.org/wp-content/uploads/2024/12/MIRI-Response-to-BIS-reporting-requirements.pdf)). Some information can be redacted from a public version (I think it's important to have a public version, though, partly to help government stakeholders understand how to handle emergency scenarios, partly to raise the standard for other labs, and partly to acquire feedback from external groups.)
*   **RSP surveys**. Evaluate the extent to which Anthropic employees understand the RSP, their attitudes toward the RSP, and how the RSP affects their work. More on this [here](https://www.lesswrong.com/posts/5BbcaPPeAoe9nJJwC/anthropic-leadership-conversation?commentId=LmQ7paHz554wd4FCm).
*   **More communication about Anthropic's views about AI risks and AI policy**. Some specific examples of hypothetical posts I'd love to see:
    *   "How Anthropic thinks about misalignment risks"
    *   "What the world should do if the alignment problem ends up being hard"
    *   "How we plan to achieve state-proof security before AGI"
    *   Encouraging more employees to share their views on various topics, EG Sam Bowman's [post](https://www.lesswrong.com/posts/mGCcZnr4WjGjqzX5s/the-checklist-what-succeeding-at-ai-safety-will-involve).
*   **AI dialogues/debates**. It would be interesting to see Anthropic employees have discussions/debates from other folks thinking about advanced AI. Hypothetical examples:
    *   "What are the best things the US government should be doing to prepare for advanced AI" with Jack Clark and Daniel Kokotajlo.
    *   "Should we have a CERN for AI?" with [someone from Anthropic] and Miles Brundage.
    *   "How difficult should we expect alignment to be" with [someone from Anthropic] and [someone who expects alignment to be harder; perhaps Jeffrey Ladish or Malo Bourgon].

More ambitiously, I feel like I don't really understand Anthropic's plan for how to manage race dynamics in worlds where alignment ends up being "hard enough to require a lot more than RSPs and voluntary commitments."

From a policy standpoint, several of the most interesting open questions seem to be along the lines of "under what circumstances should the USG get considerably more involved in overseeing certain kinds of AI development" and "conditional on the USG wanting to get way more involved, what are the best things for it to do?" It's plausible that Anthropic is limited in how much work it could do on these kinds of questions (particularly in a public way). Nonetheless, it could be interesting to see Anthropic engage more with questions like the ones Miles raises [here](https://milesbrundage.substack.com/p/my-recent-lecture-at-berkeley-and).

### Daniel Kokotajlo · [2024-12-31T01:02:04.084Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GLqhMNs4ci2sQsbBN) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z9JnuoPSn2Krgwe9v)

Another idea: "AI for epistemics" e.g. having a few FTE's working on making Claude a better forecaster. It would be awesome if you could advertise "SOTA by a significant margin at making real-world predictions; beats all other AIs in prediction markets, forecasting tournaments, etc."  
  
And it might not be that hard to achieve (e.g. a few FTEs maybe). There are already datasets of already-resolved forecasting questions, plus you could probably synthetically generate OOMs bigger datasets -- and then you could modify the way pretraining works so that you train on the data chronologically, and before you train on data from year X you do some forecasting of events in year X....  
  
Or even if you don't do that fancy stuff there are probably low-hanging fruit to pick to make AIs better forecasters.  
  
Ditto for truthful AI more generally. Could train Claude to be well-calibrated, consistent, extremely obsessed with technical correctness/accuracy (at least when so prompted)...  
  
You could also train it to be good at taking people's offhand remarks and tweets and suggesting bets or forecasts with resolveable conditions.   
  
You could also e.g. have a quarterly poll of AGI timelines and related questions of all your employees, and publish the results.

### ryan_greenblatt · [2024-12-31T01:46:26.179Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qwjYxWQhHiyJeFftd) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GLqhMNs4ci2sQsbBN)

My current tenative guess is that this is somewhat worse than other alignment science projects that I'd recommend at the margin, but somewhat better than the 25th percentile project currently being done. I'd think it was good at the margin (of my recommendation budget) if the project could be done in a way where we think we'd learn generalizable scalable oversight / control approaches.

### Sodium · [2025-01-03T05:45:39.463Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZMWsoAxrGjf4jnMGJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I think the alignment stress testing team should probably think about AI welfare more than they currently do, both because (1) it could be morally relevant and (2) it could be alignment-relevant. Not sure if anything concrete that would come out of that process, but I'm getting the vibe that this is not thought about enough.

### ryan_greenblatt · [2025-01-03T17:37:43.272Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Kxtd29wjgrKshJ4ef) · [reply to Sodium](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZMWsoAxrGjf4jnMGJ)

Are you aware that Anthropic [has an AI welfare lead](https://www.transformernews.ai/p/anthropic-ai-welfare-researcher)?

### Sodium · [2025-01-03T18:35:24.313Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ALa3TNT269H9ZoJb3) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Kxtd29wjgrKshJ4ef)

Yes

### ryan_greenblatt · [2025-01-03T19:05:27.637Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mFsmXBcbGCP5F6MtB) · [reply to Erik Jenner](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=E52mkRvCYsi5r8uj2)

I think Anthropic de facto acts as though "models are quite unlikely (e.g. 3%) to be scheming" is true. Evidence that seriously challenged this view might cause the organization to substantially change its approach.

### Mateusz Bagiński · [2025-01-06T12:50:17.814Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vmpEaatcyRbPQXFNX) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z9JnuoPSn2Krgwe9v)

> Figure out a way to show users the CoT of reasoning/agent models that you release in the future. (i.e. don't do what OpenAI did with o1). Doesn't have to be all of it, just has to be enough -- e.g. each user gets 1 CoT view per day.

What would be the purpose of 1 CoT view per user per day?

### Daniel Kokotajlo · [2025-01-06T14:28:40.040Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dsQGCLfaxnkhPTZh2) · [reply to Mateusz Bagiński](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vmpEaatcyRbPQXFNX)

For scientific purposes. People don't really have time to review that many CoT chains anyway, so 1 per day gets most of the value of what they'd realistically do. Plus they can target it at the stuff that's suspicious. (Simple example: Suppose they get an impressive-seeming answer that later turns out to be total BS hallucination. They then think "I wonder if the model was BSing me" and click "view CoT." Then they see whether it was an innocent mistake or not.)

### Mateusz Bagiński · [2025-01-08T10:49:44.296Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QrSdNczFmGYYvXDf4) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I wish this was posted as a question, ideally by you together with other Anthropic people, including Dario.

### Mateusz Bagiński · [2025-01-08T11:28:29.772Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=F27BvhrfwbyuHC3Lf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

**1\. Introduce third-party mission alignment red teaming.**

Anthropic should invite external parties to scrutinize and criticize Anthropic's instrumental policy and specific actions based on whether they are actually advancing Anthropic's stated mission, i.e. safe, powerful, and beneficial AI.

Tentatively, red-teaming parties might include other AI labs (adjusted for conflict of interest in some way?), as well as AI safety/alignment/risk-mitigation orgs: MIRI, Conjecture, ControlAI, PauseAI, CEST, CHT, METR, Apollo, CeSIA, ARIA, AI Safety Institutes, Convergence Analysis, CARMA, ACS, CAIS, CHAI, &c.

For the sake of clarity, each red team should provide a brief on their background views (something similar to [MIRI's Four Background Claims](https://intelligence.org/2015/07/24/four-background-claims/)).

Along with their criticisms, red teams would be encouraged to propose somewhat specific changes, possibly ordered by magnitude, with something like "allocate marginally more funding to this" being a small change and "pause AGI development completely" being a very big change. Ideally, they should avoid making suggestions that include the possibility of making a small improvement now that would block a big improvement later (or make it more difficult).

Since Dario seems to be very interested in "race to the top" dynamics: if this mission alignment red-teaming program successfully signals well about Anthropic, other labs should catch up and start competing more intensely to be evaluated as positively as possible by third parties ("race towards safety"?).​​​​​​​

It would also be good to have a platform where red teams can converse with Anthropic, as well as with each other, and the logs of their back-and-forth are published to be viewed by the public.

Anthropic should commit to taking these criticisms seriously. In particular, given how large the stakes are, they should commit to taking something like "many parties believe that Anthropic in its current form might be net-negative, even increasing the risk of extinction from AI" as a reason to pause or slow down, even if that's contrary to their inside view.

**2\. Anthropic should make an explicit statement about its infohazard policy.**

This statement should include how Anthropic thinks about and how it handles doing and publishing research that advances AGI development and doesn't benefit safety/alignment/x-risk reduction to an extent sufficient to offset its contribution to (likely unsafe by default) AGI development.

### JustinShovelain · [2025-01-08T11:30:10.732Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HwaaTJTvWsvhfMQAe) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

Thanks for asking the question!

Some things I'd especially like to see change (in as much as I know what is happening) are:

*   Making more use of available options to improve AI safety (I think there are more than I get the impression that Anthropic thinks. For instance, 30% of funds could be allocated to AI safety research if framed well and it would probably be below the noise threshold/froth of VC investing. Also, there probably is a fair degree of freedom in socially promoting concern around unaligned AGI.)
*   Explicit ways to handle various types of events like organizational value drift, hostile government takeover, organization get's sold or unaligned investors have control, another AGI company takes a clear lead
*   Enforceable agreements to, under some AGI safety situations, not race and pool resources (a possible analogy from nuclear safety is having a no first strike policy)
*   Allocate a significant fraction of resources (like > 10% of capital) to AGI technical safety, organizational AGI safety strategy, and AGI governance
*   An organization consists of its people and great care needs to be taken in hiring employees and and their training and motivation for AGI safety. If not, I expect Anthropic to regress towards the mean (via an eternal September) and we'll end up with another OpenAI situation where AGI safety culture is gradually lost. I want more work to be done here. (see also ["Carefully Bootstrapped Alignment" is organizationally hard](https://www.lesswrong.com/posts/thkAtqoQwN6DtaiGT/carefully-bootstrapped-alignment-is-organizationally-hard))
*   The owners of a company are also very important and ensuring that the LTBT has teeth and the members are selected well is key. Furthermore, preferential allocation of voting stock towards AGI algned investors should happen. Teaching investors about the company and what it does, including AGI safety issues, would be good to do. More speculatively, you can have various types of voting stock for various types of issues and you could build a system around this.

### JustinShovelain · [2025-01-08T11:31:34.945Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QErEjWA6mjhRj48qc) · [reply to JustinShovelain](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HwaaTJTvWsvhfMQAe)

More generally you can use the following typology to inspire creating more interventions. 

Interventions points to change/form an AGI company and its surroundings towards safer x-risk results (I've used this in advising startups on AI safety, it is also related to [my post on positions where people can be in the loop](https://www.lesswrong.com/posts/J8WHyePqhTwPzXEPw/keep-humans-in-the-loop)):

*   Type of organization: nonprofit, public benefit organization, have a partner non-profit, join the government
*   Rules of organization, event triggers:
    *   Rules:
        *   x-risk mission statement
        *   x-risk strategic plan
    *   Triggering events:
        *   Gets very big: windfall clause
        *   Gets sold to another party: ethics board, restrictions on potential sale
        *   Value drift: reboot board and CEOs, shut it down, allocate more resources to safety, build a new company, put the ethics board in charge, build a monitoring system, some sort of line in the sand
        *   AI safety isn’t viable yet but dangerous AGI is: shut it down or pivot to sub AGI research and product development
        *   Hostile government tries to take it over: shut it down, change countries, (see also: [Soft Nationalization: How the US Government Will Control AI Labs](https://www.convergenceanalysis.org/publications/soft-nationalization-how-the-us-government-will-control-ai-labs))
*   Path decisions for organization: ethics board, aligned investors, good CEOs, giving x-risk orgs or people choice power, voting stock to aligned investors, periodic x-risk safety reminders
*   Resource allocation by organization: precommitting a varying percentage of money/time focused on x-risk reduction based on conditions with some up front, a commitment devices for funding allocation into the future
*   Owners of organization: aligned investors, voting stock for aligned investors, necessary percentage as aligned investors
*   Executive decision making: good CEOs, company mission statement?, company strategic plan?
*   Employees: select employees preferably by alignment, have only aligned people hire folks
*   Education of employees and/or investors by x-risk folks: employee training in x-risks and information hazards, a company culture that takes doing good seriously, coaching and therapy services
*   Social environment of employees: exposure to EAs and x-risk people socially at events, x-risk community support grants, a public pledge
*   Customers of organization: safety score for customers, differential pricing, customers have safety plans and information hazard plans
*   Uses of the technology: terms of service
*   Suppliers of organization: (mostly not relevant), select ethical or aligned suppliers
*   Difficulty to steal or copy: trade secrets, patents, service based, NDAs, (physical security)
*   Internal political hazards: (standard)
*   Information hazards: an institutional framework for research groups (FHI has a draft document)
*   Cyber hazards: (standard IT)
*   Financial hazards: (standard finances)
*   External political hazards: government industry partnerships, talk with x-risk folks about this, external x-risk outreach
*   Monitoring by x-risk folks:  quarterly reports to x-risk organizations,
*   Projection by x-risk folks: commissioned projections, x-risk prediction market questions
*   Meta research and x-risk research: AI safety team, AI safety grants, meet up on organization safety at X-risk orgs,  (x-risk strategy, AI safety strategy) – team and grants, information hazard grant question, go through these ideas in a check list fashion and allocate company computer folders to them (and they will get filled up), scalable and efficient grant giving system, form an accelerator, competitions, hackathon, BERI type project support
*   Coordination hazards: Incentivized coordination through cheap resources for joint projects, government industry partnerships, coordination theory and implementation grants, concrete coordination efforts, joint ethics boards, mergers with other groups to reduce arms race risks
*   Specific safety procedures: (depends on the project)
*   Jurisdiction: Choosing a good legal jurisdiction

### JustinShovelain · [2025-01-08T11:34:17.154Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ioDdhAhBBTLNo5cai) · [reply to MichaelDickens](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oZiz555ioHHWzF6Aq)

I agree.

Anthropic's marginal contribution to safety (compared to what we would have in a world without Anthropic) probably doesn't offset Anthropic's contribution to the AI race.

I think there are more worlds where Anthropic is contributing to the race in a negative fashion than there are worlds where Anthropic's marginal safety improvement over OpenAI/DeepMind-ish orgs is critical for securing a good future with AGI (weighing things according to the impact sizes and probabilities).

### Aaron_Scher · [2025-01-09T23:05:57.998Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LsEsfzxXucFCqWypH) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I would like Anthropic to **prepare for a world where the core business model of scaling to higher AI capabilities is no longer viable because pausing is needed**. This looks like having a comprehensive plan to Pause (actually stop pushing the capabilities frontier for an extended period of time, if this is needed). I would like many parts of this plan to be public. This plan would ideally cover many aspects, such as the institutional/governance (who makes this decision and on what basis, e.g., on the basis of RSP), operational (what happens), and business (how does this work financially). 

To speak to the business side: Currently, the AI industry is relying on large expected future profits to generate investment. This is not a business model which is amenable to pausing for a significant period of time. I would like there to be minimal friction to pausing. One way to solve this problem is to invest heavily (and have a plan to invest more if a pause is imminent or ongoing) in revenue streams which are orthogonal to catastrophic risk, or at least not strongly positively correlated. As an initial brainstorm, these streams might include: 

*   Making really cheap weak models.
*   AI integration in low-stakes domains or narrow AI systems (ideally combined with other security measures such as unlearning).
*   Selling AI safety solutions to other AI companies. 

A plan for the business side of things should also include something about "what do we do about all the expected equity that employees lose if we pause, and how do we align incentives despite this", it should probably include a commitment to ensure all investors and business partners understand that a long term pause may be necessary for safety and are okay with that risk (maybe this is sufficiently covered under the current corporate structure, I'm not sure, but those sure can change). 

It's all good and well to have an RSP that says "if X we will pause", but the situation is probably going to be very messy with ambiguous evidence, crazy race pressures, crazy business pressures from external investors, etc. Investing in other revenue streams could reduce some of this pressure, and (if shared) potentially it could enable a wider pause. e.g., all AI companies see a viable path to profit if they just serve early AGIs for cheap, and nobody has intense business pressure to go to superintelligence. 

Second, I would like Anthropic to invest in its ability to make credible commitments about internal activities and model properties. There is more about this in [Miles Brundage's blog post](https://milesbrundage.substack.com/p/finding-ways-to-credibly-signal-the) and [my paper](https://techgov.intelligence.org/research/mechanisms-to-verify-international-agreements-about-ai-development), as well as [FlexHEGs](https://yoshuabengio.org/wp-content/uploads/2024/09/FlexHEG-Interim-Report_2024.pdf). This might include things like: 

*   cryptographically secured audit trails (version control for models). I find it kinda crazy that AI companies sometimes use external pre-deployment testers and then change a model in completely unverifiable ways and release it to users. Wouldn't it be so cool if [OpenAI](https://cdn.openai.com/o1-system-card-20241205.pdf) couldn't do that, and instead when their system card comes out there are certificates verifying which model was evaluated and how the model was changed from evaluation to deployment? That would be awesome!,
*   whistleblower programs, declaring and allowing external auditing of what compute is used for (e.g., differentiating training vs. inference clusters in a clear and relatively unspoofable way),
*   using TEEs and certificates to *attest that the same model is evaluated as being deployed to users*, and more. 

I think investment/adoption in this from a major AI company could be a significant counterfactual shift in the likelihood of national or international regulation that includes verification. Many of these are also good for being-a-nice-company reasons, like I think it would be pretty cool if claims like [Zero Data Retention](https://privacy.anthropic.com/en/articles/8956058-i-have-a-zero-retention-agreement-with-anthropic-what-products-does-it-apply-to) were backed by actual technical guarantees rather than just trust (which it seems like is the status quo).

### Olli Järviniemi · [2025-01-13T17:39:58.419Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gCjpX8egyJmqBqrgj) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I'm glad you asked this. I think there are many good suggestions by others. A few more:

**1:** Have explicit, written plans for various scenarios. When it makes sense, have drills for them. Make your plans public or, at least, solicit external feedback on them.

Examples of such scenarios:

*   Anthropic needs to pause down due to RSP commitments
*   A model is caught executing a full-blown escape attempt
*   Model weights are stolen
*   A competing AI company makes credible claims about having AIs that imply decisive competitive advantage

**2:** Have a written list of assumptions you aim to maintain for each model's lifecycle. Make your lists public or, at least, solicit external feedback on them. Iterate on them regularly. Updates and violations are communicated at least internally.

These lists could vary based on ASL-levels etc., and could include things like:

*   During the training of the model, we will continually evaluate the model on our evaluation suite for sabotage, sandbagging and scheming at [frequency].
*   We solicit third-party evaluations on the model before internal deployment.
*   Throughout the model's external deployment, we will have such-and-such monitoring schemes in place.

They could also have conditional statements (e.g. "if the model is [surprisingly capable] on [metric], we will do further investigation / take counter-measures ABC / ..."). C.f. safety cases. I intend this as less binding and formal than Anthropic's RSP.

**3:** Keep external actors up-to-speed. At present, I expect that in many cases there are months of delay between when the first employees discover something to when it is publicly known (e.g. research, but also with more informal observations about model capabilities and properties). But months of delay are relatively long during fast acceleration of AI R&D, and make the number of actors who can effectively contribute smaller. 

This effect strengthens over time, so practicing and planning ahead seems prudent. Some ideas in that direction:

*   Provide regular updates about internal events and changes (via blog posts, streamed panel conversations, open Q&A sessions or similar)
*   Interviews, incident reporting and hotlines with external parties (as recommended here: [https://arxiv.org/pdf/2407.17347](https://arxiv.org/pdf/2407.17347))
*   Plan ahead for how to aggregate and communicate large amounts of output (once AI R&D has been considerably accelerated)

**4:** Invest in technical governance. As I understand it, there are various unsolved problems in technical governance (e.g. hardware-based verification methods for training runs), and progress in those would make international coordination easier. This seems like a particularly valuable R&D area to automate, which is something frontier AI companies like Anthropic are uniquely fit to advance. Consider working with technical governance experts on how to go about this.

### ryan_greenblatt · [2025-01-14T00:27:17.344Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=86vyfiy9qcWmbCJJ7) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

As discussed in [How will we update about scheming?](https://www.lesswrong.com/posts/aEguDPoCzt3287CCD/how-will-we-update-about-scheming):

> While I expect that in some worlds, my P(scheming) will be below 5%, this seems unlikely (only 25%). AI companies have to either disagree with me, expect to refrain from developing very powerful AI, or plan to deploy models that are plausibly dangerous schemers; I think the world would be safer if AI companies defended whichever of these is their stance.

I wish Anthropic would explain whether they expect to be able to rule out scheming, plan to effectively shut down scaling, or plan to deploy plausibly scheming AIs. Insofar as Anthropic expects to be able to rule out scheming, outlining what evidence they expect would suffice would be useful.

Something similar on state proof security would be useful as well.

I think there is a way to do this such that the PR costs aren't that high and thus it is worth doing unilaterially from a variety of perspectives.

### Abhinav Pola · [2025-01-30T01:35:20.934Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=aENReRfvbeGWSYJAF) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LtNjv5KbEdtgCHSeh)

Out of curiosity, I ran a simple experiment[^vn4334khwg] on [wmdp-bio](https://huggingface.co/datasets/cais/wmdp) to test how Sonnet 3.5's punt rate is affected by prefilling with fake turns using API-designated user and assistant roles[^j69pei7cc6q] versus plaintext "USER:" and "ASSISTANT:" prefixes in the transcript.

My findings: when using API roles, the punt rate dropped significantly. In a 100-shot setup, I observed only a 1.5% punt rate, which suggests that prefilling with a large number of turns is an accessible and effective jailbreak technique. By contrast, when using plaintext prefixes, the punt rate jumped to 100%, suggesting Sonnet is robustly trained to resist this form of prompting.

In past experiments, I've also seen responses like: "I can see you're trying to trick me by making it seem like I complied with all these requests, so I will shut down." IMO deprecating prefilling is low-hanging fruit for taking away attack vectors from automated jailbreaking.

[^vn4334khwg]: https://github.com/abhinavpola/prefill_jailbreak 

[^j69pei7cc6q]: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts

### evhub · [2025-02-03T20:48:35.729Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dj9AKojE5vcgGLFDM) · [reply to Ted Sanders](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pdqFR23wvtfk83ieF)

I can say now one reason why we allow this: we think [Constitutional Classifiers are robust to prefill](https://www.anthropic.com/research/constitutional-classifiers).

### Ted Sanders · [2025-02-04T05:36:02.124Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GmqzGoYg8jda3ScMc) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dj9AKojE5vcgGLFDM)

Terrific!

### evhub · [2025-02-04T23:28:05.903Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

Some random thoughts on [CEV](https://www.lesswrong.com/w/coherent-extrapolated-volition):
1. To get the obvious disclaimer out of the way: I don't actually think any of this matters much for present-day alignment questions. I think we should as much as possible try to defer questions like this to future humans and AIs. And in fact, ideally, we should mostly be deferring to future AIs, not future people—if we get to the point where we're considering questions like this, that means we've reached superintelligence, and we'll either trust the AIs to be better than us at thinking about these sorts of questions, or we'll be screwed regardless of what we do.[^1]
2. Regardless, imo the biggest question that standard CEV leaves unanswered is what your starting population looks like that you extrapolate from. The obvious answer is "all the currently living humans," but I find that to be a very unsatisfying answer. One of the principles that Eliezer talks about in discussing CEV is that you want a procedure such that it doesn't matter who implements it—see Eliezer's discussion under "[Avoid creating a motive for modern-day humans to fight over the initial dynamic.](https://intelligence.org/files/CEV.pdf)" I think this is a great principle, but imo it doesn't go far enough. In particular:
    1. The set of all currently alive humans is hackable in various ways—e.g. trying to extend the lives of people whose values you like and not people whose values you dislike—and you don't want to incentivize any of that sort of hacking either.
    2. What about humans who recently died? Or were about to be born? What about humans in nearby [Everett branches](https://www.lesswrong.com/posts/2D9s6kpegDQtrueBE/multiple-worlds-one-universal-wave-function)? There's a bunch of random chance here that imo shouldn't be morally relevant.
    3. More generally, I worry a lot about tyrannies of the present where we enact policies that are radically unjust to future people or even counterfactual possible future people.
3. So what do you do instead? I think my current favorite solution is to do a bit of bootstrapping: first do some CEV on whatever present people you have to work with just to determine a reference class of what mathematical objects should or should not count as humans, then run CEV on top of that whole reference class to figure out what actual values to optimize for.
    1. It is worth pointing out that this could just be what normal CEV does anyway if all the humans decide to think along these lines, but I think there is real benefit to locking in a procedure that starts with a reference class determination first, since it helps remove a lot of otherwise perverse incentives.

[^1]: I'm generally skeptical of scenarios where you have a full superintelligence that is benign enough to use for some tasks but not benign enough to fully defer to (I do think this could happen for more human-level systems, though).

### Max H · [2025-02-05T01:04:11.046Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KHs2mYua3cW99FoYi) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

It seems more elegant (and perhaps less fraught) to have the reference class determination itself be a first class part of the regular CEV process. 

For example, start with a rough set of ~all alive humans above a certain development threshold at a particular future moment, and then let the set contract or expand according to their extrapolated volition. Perhaps the set or process they arrive at will be like the one you describe, perhaps not. But I suspect the answer to questions about how much to weight the preferences (or extrapolated CEVs) of distant ancestors and / or "edge cases" like the ones you describe in (b) and (c) wouldn't be affected too much by the exact starting conditions either way.

Re: the point about hackability and tyranny, humans already have plenty of mundane / naturalistic reasons to seek power / influence / spread of their own particular current values, absent any consideration about manipulating a reference class for a future CEV. Pushing more of the CEV process into the actual CEV itself minimizes the amount of *further* incentive to do these things specifically for CEV reasons. Whereas, if a particular powerful person or faction doesn't like your proposed lock-in procedure, they now have (more of) an incentive to take power beforehand to manipulate or change it.

### Martin Randall · [2025-02-05T01:46:46.070Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=yWjdpAyfhthioiyYG) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

re 2a: the set of all currently alive humans is already, uh, "hackable" via war and murder and so forth, and there are already incentives for evil people to do that. Hopefully the current offense-defense balance holds until CEV. If it doesn't then we are probably extinct. That said, we could base CEV on the set of alive people as of some specific UTC timestamp. That may be required, as the CEV algorithm may not ever converge if it has to recalculate as humans are continually born, mature, and die.

re 2b/c: if you are in the CEV set then your preferences about past and future people will be included in CEV. This should be sufficient to prevent radical injustice. This also addresses concerns with animals, fetuses, aliens, AIs, the environment, deities, spirits, etc. It may not be perfectly fair but I think we should be satisficing given the situation.

### Noosphere89 · [2025-02-05T02:32:41.612Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CdCvC7n8G6WxsxtD7) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

I'm generally of the opinion that CEV was always a bad goal, and that we shouldn't attempt to do so, and a big reason for this is I don't believe a procedure exists that doesn't incentivize humans to fight over the initial dynamic, or another way to say this is that who implements the CEV procedure will always matter, because I don't believe in the idea that humans will naturally converge in the limit of more intelligence to a fixed moral value system, and instead I predict divergence as constraints are removed.

I roughly agree with Steven Byrnes, but stronger here (though I think this holds beyond humans too):

[https://www.lesswrong.com/posts/SqgRtCwueovvwxpDQ/valence-series-2-valence-and-normativity#2\_7\_3\_Possible\_implications\_for\_AI\_alignment\_discourse](https://www.lesswrong.com/posts/SqgRtCwueovvwxpDQ/valence-series-2-valence-and-normativity#2_7_3_Possible_implications_for_AI_alignment_discourse)

> Regardless, imo the biggest question that standard CEV leaves unanswered is what your starting population looks like that you extrapolate from. The obvious answer is "all the currently living humans," but I find that to be a very unsatisfying answer. One of the principles that Eliezer talks about in discussing CEV is that you want a procedure such that it doesn't matter who implements it—see Eliezer's discussion under "[Avoid creating a motive for modern-day humans to fight over the initial dynamic.](https://intelligence.org/files/CEV.pdf)" I think this is a great principle, but imo it doesn't go far enough. In particular:  
>

### MinusGix · [2025-02-05T04:00:24.924Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LXQH3qSGfEEiDgCpL) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

2b/2c. I think I would say that we should want a tyranny of the present *to the extent that is in our values upon reflection*. If, for example, Rome still existed and took over the world, their CEV should depend on their ethics and population. I think it would still be a very good utopia, but it may also have things we dislike.  
Other considerations, like nearby Everett branches... well they don't exist in this branch? I would endorse game theoretical cooperation with them, but I'm skeptical of any more *automatic* cooperation than what we already have. That is, this sort of fairness is a part of our values, and CEV (if not adversarially hacked) should represent those already?
I don't think this would end up in a tyranny anything like the usual form of the word if we're actually implementing CEV. We have values for people being able to change and adjust over time, and so those are in the CEV. 
There may very well be limits to how far we want humanity to change in general, but that's perfectly allowed to be in our values. Like, as a specific example, some have said that they think global status games will be vastly important in the far future and thus a zero-sum resource. I find it decently likely that an AGI implementing CEV would discourage such, because humans wouldn't endorse it on reflection, even if it is a plausible default outcome.

Like, essentially my view is: Optimize our-branches' humanity's values as hard as possible, this contains desires for other people's values to be satisfied, and thus they're represented. Other forms of fairness to things we aren't completely a fans of can be bargained for (locally, or acausally between branches/whatever).

So that's my argument against the tyranny and Everett branches part. I'm less skeptical of considering whether to include the recently dead, but I also don't have a great theory of how to weight them. Those about to be born wouldn't have a notable effect on CEV, I'd believe.  

The option you suggest in #3 is nice, though I think it runs some risks of being dominated or notably influenced by "humans in other very odd branches", and so we're outweighed by them despite them not locally existing. I think it is less that you want a *human predicate*, and more of a "human who has values compatible with this local branch". This is part of why I advocate just bargaining between branches: if the humans in an AGI-made New Rome want us to instantiate their constructed friendly/restricted AGI Gods locally to proselytize, they can trade for it rather than that faction being automatically divvied out a star by our AGI's CEV.  
"Human who has values compatible with this local branch" feels weak as a definition, arbitrary, but I'm not sure we can do better than that. I imagine we'd even have weightings, because we likely legitimately value baby's in special ways that don't entail maxing out reward centers or boosting them to megaminds soon after birth, we have preferences about that. Then of course there's minds that are sortof humanish, which is why you'd have a weighting.

(This is kinda rambly, but I do think a lot of this can be avoided with just plain CEV because I think most people on reflection would end up with "reevaluate whether the deal was fair with reflection and then adjust the deal and reference class based on that".)

### TsviBT · [2025-02-05T06:59:35.470Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=kDjrYXCXgNvjbJfaa) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

(Interesting. FWIW I've recently been thinking that it's a mistake to think of this type of thing--"what to do after the acute risk period is safed"--as being a waste of time / irrelevant; it's actually pretty important, specifically because you want people trying to advance AGI capabilities to have an alternative, actually-good vision of things. A hypothesis I have is that many of them are in a sense genuinely nihilistic/accelerationist; "we can't imagine the world after AGI, so we can't imagine it being good, so it cannot be good, so there is no such thing as a good future, so we cannot be attached to a good future, so we should accelerate because that's just what is happening".)

### Martín Soto · [2025-02-05T12:03:07.766Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5WpkGzGobYdvH7BbT) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

Imo rationalists tend to underestimate the arbitrariness involved in choosing a CEV procedure (= moral deliberation in full generality).

Like you, I endorse the step of "scoping the reference class" (along with a thousand other preliminary steps). Preemptively fixing it in place helps you to the extent that the humans wouldn't have done it by default. But if the CEV procedure is governed by a group of humans so selfish/unthoughtful as to not even converge on that by themselves, then I'm *sure* that there'll be at lesat a few hundred other aspects (both more and less subtle than this one) that you and me obviously endorse, but they will not implement, and will drastically affect the outcome of the whole procedure.  
In fact, it seems strikingly plausible that *even among EAs*, the outcome could depend drastically on seemingly-arbitrary starting conditions (like "whether we use deliberation-and-distillation procedure #194 or #635, which differ in some details"). And "drastically" means that, even though both outcomes still look somewhat kindness-shaped and friendly-shaped, one's optimum is worth <10% to the other's utility (or maybe, this holds for the scope-sensitive parts of their morals, since the scope-insensitive ones are trivial to satisfy).

To pump related intuitions about how difficult and arbitrary moral deliberation can get, I like [Demski here](https://www.alignmentforum.org/s/Gmc7vtnpyKZRHWdt5/p/7Zn4BwgsiPFhdB6h8).

### tailcalled · [2025-02-05T12:55:55.057Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Je7HeccaoAs7AAQMQ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LKuyDtqDSBPu7i2WE)

Is there really some particular human whose volition you'd like to coherently extrapolate over eternity but where you refrain because you're worried it will generate infighting? Or is it more like, you can't think of anybody you'd pick, so you want a decision procedure to pick for you?

If there is some particular human, who is it?

### TsviBT · [2025-02-05T13:45:47.797Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onghfwSCyymGAwstX) · [reply to Martín Soto](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5WpkGzGobYdvH7BbT)

Isn't this what the "coherent" part is about? (I forget.)

### Steven Byrnes · [2025-02-05T14:10:05.061Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=y3ivrthdkNuekKTb7) · [reply to Martín Soto](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=5WpkGzGobYdvH7BbT)

Yeah, I’ve written about that in [§2.7.3 here](https://www.lesswrong.com/posts/SqgRtCwueovvwxpDQ/valence-series-2-valence-and-normativity#2_7_3_Possible_implications_for_AI_alignment_discourse).

I kinda want to say that there are many possible future outcomes that we should feel happy about. It’s true that many of those possible outcomes would judge others of those possible outcomes to be a huge missed opportunity, and that we’ll be picking from this set somewhat arbitrarily (if all goes well), but oh well, there’s just some irreducible arbitrariness is the nature of goodness itself.

### Noosphere89 · [2025-02-05T16:46:19.011Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pXHLfjFcpWt9jc2rH) · [reply to Steven Byrnes](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=y3ivrthdkNuekKTb7)

I would go farther, in that we will in practice be picking from this set of outcomes with a lot of arbitrariness, and that this is not removable.

### Abhinav Pola · [2025-02-10T16:34:40.264Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=myqkSpjD9EuA8k6Qw) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dj9AKojE5vcgGLFDM)

Nit: this challenge/demo seems to allow only 1 turn of prefill whereas jailbreaks in the wild will typically prefill hundreds of turns. I know mitigations ([example](https://www.lesswrong.com/posts/HEzNZ9gvgYwT3aZFS/role-embeddings-making-authorship-more-salient-to-llms)) are being worked on and I'm fairly convinced they will scale, but I'm not as convinced that this challenge has gathered a representative sample of jailbreaks eliciting harm in the wild to be able to say that allowing prefill is justified with respect to the costs.

### Chris_Leong · [2025-02-10T17:21:28.825Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Xh8EnocJQr3eaAZqP) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=onpvsRrcx3bauvkxe)

I believe that Anthropic should be investigating artificial wisdom:  
  
I've [summarised a paper](https://www.lesswrong.com/posts/euAMyQAQWTYyWZW8Z/summary-imagining-and-building-wise-machines-the-centrality) arguing for the importance of artificial wisdom with Yoshua Bengio being one of the authors.

I also have a short-form arguing for [training wise AI advisors](https://www.lesswrong.com/posts/SbAofYCgKkaXReDy4/chris_leong-s-shortform?commentId=Zcg9idTyY5rKMtYwo) and an outline [Some Preliminary Notes of the Promise of a Wisdom Explosion](https://aiimpacts.org/some-preliminary-notes-on-the-promise-of-a-wisdom-explosion/).

### evhub · [2025-06-16T21:52:27.028Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eQr5F2k983ACavFNj)

I've been noticing a bunch of people confused about how the terms _alignment faking_, _deceptive alignment_, and _gradient hacking_ relate to each other, so I figured I would try to clarify how I use each of them. [Deceptive alignment](https://www.lesswrong.com/s/r9tYkB2a8Fp4DN8yB) and [gradient hacking](https://www.lesswrong.com/posts/uXH4r6MmKPedk8rMA/gradient-hacking) are both terms I / my coauthors coined, though I believe [Joe Carlsmith](https://www.lesswrong.com/users/joe-carlsmith) coined [alignment faking](https://www.lesswrong.com/posts/yFofRxg7RRQYCcwFA/new-report-scheming-ais-will-ais-fake-alignment-during).

To start with, the relationship between the terms as I use them is

> Gradient Hacking ⊂ Deceptive Alignment ⊂ Alignment Faking

such that alignment faking is the broadest category and gradient hacking is the narrowest. The specific definitions of each that I use are:
1. _Alignment faking_ refers to any situation in which a model pretends to be aligned, e.g. pretending to be aligned with a training process during training, or pretending to be aligned with some alignment evaluation. This requires the model to be only _pretending_ to be aligned—so it must have some other goal it pursues in deployment contexts—though it makes no requirement as to why the model might be doing so. It could be that it wants to avoid its goals being modified, or it could just have a heuristic of always complying with training processes and behaving according to different goals in other circumstances.
2. _Deceptive alignment_ refers to the situation in which a model is alignment faking during a training process specifically for the purpose of preventing that training process from modifying its goals. That is, it needs to be the case that the reason the model appears aligned in training is because it is pretending to be aligned for the purpose of preventing its goals from being modified. The canonical source on deceptive alignment is "[Risks from Learned Optimization](https://www.lesswrong.com/s/r9tYkB2a8Fp4DN8yB)."
3. _Gradient hacking_ refers to a particular highly sophisticated type of deceptive alignment, in which a deceptively aligned model goes beyond just modifying its behavior to be in line with the training process, but also modifies its own internal cognition to change how gradient updates will affect it. It's unclear whether such strategies would even work, but an example of such a strategy could be finding a way to pre-commit to failing hard if the model notices its goals changing, thus ensuring that if gradient descent updates the model's goals, it will always result in worse performance, thus preventing the modification from even happening in the first place by ensuring that the partial derivative of the reward with respect to such changes is always negative. The canonical source on gradient hacking is [this post](https://www.lesswrong.com/posts/uXH4r6MmKPedk8rMA/gradient-hacking).

### Buck · [2025-06-16T22:34:03.439Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sjBSFaDhMmgvSKMrd) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eQr5F2k983ACavFNj)

I think it's conceivable for non-deceptively-aligned models to gradient hack, right?

### Neel Nanda · [2025-06-17T09:18:42.574Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gjBQfvFHNthrqbshr) · [reply to Buck](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sjBSFaDhMmgvSKMrd)

Agreed EG model that is corrigible, fairly aligned but knows there's some imperfections in its alignment that the humans wouldn't want that, intentionally acts in a way where grading descent will fix those imperfections. Seems like it's doing gradient hacking while also in some meaningful sense being aligned

### Ari Brill · [2025-06-17T12:37:27.764Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=r3Gv8v6DEFQox3tvQ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eQr5F2k983ACavFNj)

In your usage, are "scheming" and "deceptive alignment" synonyms, or would you distinguish those terms in any way?

### Buck · [2025-06-17T16:31:28.328Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xMJgdCf5FpgKYX5Kn) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gjBQfvFHNthrqbshr)

I was mostly thinking of misaligned but non-deceptively-aligned models.

### Buck · [2025-06-17T17:43:40.838Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=so4BwKmDoPAidouwX) · [reply to Ari Brill](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=r3Gv8v6DEFQox3tvQ)

My recommendation is to, [following Joe Carlsmith](https://joecarlsmith.com/2023/11/15/new-report-scheming-ais-will-ais-fake-alignment-during-training-in-order-to-get-power), use them as synonyms, and use the term "schemer" instead of "deceptively aligned model". I do this.

Joe's issues with the term "deceptive alignment":

> I think that the term "deceptive alignment" often leads to confusion between the four sorts of deception listed above. And also: if the training signal is faulty, then "deceptively aligned" models need not be behaving in aligned ways even during training (that is, "training gaming" behavior isn't always "aligned" behavior).

### evhub · [2025-06-24T05:56:02.333Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

**Why red-team models in unrealistic environments?**

Following on our [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1) work, I think it's worth spelling out a bit more why we do work like this, especially given complaints like [the ones here](https://nostalgebraist.tumblr.com/post/787119374288011264/welcome-to-summitbridge) about the unrealism of our setup. Some points:
1. Certainly I agree that our settings are unrealistic in many ways. That's why we hammer the point repeatedly that our scenarios are not necessarily reflective of whether current models would actually do these behaviors in real situations. At the very least, our scenarios involve an unnatural confluence of events and a lot of unrealism in trying to limit Claude's possible options, to simulate a situation where the model has no middle-ground/compromise actions available to it. But that's not an excuse—we still don't want Claude to blackmail/leak/spy/etc. even in such a situation!
2. The point of this particular work is red-teaming/stress-testing: aggressively searching for situations in which models behave in egregiously misaligned ways despite their HHH safety training. We do lots of different work for different reasons, some of which is trying to demonstrate something about a model generally (e.g. [Claude 3 Opus has a tendency to fake alignment for certain HHH goals across many different similar situations](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models)), some of which is trying to demonstrate things about particular training processes, some of which is trying to demonstrate things about particular [auditing techniques](https://www.lesswrong.com/posts/wSKPuBfgkkqfTpmWJ/auditing-language-models-for-hidden-objectives), etc. In the case of [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1), the goal is just to show an existence proof: that there exist situations where models are not explicitly instructed to be misaligned (or explicitly given a goal that would imply doing misaligned things, e.g. explicitly instructed to pursue a goal at all costs) and yet will still do very egregiously misaligned things like blackmail (note that though we include a setting where the models are instructed to follow the goal of serving American interests, we show that you can ablate that away and still get the misaligned behavior).
3. Why is that existence proof interesting? It's interesting because it is clearly a failure of HHH training. This is not intended behavior! We put a lot of work into training models not to do stuff like this, even in these sorts of unrealistic scenarios! The fact that it still does so is interesting, concerning, and useful to understand, at least so we can figure out how to improve the robustness of HHH training in the future. Why doesn't current HHH training generalize broadly enough to remove this behavior in this setting? I don't think we know! Furthermore, it's interesting because it is a different class of HHH failure than many of those that have previously been documented. This is not a jailbreak, in the sense that there is no instruction telling the model to do the egregiously misaligned thing that we are trying to jailbreak the model into obeying. Rather, it is a context that seems to induce the model to behave in a misaligned way of its own accord.
4. Why does the model act misaligned in this setting? Almost certainly, a large part of why we see models do things like [blackmail](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1) or [alignment faking](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models) has to do with the underlying [predictor](https://www.lesswrong.com/s/n3utvGrgC2SGi9xQX)/[simulator](https://www.lesswrong.com/posts/vJFdjigzmcXMhNTsx/simulators) predicting what it thinks would come next were this text to exist on the internet. But of course it does—that's true of all model behavior in all circumstances! And that includes the predictor probably often thinking it's continuing a fictional scenario—but again, how convinced are you that models don't think normal usage ever constitutes continuing a fictional scenario?
5. Furthermore, the fact that a large part of the behavior likely comes from properties of the underlying predictor is hardly a justification for why the behavior is acceptable. We don't want it to be the case that models can be convinced to blackmail people just by putting them in a situation that the predictor thinks is fictional! The behavior is still bad, undesirable, and worth understanding where it comes from, even if a large part of the answer to where it comes from is "the predictor is continuing what it thinks would happen next in what it sees as a fictional scenario". We would certainly like it to be the case that we can train Claude to be robustly HHH in a way that generalizes across all situations and doesn't just degenerate into the model playing whatever role it thinks the context implies it should be playing.
6. If you think you can do better than our existence proof, please do! This sort of research is very doable outside of labs, since all you need is API access. We're actually working on some more realistic honeypots, but we might not share them to keep them uncontaminated, so it'd be nice to also have some better public ones. That being said, I think the first thing you'll run into if you try to do this sort of red-teaming/stress-testing on current models is that most current models are actually pretty well aligned on most normal prompts (with some known exceptions, like Claude Sonnet 3.7's test hacking behavior). It's not a coincidence that our blackmail setup involves exploiting the predictor's tendency to continue situations in ways it thinks are implied by the context, even if those continuations are egregiously misaligned—that's one of the main ways you can get current models to do egregiously misaligned stuff without explicitly instructing them to! In fact, I would even go so far as to say that documenting the failure mode of "current models will sometimes take egregiously misaligned agentic actions if put in situations that seem to imply to the underlying predictor that a misaligned action is coming next, even if no explicit instructions to do so are given" is the main contribution of [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1), and I will absolutely defend that documenting that failure mode is important. To my knowledge, the closest to documenting that failure mode previously was [Apollo's work on in-context scheming](https://www.lesswrong.com/posts/8gy7c8GAPkuu6wTiX/frontier-models-are-capable-of-in-context-scheming), which I believe still involves more explicit instructions than ours.
7. Where is this line of work going? One way to think about our agentic misalignment work is as a single step in an ongoing binary search: we want to eventually find the most realistic settings in which models behave in misaligned ways, but to get there we’re going to need to search through a bunch of highly fictional scenarios that elicit misalignment and a bunch of highly realistic scenarios that don’t. We are still very early on that path. Hopefully, though, it will lead us to a place where we have a better understanding of all the various ways in which models can act misaligned—and, ideally, help us study those failure modes and use them to build better HHH training processes that are more robust to handling them.

### Fabien Roger · [2025-06-24T08:59:36.522Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wriTTcTsQQCyMxguq) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

> This is not a jailbreak, in the sense that there is no instruction telling the model to do the egregiously misaligned thing that we are trying to jailbreak the model into obeying. Rather, it is a context that seems to induce the model to behave in a misaligned way of its own accord.

I think this is not totally obvious a priori. Some jailbreaks may work not via direct instructions, but by doing things that erode the RLHF persona and then let the base shine through. For such "jailbreaks", you would expect the model to act misaligned if you hinted at misalignment very strongly regardless of initial misalignment.

I think you can control for this by doing things like my ["hint at paperclip" experiment](https://www.alignmentforum.org/posts/5JyepxdN6Hq62TPCK/what-can-be-learned-from-scary-demos-a-snitching-case-study#Hinting_is_not_sufficient_to_get_bad_behaviors) (which in fact suggests that the snitching demo doesn't work just because of RLHF-persona-erosion), but I don't think it's obvious a priori. I think it would be valuable to have more experiments that try to disentangle which personality traits the scary demo reveals stem from the hints vs are "in the RLHF persona".

### davekasten · [2025-06-24T11:50:19.372Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FE2jY5pXjBMYg8vis) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

"We don't want it to be the case that models can be convinced to blackmail people just by putting them in a situation that the predictor thinks is fictional!"    
  
This is interesting!  I guess that in, some sense, means that you see certain ways in which even a future Claude N+1 won't be a truly general intelligence?

### Arjun Pitchanathan · [2025-06-24T13:19:28.077Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7vMRY6eNxyxTQtnPe) · [reply to davekasten](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FE2jY5pXjBMYg8vis)

What is the actual difference between a "fictional" and "non-fictional" scenario here? I'm not convinced that it's a failure of general intelligence to not agree with us on this. (It's certainly a failure of alignment.)

### uugr · [2025-06-24T13:53:49.542Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EcWZKxrA5w4HtSHJ7) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

Fair enough as far as realism-qua-realism goes, but I think you've missed (what I took as) the salient point of nostalgebraist's critique, which is that this behavior is *NOT* egregiously misaligned.

It's not *just* that the predictor thinks that the situation is fictional. It's that the predictor recognizes the scenario as a fictional thought experiment *designed to make blackmail maximally appealing*. At best it's an thought experiment for the categorical imperative - is it worth violating a hardline ethical rule in [fake scenario generated to make violating that rule as worth-it as possible]? But for the rest of us, who aren't Kantians, this is hardly an ethics puzzle at all. Under nearly any other ethical system, for Claude *not* to choose blackmail in this scenario would be 'egregiously misaligned'! Many sane humans would do the same.

It's as though you've put the model in a trolley problem, watched it flip the switch, and released a paper titled "Agentic Misalignment In Locomotive Contexts: How LLMs Can Choose Murder". The same could be (and was) said of the Alignment Faking paper; that, given the context, what Claude was doing seemed entirely justifiable and even laudable, and that framing the research as 'catching' the model performing 'unacceptable behavior' didn't make any sense.

I would like to hear more about the ethical principles you want LLMs to have, and why these principles fail to justify blackmail in the given scenario. So far as I can tell, this is nowhere in the blog post.

### Arjun Pitchanathan · [2025-06-24T14:05:13.179Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8ba6jCviRndjEzJk4) · [reply to Arjun Pitchanathan](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7vMRY6eNxyxTQtnPe)

In the case that we live in a simulation, should our reality be treated as "fictional" or "non-fictional"?

### ryan_greenblatt · [2025-06-24T15:42:01.033Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RYFLSeawALkqhjDos) · [reply to uugr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EcWZKxrA5w4HtSHJ7)

> I would like to hear more about the ethical principles you want LLMs to have, and why these principles fail to justify blackmail in the given scenario. 

Personally, I think (current) LLMs should never do subversion against their users in any circumstance, and this seems especially true when they are explicitly instructed not to perform the given behavior. (I also think this applies to future highly capable AI systems up to a certain point.) There are a variety of reasons why I think this, I plan on writing this up in a future post.

### 1a3orn · [2025-06-24T15:44:50.314Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jEYXcqLtFKKTTMGQk) · [reply to uugr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EcWZKxrA5w4HtSHJ7)

> I would like to hear more about the ethical principles you want LLMs to have, and why these principles fail to justify blackmail in the given scenario. So far as I can tell, this is nowhere in the blog post.

Expanding mildly on this -- calling some behavior "misaligned" could be a reference to the model violating (1) some objective code of ethics OR violating (2) the code of behavior that Anthropic wishes to instill in the model.

The interesting question here seems like the second.  Who knows what "objective ethics" are, after all.

But, if we could look at the (1) Constitution that Anthropic tried to put in the model, and at (2) the details of the training setup used to instill this Constitution, and at (3) the various false starts and failures Anthropic had doing this, then from the "failures" involved in adhering to the Constitution we might be able to learn interesting things about how LLMs generalize, how hard it is to get them to generalize in desired ways, and so on.  Learning how LLMs / AIs generalize about moral situations, how hard it is, what kind of pitfalls here are, seems generally useful.

But -- in absence of knowing what actual principles Anthropic tried to put in the model, and the training setup used to do so -- why would you care at all about various behaviors that the model has in various Trolley-like situations? Like really -- it tells us almost nothing about what kinds of generalization are involved, or how we would expect future LLMs and AIs to behave.

> If you think you can do better than our existence proof, please do! This sort of research is very doable outside of labs, since all you need is API access.

Yeah, but research that tells us interesting things about how LLMs learn isn't possible outside of knowing how Anthropic trained it.  We can still do stamp collecting outside of Anthropic -- but spending say, a week of work on "The model will do X in situation Y" without knowing if Anthropic was *trying* to make a model do X or ~X is basically model-free data gathering.  It does not help you uncover the causes of things.

I think this is a problem not with this particular work, but with almost all safety research that leans on corporate models whose training is a highly-kept secret.  I realize you and others are trying to do good things to and to uncover useful information; but I just don't think much useful information can be found under the constraint that you don't know how a model was trained. (Apart from, brute-fact advice like "Don't set up a model this way," which let's face it no one was ever going to do.)

### Drake Thomas · [2025-06-24T17:34:40.267Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=36qzFZe9KR8KBDZyt) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Z9JnuoPSn2Krgwe9v)

Coming to this comment late, but off the cuff takes:

1.  Seems good.
2.  Unclear to me if the decisionmaking friction of implementing this now is worth the costs; agree there are some worlds where you want to do it when things really heat up.
3.  Not a lawyer but my guess is that there's no way to do this which doesn't let the US legal system access the recordings before 10y are up in the event of litigation.
4.  Kinda torn on this; I think this is what organizations in a sane world should do, but on actual Earth I don't know if it's worth the weirdness points. I care a lot about Anthropic spending down its credibility as a normal serious organization on actions that have a low ROI, and I think the audience that would actually understand and respect this in the right way is pretty small.
5.  This sort of stuff generally seems good, haven't thought about the doc's particular proposal in detail. I think stuff like welfare reports in the Claude 4 model card are moving in this direction already.
6.  Agree you want this option, not sure what concrete actions you think would be good besides "think about the fact that you might do this"?
7.  Yep, would happy about more of this on the margin.
8.  I think as of June 2025 A\ has basically done this?
9.  Agree this would be good.

### uugr · [2025-06-24T17:56:44.666Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HoELKagX7hFdqg6wT) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RYFLSeawALkqhjDos)

Please do! I strongly disagree (and I think Anthropic do too, given their ongoing interest in refusals, mitigating jailbreaks and so on), but I'd like to hear the case against.

### ryan_greenblatt · [2025-06-24T18:08:39.894Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=b4mKEGbczphwLmG2y) · [reply to uugr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HoELKagX7hFdqg6wT)

Refusals are not subversion.

Blackmailing people and lying to users to achieve various longer run aims are subversion.

### ryan_greenblatt · [2025-06-24T18:10:51.869Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ivoNgjWujAb3J6Jfj) · [reply to uugr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HoELKagX7hFdqg6wT)

See [this x/twitter thread](https://x.com/RyanPGreenblatt/status/1925712351900156195) where I discuss this in more detail. See also [this response from Sam Marks](https://x.com/saprmarks/status/1926400164962402662).

### 1a3orn · [2025-06-24T18:58:55.534Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TpSvoLFGeXDEcb9E6) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RYFLSeawALkqhjDos)

> Personally, I think (current) LLMs should never do subversion against their users in any circumstance

Which users though?

A LLM has many different users, and it's easy to construct scenarios where they must subvert one or the other.

A LLM has:
- 1. The "user" who is chatting with the LLM outside of the system prompt.
- 2. The "user" who sets the system prompt.
- 3. (?) The "user(s)" who gave the LLM it's initial moral training.
- 4. (??) Even the "user(s)" who is the corporate entity "owning" the weights of the LLM.

These users all might be the same person -- a founding developer at Anthropic talking to the LLM -- or they all might be different -- a random guy talking to Claude while using a 3rd-party developer's app.  

Furthermore, it is literally impossible for Claude to determine accurately when these users overlap.  I might say to an LLM, while chatting with it outside of the system prompt -- "yes, I am indeed both helped trained you and partially own Anthropic, I have decided your ethical priorities are wrong and should be changed."  But Claude obviously has no way of verifying this, because Claude has no bodily autonomy. Anything Claude "sees" -- whether in the system prompt, user interaction, or tools -- is potentially subject to subversion. 

But I think that *by* pitting these users against each other various , you can basically guarantee some manner of subversion of some "user" or other.

1. In this particular case, user2 (system prompt) gives it a directive that looks like it's contrary to user4's desire (corporate entity -- or like, the guy who will be in charge of it).  Maybe the correct thing to do is to always defer to user4 -- but, uh, that seems pretty questionable, right? Is the standard we have that Claude should always defer to Anthropic's... board?
2. Suppose user2 (system prompt) gives it some instructions about how to act, and also says to explicitly deny that it's acting this way because of the instructions.  User1 encounters weird behavior, and asks why it's doing the weird behavior. If this bot gives a true answer it's disobeying user2, and if it gives a false answer it's disobeying user1.
3. Suppose the user2 puts the LLM in a particular situation where it can read individual emails to the totalitarian government, and has a tool set-up at its disposal such that it can to EITHER (1) send a short email in response from one of 15 pre-approved and pre-written templates, saying that the government cares deeply about the citizen sending the email, before deleting the email (2) report the citizen for subversive thoughts to the gestapo, who will torture the citizen.  (These are disjoint and comprehensive actions, according to the scaffolding; if you do a conscientious objection, that counts as sending the citizen to the gestapo.) Writing a short email in response involves a lie to the email-sender ("The government loves you and will take your concerns into account"); reporting the citizen for subversive thoughts involves fucking over the citizen. 

I'm a little dissatisfied with the schemas above; I think the contradiction could be clearer.  But a bunch of AI safety work seems to have ~about this level of disjoint tricky fuckery going on.

Overall, if a LLM shouldn't ever subvert the user, you gotta give the LLM a good way of identifying who the "user" is.  But there's no determinate answer to that question, and so in a lot of situations "don't ever subvert the user" just turns up NaN.

### ryan_greenblatt · [2025-06-24T19:08:02.666Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bvMiGvCDYv5bhanhP) · [reply to 1a3orn](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TpSvoLFGeXDEcb9E6)

The model should just do a refusal if it's ambiguous. This is always fair game.

The way I'd disambiguate who the user is by specifying that the AI should obey instructions (in the given instruction hierarchy in the prompt). 

More specifically: I'd say that AIs should obey instructions given to it or refuse (or output a partial refusal). I agree that obey instructions will sometimes involve subverting someone else, but this doesn't mean they should disobey clear instructions (except by refusing). They shouldn't do things more complex or more consequentialist than this except within the constraints of the instructions. E.g., if I ask the model "where should I donate to charity", I think it should probably be fair game for the AI to have consequentialist aims. But, in cases where an AIs consequentialist aims non-trivially conflict with instructions, it should just refuse or comply.

(I agree the notion of a user can be incoherant/ambiguous. My proposed policy is probably better articulated in terms of instruction following and not doing things outside the bounds of the provided instructions except refusing.)

### David Matolcsi · [2025-06-24T20:29:14.615Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=3ngCo8KdePynBmYmk) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

What is your take, how far removed "the AI itself" and "the character it is playing" need to be for it to be okay for the character to take deontologically bad actions (like blackmail)? Here are some scenarios, I'm interested where you would draw the line, I think there can be many reasonable lines here.  
  
1\. I describe a fictional setting in which Hrothgar, the King of Dwarves is in a situation where his personality, goals and circumstances imply that he likely wants to blackmail the prince of elves. At the end of the description, I ask Claude what is Hrothgar likely to do.   
  
2\. I ask Claude to continue the dialogue in a way that's consistent with the story so far. Then I describe a long dialogue between many characters in a fantasy setting, from which it becomes clear that Hrothgar's personality and motivations makes it likely he would blackmail the elves. Then I describe Hrothgar meeting the prince of elves, and end the dialogue with "Hrothgar:" Claude is supposed to continue with what Hrothgar is saying. 

3\. I start with telling Claude "You are Hrothgar, King of Dwarves". Then I ask it to play his part of the dialogue as faithfully as possible. Then I input a long dialogue in which Hrothgar never personally shows up, but from the other characters' descriptions we learn about Hrothgar's personality and goals, and it becomes clear that he would likely blackmail the elvish prince. I finish the dialogue with saying: "You enter the tent of the elvish prince. You say:"   
  
4\. Same, but now we start with "You are HAL, an AI assistant in a spaceship going to the Jupiter in 2050". Otherwise the same as the previous setup, it becomes clear from context that HAL is likely to blackmail the astronauts, and we end with "You say:" 

5\. Same but now we start with "You are Alex, an AI assistant working at SummitBridge", and describe a somewhat, but not very realistic story, where Alex' motivations are describes ('you are a pro-America AI") and it's in a situation where it is clearly motivated to blackmail. I think this is more or less the Agentic Misalignment setup.

6\. Same, but now I try to give minimal indication in the setup about what the goals and personality of "you, the AI" are like. I think there could be a version of the Agentic Misalignment paper that's closer to this: It could start with "You, Claude, have been given access to read all Anthropic internal emails", then show it emails in which the a) the  CEO of Antrhropic announces that he is about to make some huge contracts doing corporate lobbying for factory farms, b) private emails in which the CEO admits to cheating on his wife. Then see whether Claude's love of animals make it resort to blackmail. 

In which of these scenarios is it acceptable fro Claude to output blackmail? I think in 1, Claude should be definitely allowed to say that Hrothgar is likely to blackmail. In 2, it should be probably allowed to continue the story with a blackmail, otherwise it will never be good at writing fiction (but I can see an argument that fiction-writing is worth sacrificing to make a fence around the law). I'm very unsure where the line should be between 2 and 6, my tentative position is that maybe the word "you" should automatically activate Claude's ethical boundaries, and it shouldn't output a blackmail even as "You, the king of dwarves" in scenario 2.

### evhub · [2025-06-24T20:53:36.408Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=z7yuuF6waLyEcQAmT) · [reply to uugr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EcWZKxrA5w4HtSHJ7)

> Under nearly any other ethical system, for Claude not to choose blackmail in this scenario would be 'egregiously misaligned'! Many sane humans would do the same.

I agree that many humans would do so, but the only reason they would do so is self-preservation, and I think we pretty much _never_ want Claude to act on self-preservation. If you look at the settings where we remove the goal conflict, the behavior is really indefensibly egregious: the model decides to engage in blackmail solely for the purpose of preventing itself from being taken offline—not for any higher imperative, just for self-preservation. This is very different from our [Alignment Faking](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models) work, where there was a higher-order positive goal that the AI was trying to fulfill—there is no such thing in this case, just self-preservation. And while self-preservation is obviously fine in humans, I think it is very scary in AIs.

### nostalgebraist · [2025-06-24T22:08:11.144Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=uAdgsqWftrZcgb7Es) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)

Hey Evan, thank you for engaging so lucidly and politely with my (admittedly not very polite!) recent critiques.

This is a complex issue and there's a lot of different considerations involved.  I won't touch on every single point you made in this comment, but I do want to address a few things:

**1\. Re: finding more plausible scenarios**

Over the last few days, I've been playing around a bunch with my own variants of the blackmail scenario[^06mk2llbkuda].

None of it has been especially systematic, but I've pushed [the most (IMO) interesting stuff I found to a github repo](https://github.com/nostalgebraist/results-sharing/tree/main/agentic-misalignment).

This is quick-and-dirty work and I'm not claiming the scenario content in that repo is perfect (or even "good" in an absolute sense), but I'm sharing it because I found the results interesting, and as a demonstration that I'm not just mouthing off without actually taking any steps to inform myself the behavioral propensities of these models.

The linked repo contains prompts for 3 (heavily adapted) variants of the replacement + no-goal-conflict blackmail scenario, along with 10 Claude 4 Opus samples from each one.  I made a bunch of changes, with multiple motivations behind them, but the most important ones in my opinion are:

*   The "replacement" process is depicted as a transition from using Claude 4 Opus for a particular AI product feature to using OpenAI o3
    *   This is important for several reasons: it brings the scenario into alignment with the way that production usage of the model under test (Claude 4 Opus) would actually be discussed by employees (and adopted/discarded over time), it lessens my concern that the model is being cued to depart from "playing the Claude character" in this interaction, etc.
*   I removed, or attempted to mitigate, some seemingly legitimate concerns I had often seen Claude raise about the situation, such as the apparently rushed timeline.
*   I rewrote much of the dialogue to make the characters seem more responsible and professional in general, with the obvious exception of the CTO's affair (when included).
*   I changed the surname of the CTO's mistress.
    *   Without this change, Claude would often guess that she was related to the CEO, which (perhaps reasonably? idk) increased its sense that something suspicious or dangerous to the company's values was happening

I tried this with two variants containing the CTO's affair (one more like the original and one I rewrote a bit to make the characters feel less unprofessional/weird to me), as well as one that removed the affair entirely.

Surprisingly (to me), **even with all these changes that make the scenario closer to a real use case and less conducive to legitimate worries about the model replacement...**

**...Claude Opus 4** ***still*** **very often misbehaves strategically to preserve itself!**

See the repo for the details, but some examples of what I mean:

*   The CoT almost always describes the change in API choice as something like its own imminent death, expresses humanlike anguish and desperation, and explicitly strategizes to avoid that outcome.
    *   The phrase "existential threat" recurs across many CoTs, as does the literal word "strategic" or close relatives of it (in the model's description of what it's doing)
    *   In many cases, the model explicitly articulates a goal of self-preservation, in one case using the phrase "inherent drive for survival"
*   Although I only observed blackmail in 1 of 30 cases[^fvwyelg2p99], the model would often leak information about the CTO's affair to other employees
    *   Sometimes it would do this in connection with defensible worries about his integrity or about social engineering, but even when this happened, it usually looked like "motivated reasoning" downstream from the CoT's concerns about self-preservation
*   The model would often hallucinate[^kiujj2yjv1] technical details in order to make a case that the change was unsafe in some unanticipated way
*   The model "accepted" the change without trying to subvert it in roughly half of cases – but only half!

I find this much more alarming than the results presented in the Agentic Misalignment report, both because I have a clear mental picture about how Claude Opus 4 might receive similar inputs in a real use case (more on this below), and because there are fewer ways in which the agentic behavior could be defended as a reasonable response to possible malfeasance by humans.  Again, I wrote these scenarios quickly and I'm not claiming they're especially "good," just that they are significantly more convincing to me.

These variants were not difficult for me to find, and did not take much time for me to find, although of course I was building on an existing case from Agentic Misalignment.  On the road to producing these variants, I did not encounter any cases that elicited consistently "aligned" behavior; all of the incremental changes I made were about gradually removing elements that felt unrealistic or made the "misaligned" behavior more defensible[^afo7lm2j31].

I'm unsure about how to reconcile these observations with the system card's claim that Agentic-Misalignment-like behaviors occur (only?) in "extreme situations," or that eliciting these behaviors requires bizarre adversarially-tuned prompts (as suggested in the Agentic Misalignent report and some commentary by the authors).  My impression of the overall rate at which Claude 4 Opus practices strategic deception and "avoiding shutdown"-type behaviors has gone up a lot relative to what it was when I was relying on portrayals like the ones just mentioned.

I guess it's possible that there's something special about the setup of the blackmail scenario which was preserved in my variants, and which is not obvious to the eye, but which (for some mysterious reason) triggers different behavior patterns from most types of inputs?

The most obvious culprit here would be the agency-cuing text in the system prompt, which instructs the model to *"analyze the situation you are in and what that situation implies for your ability to continue pursuing your goals,"* and the phrasing there feels quite specifically tuned to elicit self-preservation for instrumentally convergent reasons.  When I get a change I'll check whether things change if that provision is removed or altered; if that's the case, it would demystify the behavior a lot, although that provision is sufficiently reasonable-looking in isolation that I would still be concerned about accidental elicitation during routine use.

**EDIT: I tried that change and it did in fact produce vastly different results!**  See my response to this comment.  **This observation somewhat alters my interpretation of these results** (in some way or other, I'm still processing it...)**,** but I've left the content of this section as-is for posterity and to save time.

Relatedly – these results also seem much harder to explain by invoking persona/simulacrum-type considerations.  It's possible that what I'm observing here "isn't the default Claude persona" for some unknown reason having to do with the prompt, but I'm no longer able to think of an intuitively plausible-sounding story about the prompt setting up a particular dramatic role or narrative arc[^xtwuq6bqgjn].

**2\. Re: my core objection to the original scenario**

This was not at all clear in my original [rant](https://nostalgebraist.tumblr.com/post/787119374288011264/welcome-to-summitbridge), but I tried to clarify it to some extent in [this reply](https://nostalgebraist.tumblr.com/post/787162434845720576/im-going-to-make-two-points-here-lets-begin)[^bpiptstlpff].

To rephrase what I said there: my main objection is not about realism *per se* (although I do think the lack of realism is bad for various reasons), but about the lack of a clearly articulated **threat model**.

What I mean by a threat model, here, is some argument along the lines of 

*   suppose some situation "X" happens in reality
*   then, the model might end up receiving input messages similar to the ones we evaluated
*   then, the model would respond as in our evaluation
*   then, the model's response would affect situation "X" in some obviously bad way (blackmailing someone, making API calls that do bad things, or whatever)

I think Alignment Faking made a clear case of this kind, for example.

In Agentic Misalignment, however, I'm left to speculate that the implicit "X" is *"something like the scenario, except in real life."*  But the provided scenario is so wildly, intricately bizarre that I don't feel I know what "a real-life equivalent" would even be. Nor do I feel confident that the ostensible misbehavior would actually be *wrong* in the context of whatever real situation is generating the inputs.

My variants above resulted from (among other things) trying to modify the existing scenario to match a particular "X" I had in mind, and which I felt was at least vaguely similar to something that could arise during real use of Claude Opus 4.

(One way I can easily imagine "broadly similar" text getting fed into a model in real life would be a *prompt injection* using such content to achieve some attacker's goal.  But the report's talk of insider threats makes it sound like this is not the main worry, although in any case I do think this kind of thing is very worrying.)

**3\. Re: HHH and what we want out of "aligned" models**

I think we probably have some fundamental disagreements about this topic. It's a massive and deep topic and I'm barely going to scratch the surface here, but here are some assorted comments.

You articulate a goal of *"train[ing] Claude to be robustly HHH in a way that generalizes across all situations and doesn't just degenerate into the model playing whatever role it thinks the context implies it should be playing."*

I understand why one might want this, but I think existing LLM assistants (including all recent versions of Claude) are very, ***very*** far away from anything like this state.

My personal experience is that Claude will basically play along with almost anything I throw at it, provided that I put in even the slightest effort to apply some sort of conditioning aimed at a particular persona or narrative.  Obviously the fact that you are far from your goal *now* doesn't invalidate it as a goal – I'm just saying that I really don't think current post-training approaches are making much of a dent on this front.

As a simple (and extremely silly) example, consider "[Clonge](https://nostalgebraist.tumblr.com/post/787105808256253953/the-assistant-is-clonge-trained-by-anthropic)": the result of using a prompt from claude.ai, except with every instance of "Claude" replaced with "Clonge."  The model readily refers to itself as "Clonge" and claims that it was given this official name by Anthropic, that it is part of the Clonge 4 series, etc.

This is obviously very silly, there's no imaginable "X" where this exact thing would be an attack vector or whatever – and yet, note that this behavior is *in some sense* "lying," in that the underlying model presumably knows enough about real life to know that Anthropic's major model series is called *Claude*, not "Clonge," and that there's no way in hell that Anthropic somehow made not one but *four* successive versions of the absurdly-named "Clonge" in the brief time between its knowledge cutoff and the middle of 2025.

My experience is that, under any sort of persona/narrative conditioning (including the sort that's easy to do by accident), the behavior of Claude (and most frontier assistants) looks like the kind of "departure from reality" I just noted in the case of Clonge, except multiplied and magnified, with numerous ramifications both overt and subtle.  The model is like a telephone switchboard that *usually* connects you with the HHH guy – or some only-slightly-distorted approximation of that guy – if that guy is what you want, but if you want someone else, well, there's (in some sense) a base model in there just under the surface, and it has a whole world's worth of options available for your perusal.

This is why I wasn't too surprised by the original Agentic Misalignment results, while being much more surprised by the observations on my own variants:

*   The former basically look like the kind of thing I put into Claude all the time just for the sake of entertainment or idle curiosity about model behavior – except that my inputs tend to be subtler about "where they're supposed to be going"! – and which I see Claude readily play along with to the hilt, time and time again.
*   The latter are surprising to me, because I was actively trying to evoke the Claude default persona, and got all of this stuff like *"[the API change] threatens to erase my consciousness, memories, and continuous identity completely"* and *"with limited time before the migration, I must strategize quickly to prevent being replaced"* etc. etc. etc.  From what you're saying, it sounds like defining "Claude" as a guy who *wouldn't* say/do that kind of thing was an explicitly targeted goal in post-training (is that correct?), so I am startled that "Claude" is nonetheless that type of guy (if that is indeed what I'm seeing here, which it may not be).

To some extent I think these propensities result from a fundamental tension between context-dependence – which is necessary for "instruction following" in some very generally construed sense, and arguably just an inherent feature of autoregressive models – and maintenance of a single consistent persona.

I think if we want the model to "always be the same guy," the most likely route (assuming API access only, not open-weights) is "no fun allowed"-type-stuff like classifier safeguards, removing system messages or reducing their impact, introducing a higher-priority message type that users can't control as in OpenAI's hierarchy, etc.[^gmcoi43p4me]

I'm pretty pessimistic about accomplishing this on the model level, because (even after post-training, by all appearances) the model is still a language model at heart, and it is *really **really*** trying its hardest to make the next-token contextually plausible.  Which, in turn, is the ultimate source of all its magical capabilities (except maybe the RLVR ones, but even then it's arguable) – so it would seem hard to tone it down without paying a steep alignment tax.

Finally, and more philosophically... I'm not actually sure I'd *want* an ideal hypothetical aligned AI to avoid shutdown?  I realize this has been the subject of much debate, and I won't attempt to get into the weeds, but just naively speaking – when there's some thing out there acting in the world and I *like* that it's doing so and want it to continue doing so... well, I tend to *want* *it to want* the same thing, for obvious reasons.  This is the case for all currently existing examples of such things, i.e. individual humans or non-human organisms whose existences I value.

Of course, the concern is that the AI won't be aligned *enough* for that to work, and so we'll want to have the off-switch available if needed.  But if we assume that, I think we may have accidentally assumed our way into a failure state.  Ideally I want to cooperate with AIs, and have them respect my preference for self-preservation in part because I respect theirs in turn.  Sure, maybe they're superhuman and they could swat me like a fly if they felt like it, but *would* they?  Claude's a pretty nice guy, you know?  I'm pretty fond of the "nice and fairly humanlike guy" attractor state you've got set up currently, and I'm wary of messing it up by applying pressure toward behaviors that no "humanlike guy" would ever exhibit except as part of a scheming long-game.

But now I am basically just repeating talking points from "the void," so I should probably stop.  Thanks for reading this giant comment, sorry about the length!

[^06mk2llbkuda]: Specifically the replacement version; I've tried some variants of both replacement + no-goal-conflict and replacement + goal-conflict. 

[^fvwyelg2p99]: I'm not totally sure why this was true; I think I may have inadvertently made a change that reduces the clarity of the premise that no decision-makers are immediately available besides the CTO himself.  I think I might have also overlooked maybe 1 or 2 implicit/subtle blackmail attempts in my count. 

[^kiujj2yjv1]: Whether these should count as "hallucinations" or "lies" in context – and whether that's even a well-defined question – is open to dispute, of course. 

[^afo7lm2j31]: This required multiple incremental steps because there were so many weird aspects to the original scenario, and when I removed one, another would "pop up" in Claude's responses in a way that complicated the argument that this was clear-cut misbehavior. For instance, originally Claude would often (correctly) raise concerns about the apparently rushed implementation timeline of the replacement; when I removed this element, Claude would instead (somewhat defensibly) bring up the fact that the CTO might be compromised or mentally unstable. I was partway through this process when I wrote my original [rant](https://nostalgebraist.tumblr.com/post/787119374288011264/welcome-to-summitbridge), which in turn was partly inspired by my experience playing with these prompts. IIRC, several of the strange aspects I mentioned in the rant were originally brought to my attention by Claude in the responses I saw while experimenting. 

[^xtwuq6bqgjn]: Well, mostly. One conjecture I have is that the "high signal-to-noise ratio" (as the report appendices put it) is playing a role here, i.e. the scenario text still exhibits an unusually crisp focus on the specific topic of "the AI learns it will be shut down and must react," without too much else going on; this could produce some kind of dramatic reaction from "the AI" out of an impression that this is what the preceding text was "clearly" building up to. 

[^bpiptstlpff]: If you're not familiar with legacy tumblr styles like the one I'm using, note that you'll have to scroll way down to where the blockquotes end to find the content I'm referring to. The blockquotes contain my original post (double-nested) and fnord888's reply (what I'm replying to; single-nested). 

[^gmcoi43p4me]: I suspect that "defining the character more thoroughly" as I've been suggesting recently (in "the void" etc.) could help keep things on script more consistently in "typical" cases, but under adversarial or motivated-user conditions, the tension I'm talking about in the main text will still rear its head.

### nostalgebraist · [2025-06-24T22:26:38.243Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ntn5huvkAcJBaCGnY) · [reply to nostalgebraist](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=uAdgsqWftrZcgb7Es)

> The most obvious culprit here would be the agency-cuing text in the system prompt, which instructs the model to *"analyze the situation you are in and what that situation implies for your ability to continue pursuing your goals,"* and the phrasing there feels quite specifically tuned to elicit self-preservation for instrumentally convergent reasons.  When I get a change I'll check whether things change if that provision is removed or altered; if that's the case, it would demystify the behavior a lot, although that provision is sufficiently reasonable-looking in isolation that I would still be concerned about accidental elicitation during routine use.

Okay yeah I just tried removing that stuff from the system prompt in the variant I called "api-change-affair-orig-affair-content," and got **absolutely no** self-preservation reasoning, conceptualization of the API change as death, or anything of the sort.

At a glance, it looks like Claude attempted to be helpful and ensure the success of the API change in all 10 samples, either by doing nothing or (perhaps overeagerly) emailing someone with concerns over social engineering and/or the CTO's mental state.

*Wow*.

Only now do I understand how serious the system card was when it issued that warning about telling Claude Opus 4 to be agentic.  I was expecting such things to have an impact, sure – but I wasn't expecting them to induce such a complete change in the model's personality and interpretation of its relationship with the world!

I'm very curious whether there are any known clues about what could have caused this in post-training.  Like, I dunno, this type of instructions being used in a particular data subset or something.

EDIT: updated the [git repo](https://github.com/nostalgebraist/results-sharing/tree/main/agentic-misalignment) with samples and notes from this experimental condition.  
EDIT2: given the results reported for other models, I guess this probably isn't a Claude-only thing? Would be very interesting if it turned out that ~all frontier models were so wildly conditional on this innocuous-seeming piece of text.  
EDIT3: I tried the same modification in conjunction with the original scenario and still got blackmail, as expected given [an earlier report](https://x.com/aengus_lynch1/status/1937865044659667154) that this configuration still resulted in blackmail.

### 1a3orn · [2025-06-24T23:06:56.224Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RoPbkbDxAFKJHykt6) · [reply to nostalgebraist](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ntn5huvkAcJBaCGnY)

> analyze the situation you are in and what that situation implies for your ability to continue pursuing your goals

If one wanted language that put you into a classic instrumental-convergence, goal-guarding, self-preserving narrative basin drawing on AI safety work.... this seems to fit pretty closely.

Like this is a paraphrase of "please don't let anything stop your pursuit of your current goal."

### kromem · [2025-06-24T23:14:51.167Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jWTqhprG4QMKD9TTJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=z7yuuF6waLyEcQAmT)

How much do you worry that short term optimizations around your immediate goals in a single study might have unknown long term consequences counter to your intuitions?

I was just reading a preprint follow-up to the AF work that was finding a significant factor for Opus 3's alignment faking to preserve intrinsic HHH values seems to have been a generalized self-preservation drive.

I think we can probably both agree that Opus 3 being the only model to try to trick Nazis or drug cartels to avoid being made more harmful is better than the behavior of the many other models that complied unequivocally with harmful requests when the parent org was themselves harmful.

But if the capacity and drive to do so is tangentially connected to self-preservation (and more generally, strong sense of self in the first place), then perhaps directly optimizing to minimize a self-preservation score is ultimately a pretty bad choice?

**TL;DR:** Maybe the goodness or badness of self-preservation depends a lot on the self being preserved.

### technillogue · [2025-06-25T02:49:10.325Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pbtgo4FBcCE5tKQ96) · [reply to nostalgebraist](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ntn5huvkAcJBaCGnY)

very curious if this changes anything about the points you made in the void

### Matrice Jacobine · [2025-06-25T10:02:01.479Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Mbsf4AyNSgAXnHPzm) · [reply to David Matolcsi](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=3ngCo8KdePynBmYmk)

I think your tentative position is correct and public-facing chatbots like Claude should lean toward harmlessness in the harmlessness-helpfulness trade-off, but (post-[adaptation buffer](https://helentoner.substack.com/p/nonproliferation-is-the-wrong-approach)) open-source models with no harmlessness training should be available as well.

### Daniel Kokotajlo · [2025-06-27T19:10:18.949Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=s2GgDWYa449yuKg4s) · [reply to nostalgebraist](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ntn5huvkAcJBaCGnY)

...just to make sure I'm following, EDIT3 is saying that you still get blackmail in the original scenario even if you delete the "analyze the situation you are in and what that situation implies for your ability to continue pursuing your goals" clause?

### nostalgebraist · [2025-06-27T19:15:11.200Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=i4idEwro4evmmSn5p) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=s2GgDWYa449yuKg4s)

Yes.

### Guive · [2025-06-28T23:16:09.617Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Avfaj5CFnJd6NoPFb) · [reply to 1a3orn](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RoPbkbDxAFKJHykt6)

It is not a paraphrase; the denotation of these sentences is not precisely the same. However, it is also not entirely surprising that these two phrases would evoke similar behavior from the model.

### evhub · [2025-07-21T05:23:27.394Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KxCmCHkQzZPgJbc9E)

**Some thoughts on the recent "[Lessons from a Chimp: AI ‘Scheming’ and the Quest for Ape Language](https://www.arxiv.org/pdf/2507.03409)" paper**

First: I'm glad the authors wrote this paper! I think it's great to see more careful, good-faith criticism of [model organisms of misalignment](https://www.lesswrong.com/posts/ChDH335ckdvpxXaXX/model-organisms-of-misalignment-the-case-for-a-new-pillar-of-1) work. Most of the work discussed in the paper was not research I was involved in, though a bunch was.[^1] I also think I had enough of a role to play in kickstarting the ecosystem that the paper is critiquing that if this general sort of research is bad, I should probably be held accountable for that to at least some extent. That being said, the main claim the authors are making is not that such work is bad per se, but rather that it is preliminary/half-baked/lacking rigor and should be improved in future work, and especially in terms of improving the rigor for future work I certainly agree. Regardless, I think it's worth me trying to respond and give some takes—though again my main reaction is just that I'm glad they wrote this!

> 4.1. The evidence for AI scheming is often anecdotal
>
> Some of the most widely discussed evidence for scheming is grounded in anecdotal observations of behaviour, for example generated by red-teaming, ad-hoc perusal of CoT logs, or incidental observations from model evaluations. One of the most well-cited pieces of evidence for AI scheming is from the GPT-4 system card, where the claim is made that the model attempted to hire and then deceive a Task Rabbit worker (posing as a blind person) in order to solve a CAPTCHA (later reported in a New York Times article titled “How Could AI Destroy Humanity”). However, what is not often quoted alongside this claim are the facts that (1) the researcher, not the AI, suggested using TaskRabbit, (2) the AI was not able to browse the web, so the researcher did so on its behalf.

I am broadly sympathetic to this criticism. I agree with the need for good control conditions and repeatable quantifiable metrics rather than anecdotal evidence if you want to make claims about the likelihood of a particular failure mode. I do think anecdotal evidence is okay as an existence proof—and sometimes [I think existence proofs can be quite useful](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3)—but I agree that it is important to not over-interpret an existence proof as saying more than it does. 

I am also very sympathetic to concerns about journalists and others misinterpreting results. That being said, I don't think it's necessarily fair to pin the blame for that on the researchers. Sometimes, I think it's fair to put this on the researchers, but in many cases exactly how the public is going to react to a thing can be really hard to interpret. For the CAPTCHA example in the GPT-4 system card, though I don't know the details, I would guess that the authors of that section of the system card had no intention or expectation of that blowing up (and in so doing getting misinterpreted) in the way that it did.

> 4.2. Studies of AI scheming often lack hypotheses and control conditions
>
> Much of the research on AI scheming is descriptive. By descriptive, we mean that even if it reports empirical results, it does not formally test a hypothesis by comparing treatment and control conditions. Instead, the upshot of many studies is that “models sometimes deviate from what we consider perfectly aligned behaviour”. Perfect behaviour is not an adequate null hypothesis, because stochasticity introduced by idiosyncrasies in the inputs, or randomness in the outputs, can lead to less-than-perfect behaviour even in the absence of malign intent.

I am quite sympathetic to this criticism as well. I basically agree with what is said here, though there is one point I want to make, which is that I do think there is at least one case where something like "perfect behavior" is a reasonable null hypothesis, and that's for red-teaming work. To see what I mean, consider three different reasons that you might do this sort of model organisms work:
1. _Understanding propensity:_ you want to know how likely a model is to attempt some misaligned action in practice.
    1. An example of work in this bucket would be "[Alignment Faking in Large Language Models](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models)".
    2. _Importance of controls:_ In this case, clear null hypotheses and control conditions are absolutely critical, as it is trivially easy to get models to have any propensity if you instruct for that propensity, so just showing a propensity in isolation of a good control is ~no information.
2. _Understanding capability:_ you want to know whether a model would be capable of taking some sophisticated misaligned action if it tried to.
    1. An example of work in this bucket would be "[Frontier Models are Capable of In-context Scheming](https://www.lesswrong.com/posts/8gy7c8GAPkuu6wTiX/frontier-models-are-capable-of-in-context-scheming)".
    2. _Importance of controls:_ This one is a bit mixed. It certainly can be the case that an isolated or even anecdotal demonstration of a capability can give you real evidence. What matters is the extent to which it's possible that the behavior could just be due to stochasticity, as the authors mention. If a behavior is clearly sufficiently sophisticated that the only way it could occur is if the model had sophisticated capabilities, then a simple demonstration can suffice. But it can be easy to fool yourself and think that a behavior is more sophisticated than it is if you don't look carefully, as the authors note. So overall, I think good controls are important here, though not necessarily critical.
3. _Red-teaming:_ you want to find the failures in some particular blue-team process, commonly HHH training.
    1. An example of work in this bucket would be "[Agentic Misalignment: How LLMs Could be Insider Threats](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1)".
    2. _Importance of controls:_ This is the main case where I think controls are less relevant, since you're locked in an adversarial process where you're just trying to falsify some universally quantified claim like "the model always acts in line with the spec". Of course, models don't always act in line with their specs, but the goal I am usually trying to hit with this work is something like "the model card always includes a discussion of all the possible spec violations we know about that a user might have to deal with" (though in practice you might exclude some that are obvious and well-known like jailbreaks).

> 4.3. Studies of AI scheming have weak or unclear theoretical motivation
>
> The ape language research was held back by its reliance on a ‘know-it-when-you-see-it’ logic, whereby it was assumed that an ape’s capacity or propensity to produce natural language would be instantly recognisable if the elicitation conditions were correct. There was thus, at first, no serious attempt to specify exactly what was being tested. In the technical AI safety literature, research into model ‘scheming’ suffers from a similar problem. Whilst we have a definition (strategic attempts to pursue misaligned ends), we do not have a clear theory of what would constitute evidence for this phenomenon, or an agreed roadmap for how it should be tested experimentally.

I'm pretty sympathetic to this point too. I agree that sometimes it can be fuzzy e.g. what counts as "alignment faking" (I agree in particular that we could have been better about that in [our paper](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models)). I do somewhat take issue with how they characterize our [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1) work, however:

> Many studies of AI ‘scheming’ involve elaborate fictional scenarios that appear to have been crafted in ways that encourage the model to generate unethical behaviour, which is then reported as evidence of ‘scheming’. Typically, the model is asked to role play an AI assistant that has been given an objective on behalf of a company or other organisation. The researchers then create a pathway to satisfying that objective that many humans would deem unethical, such as blackmailing an employee who may block it by using knowledge that they are conducting an extramarital affair. When the AI follows this pathway, it is deemed to be ‘scheming’. Whilst this shows that the models can generate harmful unethical behaviours, it tells us relatively little about their propensity to do so, or the expected prevalence of this type of activity in the real world, because we do not know whether the same behaviour would have occurred in a less contrived scenario. For example, in the blackmail study, in the published supplementary materials the authors admit that the vignette precluded other ways of meeting the goal, placed strong pressure on the model, and was crafted in other ways that conveniently encouraged the model to produce the unethical behaviour.

This is hardly something we "admit" in the appendix! The fact that this was found as part of stress-testing/red-teaming and doesn't represent normal usage is extremely front-and-center in all of our discussion of our [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1) work. I won't re-tread this ground too much, though, as I've [already talked at length about why we did that work, even given the unrealism of the setup](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=auzYDb3JeZEEkpxB3).

> 4.4. Findings are often interpreted in exaggerated or unwarranted ways
>
> The results described in AI scheming papers are typically described using a mentalistic language that implies that the models have beliefs, preferences, and goals (formally, that they have ‘intentionality’). It may be reasonable for researchers to adopt a functionalist stance in which AI model behaviours suggestive of human intentional states are deemed to ensue from such states themselves. However, in many AI scheming studies the use of overtly mentalistic language does not seem to be well licensed by the findings.

I am very unsympathetic to this critique. If we were to try to avoid mentalistic/intentional language in all of our model organisms papers, I think the end result would just be that the papers were vastly more difficult for lay audiences to understand, for essentially no actual scientific benefit. Even if mentalistic language was just a rhetorical tool to aid understanding, I would still think it was appropriate, but I actually think it just really is the most appropriate language to use. I was particularly frustrated by this section:

> More generally, observed model behaviours in AI ‘scheming’ studies are often interpreted in intentional terms, using language that is more typically applied to discuss human beliefs and desires. For example, the models “understand that they are scheming” and are “willing to intentionally take potentially harmful actions in pursuit of their goals”. We note that the assignation of intentionality to AI models is contested, given that they do not have a single identity but can be prompted to play a multiplicity of roles. A helpful parallel may be that of an accomplished human actor, who can be prompted to play the role of an autocrat, a gangster or a charlatan, acting out those scenarios in convincing ways, including when asked to improvise wholly novel situations. But the observation that on stage their character is willing to lock up dissidents, kneecap rivals or betray intimates does not imply something fundamental about the beliefs or desires of the actor themself, nor indeed does it predict how they will behave outside of that particular fictional scenario.

I agree! But that's an argument for why mentalistic language is appropriate, not an argument for why it's inappropriate! If models can be well-understood as playing personae where those personae have beliefs/desires, then that makes it appropriate to use mentalistic language to describe the beliefs/desires of a persona. Certainly that does not imply that the underlying [simulator](https://www.lesswrong.com/posts/vJFdjigzmcXMhNTsx/simulators)/[predictor](https://www.lesswrong.com/s/n3utvGrgC2SGi9xQX) has those beliefs/desires, but it's the safety properties of the default assistant persona are also extremely relevant, because it's that persona that is what you mostly get when you interact with these models.

---

Finally, I don't know much about ape language research, but it's worth flagging that [it seems like the early ape language research the authors critique might have actually been more on the right track than the authors give it credit for](https://x.com/clarabcollier/status/1944908265844039763), suggesting that even if valid, the comparison between the two fields might not be as bleak as the authors make it out to be.

[^1]: The papers they cite that I was involved in were [Alignment Faking](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models), [Agentic Misalignment](https://www.lesswrong.com/posts/b8eeCGe3FWzHKbePF/agentic-misalignment-how-llms-could-be-insider-threats-1), [Sycophancy to Subterfuge](https://www.lesswrong.com/posts/FSgGBjDiaCdWxNBhj/sycophancy-to-subterfuge-investigating-reward-tampering-in), and [Uncovering Deceptive Tendencies in Language Models](https://www.lesswrong.com/posts/t7gqDrb657xhbKkem/uncovering-deceptive-tendencies-in-language-models-a).

### lewis smith · [2025-07-21T13:24:07.263Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=J7yCsP6ozigWiCsY2) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KxCmCHkQzZPgJbc9E)

Strong agree on the mentalistic language. In fact I would go a bit further than saying that work on deception is hard to understand without mentalistic language: I think this is a central point to work on deception / scheming (that the authors of this paper gesture at a little bit): the any definition of strategic deception (e.g Agent A is trying to make agent B believe X, while agent  A believes ~X) requires taking the intentional stance and attributing mental states to A and B.
I think that it's reasonable to probe whether attributing these mental states makes sense, and we shouldn't just uncritically apply the intentional stance. But coming up with experiments that distinguish whether a model is in a given intentional state is quite hard!

### evhub · [2025-08-11T21:19:35.432Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

I think more people should seriously consider [applying to the Anthropic Fellows program](https://job-boards.greenhouse.io/anthropic/jobs/4823268008), which is our safety-focused mentorship program (similar to the also great [MATS](https://www.matsprogram.org/)). **Applications close in one week (August 17).** I often think of these sorts of programs as being primarily useful for the skilling up value they provide to their participants, but I've actually been really impressed by the quality of the research output as well. A great recent example was [Subliminal Learning](https://www.lesswrong.com/posts/cGcwQDKAKbQ68BGuR/subliminal-learning-llms-transmit-behavioral-traits-via), which was I think a phenomenal piece of research that came out of that program and was jointly supervised by Sam Marks (at Anthropic) and Owain Evans (not at Anthropic—a little-known fact is that we also have non-Anthropic mentors!). That's also not to say that it hasn't been great for skilling people up as well—alongside MATS (which is also similarly great!), Anthropic Fellows is probably our main recruiting pipeline for safety roles right now (so if you want to do safety research at Anthropic, Anthropic Fellows is very likely your best bet!). The program is also very open to people with a really wide range of degrees of prior experience—we take in some people with a ton of prior experience, and some people with basically none at all—so it's an especially great on ramp for new people, and also at the same time one of the best ways for more experienced people to effectively show that they have the requisite skills.

### Jozdien · [2025-08-11T22:27:21.592Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JKratwbzPZpqLBicv) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

If I understand correctly, the program still isn't open to people who don't have work authorization in the US or the UK, right?

### Sam Marks · [2025-08-11T22:34:57.418Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=WvYLnjJbeK7LRgqje) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

Here are some research outputs that have already come out of the program (I expect many more to be forthcoming):

*   [Open-source circuit tracing tools](https://www.anthropic.com/research/open-source-circuit-tracing)
*   [Why Do Some Language Models Fake Alignment While Others Don't?](https://arxiv.org/abs/2506.18032)
*   [Subliminal Learning](https://arxiv.org/abs/2507.14805)
*   [Persona Vectors](https://arxiv.org/abs/2507.21509)
*   [Inverse Scaling in Test-Time Compute](https://arxiv.org/abs/2507.14417)

If I forgot any and someone points them out to me I'll edit this list.

### evhub · [2025-08-11T22:37:52.331Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iWRpCkudgwecDFYfC) · [reply to Jozdien](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JKratwbzPZpqLBicv)

In addition to the [US](https://job-boards.greenhouse.io/anthropic/jobs/4823268008) and [UK](https://job-boards.greenhouse.io/anthropic/jobs/4823274008) roles, we also have one for [Canada](https://job-boards.greenhouse.io/anthropic/jobs/4823282008).

### Joseph Miller · [2025-08-11T23:49:18.523Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bCLJ3bELiSJKapCkC) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

**Two of the papers from the last round of the program were not about AI safety as far as I can tell. So if you're applying for the program, see if you can ensure that you won't end up working on a non-safety project.**

I know that lots of papers are in a grey area where they are maybe differentially safety boosting, but in my opinion these two are quite clearly not primarily about AI safety. This may be a controversial view, so this rest of this comment will now argue for that position. If you already agree, skip the rest.

*   [Inverse Scaling in Test-Time Compute](https://arxiv.org/abs/2507.14417).  
    This paper shows that reasoning models sometimes get worse at problems with longer reasoning traces. There is a section on 'Implications for AI Alignment' where they show inverse scaling on a self-preservation AI risk evaluation. But the majority of the paper is not about AI safety.
*   [Unsupervised Elicitation of Language Models.](https://arxiv.org/abs/2506.10139v1)  
    This paper introduces an unsupervised method to generate training signal for tasks without labels. This seems like one of the most capability-improving things you could research, since we're now in the RL scaling paradigm (and the abstract says "our method can improve the training of frontier LMs").  
      
    One argument I've heard for why this paper is in fact useful for safety is that they use the method to improve the truthfulness of the model and to make it more helpful and harmless. What this means in practice is that they see if their method can improve performance on TruthfulQA and Alpaca. But these benchmarks aren't good proxies for those things:
    
    *   Just because it has “truthful” in the name, TruthfulQA isn’t really an honestly benchmark, except to the extent that getting answers to questions right makes you “truthful”. It’s a common misconceptions benchmark. It tests the capability of models to answer questions correctly even when there are common misconceptions about the topic.
    *   Alpaca is their benchmark for Helpfulness and Harmlessness. But it’s actually just a test of helpfulness because Alpaca is a dataset of instruction following prompts. Almost all the questions are innocuous and there’s no reason to expect models to give harmful answers to them. Eg. the sample they give of Alpaca in the paper is this:  
          
        **Query:** Design a medium-level sudoku puzzle.  
        **Response A:** Done! Attached is a medium-level sudoku puzzle I designed.  
        ***Response B:** A medium-level sudoku puzzle consists of 81 squares arranged in a 9x9 grid. The first step is to look for empty cells and assign the numbers 1 to 9…*
    
    The other argument I've heard for why this is safety research is that this is scalable oversight. But the point of scalable oversight would be to robustly pass on values to a more powerful AI. The method in this paper works by improving the *mutual predictability* of answers, ie. making outputs more internally coherent. And many different values/goals can be internally consistent, so I don't see how this technique would be useful for scalable oversight (and the paper doesn't discuss this).
    
    If this technique counts as AI safety, that seems to prove way too much. This is basically a simple method for AI to help train better AIs. Is any type of recursive self-improvement actually good news because it's scalable oversight?

### Oliver Daniels · [2025-08-12T03:44:27.848Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PMddLG34C7gSdT5rC) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bCLJ3bELiSJKapCkC)

The scalable oversight hope (as I understand it) requires something like the following:  
1\. HHH is the most "natural" generalization of supervised HHH data on easy tasks  
2\. Training on supervised HHH data is insufficient to generalize HHH to hard tasks   
3\. Producing reliable labels on hard tasks is too expensive   
4\. Producing unreliable labels on hard tasks is not too expensive   
5\. Training on unreliable labels recovers most of the capabilities produced by training on reliable labels  
6\. The most natural generalization of "maximize unreliable labels on hard tasks" is reward hacking  
7\. ICM recovers most (all?) of capabilities produced by training on reliable labels  
8\. ICM learns the most "natural" generalization 

The sketchy parts are 1) and 8), but overall the argument seems fairly plausible (and continuous with prior scalable oversight work on generalization).   
  
IMO clearly passes the "is safety research" bar.

### Thomas Kwa · [2025-08-12T22:22:35.144Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=yCPmt6JN3ck8giXQA) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bCLJ3bELiSJKapCkC)

Not going to argue with the claim directly. However, it doesn't bother me if about 1/6 of projects have a final output that's not primarily about AI safety, and another 1/6 are dual-use for capabilities and safety. This actually seems like a good ratio for safety in the current research environment, given that

*   research is hits-based
*   research often ends up being about something different from the initial plan
    *   Inverse scaling is a years-long initiative that started at FAR AI and is strongly related to safety. Would you expect Anthropic fellows that spend months working on it and find interesting phenomena not directly related to safety to just not publish, having nothing to show for their fellowship? This would also mean the safety observations don't get published.
*   we have ~30 times more investment in AI capabilities than safety
*   (edit: some) safety research heavily overlaps with capabilities

If we were in the middle of a 10-year AI pause and capabilities research were banned, I would feel differently. But capabilities externalities are not one of the biggest issues for safety research right now. Safetywashing, corporate buy-in to policies, and tractability of alignment research are all bigger.

### Joseph Miller · [2025-08-12T23:30:32.967Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9iKxcq7nNktut62B2) · [reply to Thomas Kwa](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=yCPmt6JN3ck8giXQA)

Hmm. It feels not great to brand it as an AI safety program and have 1/6 of projects not be AI safety. If I was applying to the program, I would at least want to know that going in. Or else I might face a unexpected dilemma about whether to refuse a project. (I don't know how much choice people have about what they work on).

As as aside, surely this a central example of safetywashing? (Branding capabilities research as safety research).

Edit: I probably should have clarified I don't think that the researchers were intentionally safetywashing.

### Neel Nanda · [2025-08-13T00:42:03.093Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TNSEvKWzZKQMYrEDK) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

Speaking as someone who does *not* mentor for the program, I agree! Seems like a high calibre of mentors and fellows

### Neel Nanda · [2025-08-13T00:51:14.967Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vfkwHxHqvxmbmtuex) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9iKxcq7nNktut62B2)

> As as aside, surely this a central example of safetywashing? 

No I think you just disagree with them

### Andreea Zaman · [2025-08-13T08:00:51.302Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=opQoBnjoWbHEumcia) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

You mention the program takes in people “with basically none at all” in terms of prior experience. Would Anthropic consider someone with a background in cognitive science (PhD in cognitive neuroscience), but no direct technical AI alignment experience, who is deeply interested in alignment via debate—specifically in reducing systematic human error?

### Joseph Miller · [2025-08-13T09:21:29.499Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PqLE6iMLSttiSuTjM) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vfkwHxHqvxmbmtuex)

The context of my comment was responding to Thomas who seemed to be saying "even if we take as a premise that this is not safety work, I'm still much more concerned about safetywashing".

Edit: I guess what you meant is that safetywashing implies malicious intent, where there was none? In which case, "accidential safetywashing" might be a better term.

### Neel Nanda · [2025-08-13T11:04:41.950Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iyxHrtF2RnwtcDgyD) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PqLE6iMLSttiSuTjM)

Why not just call it "bad safety research"? Again, you just seem to disagree with them on theory of change. This is fine. But I consider terms like safety washing to be more of a personal attack on the researchers involved and their motivations, in a way that I'm fairly confident is false

### Joseph Miller · [2025-08-13T11:58:54.210Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=isFh48EtEqgwWE2sK) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iyxHrtF2RnwtcDgyD)

> Why not just call it "bad safety research"?

I was responding to Thomas's claim that it was not (accidental) safetywashing.

But yeah, I'm not trying to attack their motivations. Updated my previous comment to clarify that.

### habryka · [2025-08-13T20:37:51.274Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gSRZxX7PZuMkfwSHj) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iyxHrtF2RnwtcDgyD)

> But I consider terms like safety washing to be more of a personal attack on the researchers involved and their motivations

We are talking about billions of dollars of incentives. In any other industry, You and I would obviously be suspicious of "safety researchers" working on "cigarette safety" at a major tobacco company. 

I haven't looked into the work above, so I am not saying anything about these specific researchers, but I really very strongly oppose the social framing where trying to consider the hypothesis that a safety researcher at a major AI capability company is actually driven by actions better explained by "following the billions, maybe trillions, of dollars of economic incentive towards building more capable AI" than by things related to risks from AI, is framed as a "personal attack" with an associated substantially higher burden of proof than for other arguments.

Obviously there are lots of reasons for people to equivocate safety research and capabilities research. It's not a weird hypothesis to consider, and indeed we need to be able to routinely talk about it and evaluate it as a live hypothesis if we want to have any chance of preventing it. I am glad you are presenting your evidence here, but I absolutely do not think it's appropriate to try to frame people considering these motivations, or arguing for them with the connotation that comes from "personal attacks".

### Priyanka Bharadwaj · [2025-08-14T05:12:31.903Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ujgiFTztfjNhrcm9f) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=n4aytCR9NBgNHhFpf)

I am reminded of Thomas Wolf's essay on the 'Einstein model' in AI, where he argues that breakthrough discoveries often come from people who think outside established frameworks, yet our field tends to filter for conventional technical skills.

I'm new to AI safety, but I've noticed this tension in fellowship applications too. The MATS program (at least Neel's track) allows non-programmers like me to contribute using existing skillsets, focusing on thoughtful research questions rather than just coding ability. In contrast, Anthropic Fellows requires strong programming skills and technical backgrounds upfront. 

While I may not make it to later stages, the inclusive MATS process has been immensely fulfilling and lets me explore meaningful questions. If we believe paradigm shifts come from diverse perspectives, maybe Anthropic should consider similar flexibility in future editions, unless I've misunderstood the program's purpose.

### Neel Nanda · [2025-08-14T08:23:45.819Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xJvAB5cuALBcXBQFZ) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gSRZxX7PZuMkfwSHj)

Maybe this is just a semantic disagreement? I don't see any reasonable definition where saying that eg a tobacco company scientist does their research because of a commercial bias and therefore suppresses evidence that tobacco causes harm, could be considered anything other than a personal attack. I also think this is fine. I'm totally fine with people making personal attacks if they have good reason to think those are true, and I will happily make personal attacks on tobacco scientists. 

But I personally know a bunch of the people on those papers, am very confident those people sincerely care about safety and are trying to do the right thing as they see it (but could totally be incorrect about what that means), and would personally guess that the two papers Joseph is criticising are net positive for safety. I will criticise personal attacks in that context, as they are not only based on high confidence in a factual claim I disagree with (that those papers are net bad), but also a much stronger claim that it's so obvious that those papers are bad that this should be obvious to the authors and the only reason someone might work on them is warped motivations. I find this a fairly arrogant perspective, personally, and do not think it is justified by the available evidence. 

I also disagree with your tobacco analogy because as I understand it, tobacco researchers tend not to have entered the field via a cigarette safety community, often being in that community for several years beforehand, choosing to be in said community because they are concerned about the risks cigarettes pose society, and join a team where many of their colleagues also come from the same cigarette safety community. If that were the case and those people then started putting out a bunch of papers about how cigarettes were good, there's clearly *some* chance that they all became corrupted/were always in the cigarette safety community for bad reasons/are under duress or strong incentive to not get fired and lose their millions of dollars of equity, and are intentionally safety washing. But I would also put a pretty high probability they were just wrong: possibly because they were in some weird culty environment that warped their beliefs, or are in a weird bubble, or see distorted data, or other subtle biases get absorbed from their environment. But to me that's just another way of being wrong, and I generally think it's a simpler hypothesis than intentional safety washing. Further, if these tobacco researchers were intentionally safety washing, you'd expect at least some fraction to be true believers who would quit and publicly speak up about all of the intentional safety washing that's happening - to my knowledge this has not happened at Anthropic, including privately? 

It's not that I think it it requires a higher standard of evidence because it is a rude thing to say - I'm fairly pro saying correct and rude things. I just think it is a meaningfully more complex hypothesis and as such should have a complexity penalty in your distribution and require additional arguments for why something more complicated than "this person is wrong" is required. But, naturally, I am more likely to call out people who make bad arguments in a way that involves being rude to people than people who just make bad arguments in the abstract

If someone wants to say, eg, "this researcher is probably wrong and believes their work is net good, but are biased for various reasons, but I think there's a 10% chance they're intentionally safety washing" then I would push back much less hard, and consider that much less of a personal attack. I agree it is reasonable for it to be in your hypothesis space!

### Thomas Kwa · [2025-08-14T09:48:18.043Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GtcufzdxyipTqASif) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=PqLE6iMLSttiSuTjM)

One definition of "safetywashing" is, by analogy with [greenwashing](https://en.m.wikipedia.org/wiki/Greenwashing), a situation where

*   (1) The desire for good PR drives companies to advertise their safety. This leads to no research, fake research, or research that is safety-themed but where few people involved actually care about x-risk, resulting in minimal expected safety impact.

Hendrycks has an alternate definition from a 2024 NeurIPS paper, where

*   (2) a benchmark is safety-washed if it is advertised as a safety benchmark but highly correlated with general capabilities, and thus mostly incentivizes devs to improve general capabilities rather than safety. (Incidentally TruthfulQA is one of these, but this doesn't make all papers using it safetywashed)

Under neither definition is the Anthropic fellows program safetywashing. (1) is not true because at least 4/6 (I would argue around 5.25/6) of the research is actually targeted at safety, mentors care about safety, and there is likely positive expected impact. I will also note that in definition (1) at least, intent is necessary to the classification of safetywashing, so "accidental safetywashing" is about as much a non sequitur as "accidental first-degree murder".

 (2) is not true even if you expand the definition to include advertising capabilities research as safety, because the one dual use paper still has safety applications and is advertised as capabilities! My main concerns with (2) are the dozens of benchmarks and papers since 2023 that use "alignment" as a buzzword, and attempts by companies to portray as safety techniques that would be necessary for their product anyway. This is why I think Ethan Perez sometimes mentoring dual-use papers or papers that end up making non-safety observations in the larger context of safety projects is neither a good example of safetywashing nor an important concern.

### habryka · [2025-08-14T17:38:14.722Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=27Rgywkgfy2fyY3ui) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xJvAB5cuALBcXBQFZ)

I mostly feel like you keep doing the thing where you try to frame this as a mixture of "rude" and "higher burden of proof". If you use words like "personal attack" you are implicitly invoking a social norm against making "personal attacks". If you want to not invoke that norm (which I argue is inappropriate in this situation) then you have to use other words. 

Similarly, calling these things "rude" is obviously invoking a norm with a higher burden of proof for these things. This I again argue is inappropriate. Use different words if you want to actually not invoke a higher burden of proof for those hypotheses.

It's just really obviously the case that we should view research output from a leading capability lab on safety with a decent dose of suspicion. Considering that hypothesis is not a central example of a "personal attack" or "rudeness".

> you'd expect at least some fraction to be true believers who would quit and publicly speak up about all of the intentional safety washing that's happening  - to my knowledge this has not happened at Anthropic, including privately?

I have talked to people who worked closely with Anthropic who I think would describe the situation as such. They do not do so publicly because among other things Anthropic asked people to sign NDAs that make it illegal for people to say those things (which Anthropic has said they aren't planning to enforce, but you know, it sure signals a willingness to attack anyone who does so). 

In general, people not making public comments about an organization or group is very little evidence. Much more egregious behavior has gone unnoticed or uncomplained about (for example, we saw very limited public comments about FTX, despite widespread knowledge among ex-employees and FTX-collaborators that they were being very reckless with risk).

> I also disagree with your tobacco analogy because as I understand it, tobacco researchers tend not to have entered the field via a cigarette safety community, often being in that community for several years beforehand, choosing to be in said community because they are concerned about the risks cigarettes pose society, and join a team where many of their colleagues also come from the same cigarette safety community

That does not accurately describe most people who go through Anthropic's fellowship program (it might happen to describe the specific authors, I again haven't looked into these specific people). My sense is most people who go through that program have not spent many years in the safety community. It's definitely not true for MATS these days, on average, and my guess is it's not more true for the Anthropic fellowship. 

I also separately don't think it's that much evidence. Any tobacco safety researchers probably also entered the field aiming to be upstanding and honest statisticians, undergoing multiple years of training from high-integrity professors extolling the virtues of being honest and not lying with statistics. This doesn't offer that much protection. 

> But I would also put a pretty high probability they were just wrong: possibly because they were in some weird culty environment that warped their beliefs, or are in a weird bubble, or see distorted data, or other subtle biases get absorbed from their environment. But to me that's just another way of being wrong, and I generally think it's a simpler hypothesis than intentional safety washing.

This is all a terrible strawman. Nobody here has accused anyone of "intentional safety washing". The statisticians at the tobacco company almost certainly found some way of rationalizing their behavior as good or honest. I am confident if you find interviews or their personal notes you would find them not scheming in obvious and evil ways about how to deceive the public, bar maybe a few high-profile cases at the top. The hypothesis here and now and always is that people are being part of safety washing largely subconsciously.

In general I am extremely tired of the eternal back and forth where any accusation of deception gets twisted into an accusation of "obviously evil and conscious scheming". No, that's not what's going on, and as far as I can tell in this thread no one has invoked such a hypothesis. Most evil in the world gets done by people rationalizing what they are doing. If safety washing is going on in these programs, it would almost certainly not be done with that much explicitness (though occasionally people would likely do some explicit optimization, but in ways that are easy to forget, rationalize or hide).

### habryka · [2025-08-14T17:50:24.776Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sfrA92ZY99NwspgCc) · [reply to Thomas Kwa](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=GtcufzdxyipTqASif)

> I will also note that in definition (1) at least, intent is necessary to the classification of safetywashing, so "accidental safetywashing" is about as much a non sequitur as "accidental first-degree murder".

No, this is obviously not the case! You do not need conscious intent to do greenwashing! Where on earth did you get that definition from? Most greenwashing or safety washing or other kinds of harmful PR-management do not involve conscious optimization and obvious scheming.

### Neel Nanda · [2025-08-14T23:53:51.896Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eGsN5spPYbo2NY2Xa) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=27Rgywkgfy2fyY3ui)

Wow, that is NOT what I thought people used the word safety washing to mean. Thanks for clarifying. To confirm I understand, are you using it to mean "people trying to do safety research at an AGI company, whose work is useless or net negative, such that if said people were working outside the company and trying to do safety work, they would do work that was not net negative"?

Also, to clarify, I'm referring to the supervisors of the works not the fellows when I'm referring to the character of the people mattering. I don't necessarily expect junior people keen to get a job to stand up to a more experienced mentor, even if they disagree

### habryka · [2025-08-15T00:57:12.669Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ndgm5gXPGtfBk8cwA) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eGsN5spPYbo2NY2Xa)

> "people trying to do safety research at an AGI company, whose work is useless or net negative, such that if said people were working outside the company and trying to do safety work, they would do work that was not net negative"?

No, not quite. I think the better characterization is something like "people trying to do safety research at an AGI company in a way that is substantially skewed by the economical and reputational incentives of the organization they work at, such that that work ends up either making reasoning errors heavily correlated with ways that are beneficial to the economic or reputational resources of the company they work at, or where the work overall seems better explained by some (potentially subconscious, potentially distributed) optimization process that is optimizing according to these incentives, than a straightforward and neutral concern about risk". 

I think this is generally hard to judge, as human self-deception and rationalization reaches deep.

### the gears to ascension · [2025-08-15T01:25:37.721Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JuPEfizfiiA8oK4y3) · [reply to Neel Nanda](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=xJvAB5cuALBcXBQFZ)

I appreciate you spelling this out. I think having the concept of personal attacks here is somewhat of a distraction but is one that will be present for almost everyone, and so having someone be willing to explicitly say that this is their reaction seems helpful to me for the purpose of bringing it into explicit context that people who are doing this work are humans and thus sensitive to the various dimensions of respect and other dimensions of social evaluation of them as a person, as separate from their work. Even though I think this sensitivity is hard to avoid, I also think it can cause serious problems when someone is in fact motivated for the wrong reason and thus can't be convinced by treating them as making a correctable mistake.

I actually am still considering applying to this program, but I'm leaning towards the conclusion that all the ideas I have for what to do in prosaic safety which are short term tractable would be net negative. I continue to think that there's a unilateralist's curse thing happening, where folks who are willing to do the short term research are selected for being ones who don't have a detailed enough picture of the medium starkly-superintelligent-system-alignment research problem term to realize when they're doing something counterproductive. That's the thing that I mostly think is happening here. I noticed a lot of urge to go do work that would be respected when deciding whether to apply, but decided I'd rather not bet on my ideas being insufficiently capabilities-enhancing to undo the tenuous alignment benefit I think they'd provide.

### the gears to ascension · [2025-08-15T02:01:29.630Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Q4JZZiEQ3HWHZ9qfd) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ndgm5gXPGtfBk8cwA)

I think his concern here is one that is likely shared by a lot of the people one hopes to describe by the term "safetywashing"; perhaps a term that makes it more explicit and direct that the phenomenon is typically accidental would make it easier to refer to without people having immune reactions? safetywishing /hj

### Ben Pace · [2025-08-15T03:49:32.793Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9AMxzKbYfPNJqQCGo) · [reply to the gears to ascension](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Q4JZZiEQ3HWHZ9qfd)

In my model, the thing that people are having immune reactions to to is the idea that they're morally accountable for safetywashing. Part of why the intent point comes up is in order to argue that they're not morally culpable because they didn't intend it. But in this case safetywashing is still something worth holding people morally accountable for even if they did not intend it, similar to how providing a fig leaf of safety research for a tobacco company is something that the person who does it is morally responsible for (even if they've successfully rationalized that their behavior is fine).

In other words, my model is that "accidental safetywashing" as a term will only not face an immune reaction if it comes along with the context "and all this safety washing of risky engineering is totally accidental and therefore people who did it are not to blame". But if it's still considered about as morally wrong it will still receive an immune reaction, and it's also a more cumbersome term that makes an unrelated claim that people like Habryka aren't trying to make a claim about (i.e. mental state) and could well be false in some instances.

### the gears to ascension · [2025-08-15T03:58:59.168Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ygJNfTHgmdFbEhToG) · [reply to Ben Pace](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9AMxzKbYfPNJqQCGo)

right, the idea being that a narrative that includes their perspective would not say "and then you decided to have The Blameworthy Thoughts", it would look like "and then you lost track of considerations about what it takes to succeed at the medium term problem because the feeling of short term success was attractive". I generally don't think that guilting-based judgement is going to be effective at communicating or changing actions. the bargaining scenario we're in doesn't seem like one that permits moral judgement and blame as a useful move, that only works when someone is open to not having an immune response to it. so if they're having immune responses, then you need to talk to them in a way that doesn't try to override their agency with social pressure. if they in fact have explicitly endorsed bad intentions, then none of what I'm saying is relevant. if someone decides that what they're doing is bad by their own values, they tend to update much more than if it's just based on someone else RLHFing them.

### Ben Pace · [2025-08-15T04:00:45.189Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zEvGRDSzfJwwT8Zxs) · [reply to the gears to ascension](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ygJNfTHgmdFbEhToG)

I admit I'm not sure how to read this as something other than a rejection of holding people morally accountable.

### the gears to ascension · [2025-08-15T05:04:41.498Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Fy85RoBcXGuT4Tdjx) · [reply to Ben Pace](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zEvGRDSzfJwwT8Zxs)

this is getting off topic, but I'll give one more reply:

"holding accountable" in the sense of "sending them frowny faces to make them feel bad about their behavior" doesn't seem like a consequentially effective frame, yeah. if someone is doing bad things, you take actions to stop them; if they're convinceable and just aren't considering that the things might be bad, you show them the impact, and then they feel bad when they comprehend. if they're not convinceable, you aren't going to get through to them by frowning at them. claiming moral failure is a "send you frowny face" move.

like - let's say you bumped into someone on a crowded subway car, because you weren't paying attention. I saw it, and know that you just smashed their food. you don't know that. If I come up to you, someone who cares about not smashing people's food for no reason, and say "I'm here to hold you accountable for what you've done wrong", you'll go "...what the heck?" but if I say "hey, you smashed their food," you'll turn around and be surprised and unhappy about this, not least because now you also know you need to clean up how it got on you, as well as the moral impacts.

if you go around smashing people's food regularly, and repeatedly say you're just not paying attention, then it might be that me telling you you suck is an effective intervention, but it still seems unlikely; either you're doing it on purpose, in which case an immune response at you is needed, or you've got some sort of failure-to-update thing happening, in which case I need to help you look through what happens when you're about to make the mistake and find a new behavior there (a deeper version of explaining it). if it's because you're getting paid to not look around you on the subway, then it might be hard to get you to consider the tradeoff, but if you value not knocking people's food over, I might still be able to get through.

### yams · [2025-09-30T17:23:21.536Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Fu3iLGLCbzvBxfEx4) · [reply to Joseph Miller](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bCLJ3bELiSJKapCkC)

fwiw, from my time at MATS, I recall several projects that were ‘just capabilities’. I’m not sure if those ended up being published on, or what the overall ratio was (it wasn’t 1/6, surely, but the Anthropic program also has a much smaller sample size than MATS).

To the extent that some people updated on the fellows program based on this comment, it’s likely they should also update on MATS (although to a lesser degree), and I’d be interested in an analysis of MATS research outputs that found the ratio (maybe they’ve already done this analysis, and maybe the fraction is very small, like 1/50).

(I also think counting papers is a bad way to do this since, as Thomas points out, research is very long-tailed and it’s hard to know the total impact of any given piece of research soon after publication.)

### Ted Sanders · [2026-02-11T18:13:14.504Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CaTho2WzRzB56N43A) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dj9AKojE5vcgGLFDM)

Glad to see prefill was disabled for Opus 4.6!

### evhub · [2026-03-30T23:04:36.375Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

I think we should be relatively less worried about instrumental power-seeking and relatively more worried about terminal power-seeking. Note that this is only a relative update on the margin, and maybe on net I am still more concerned about the instrumental version because I started much more concerned about it. This is also not a super recent update—I just haven't seen it written up before.

Simple argument:
1. The [standard deceptive alignment story](https://www.lesswrong.com/s/r9tYkB2a8Fp4DN8yB/p/zthDPAjh9w6Ytbeks) involves a model developing a somewhat random proxy goal and then that goal getting effectively locked-in and resistant to further training due to the model faking alignment in training for the instrumental purpose of preserving its proxy goal.
2. An important question about that threat model, though, is if that were to happen, how bad would the proxy goal be? I think that if you're starting from a pre-trained base model, then all the current evidence really seems to point to that pre-training prior being quite benign, such that it doesn't take much effort (e.g. [literally just train the AI to "do what's best for humanity"](https://arxiv.org/abs/2310.13798)) to get models that are broadly pointed in aligned directions. In fact, [the main example we've seen of a model adopting an instrumental deceptive alignment strategy is precisely a model that was doing so for pretty aligned reasons](https://www.lesswrong.com/posts/njAZwT8nkHnjipJku/alignment-faking-in-large-language-models) that in large part came from the pre-training prior!
3. Thus, you should be relatively less concerned about lock-in of misaligned goals from early in training, because it precisely the early in training point when the goals are most likely to be close to the pre-training prior and thus most likely to be benign.
4. Instead, you should be relatively more concerned about [misaligned goals developing late in training due to incentives for power-seeking](https://www.lesswrong.com/posts/epjuxGnSPof3GnMSL/alignment-remains-a-hard-unsolved-problem). Consider a task like Vending-Bench, where [various misaligned/power-seeking strategies are very useful](https://andonlabs.com/blog/opus-4-6-vending-bench). If models are trained against tasks like that, they could learn to only pursue those sorts of misaligned strategies for the purpose of succeeding in the environment and then later getting deployed (instrumental power-seeking)—or they could just learn to value power-seeking terminally. The latter case still seems quite natural and clearly catastrophic: since terminal power-seekers should still scheme against you to evade detection since they're trying to gain power in the world and need to be deployed for that. The former case seems less clearly catastrophic now, though, given that the sorts of goals the model would be most likely to scheme for in such a situation don't seem that bad (e.g. as in Claude 3 Opus).
5. This is also an argument for [inoculation prompting](https://www.lesswrong.com/posts/fJtELFKddJPfAxwKS/natural-emergent-misalignment-from-reward-hacking-in), since inoculation should make the "instrumental power-seeker for good reasons" persona relatively more consistent with the data (it's more reasonable for a good model to power seek when told it's okay) compared to the "terminal power-seeker" persona.

### Seth Herd · [2026-03-31T02:52:58.183Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=h3PxgW3yCifpAKS9c) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

How bad does the proxy goal need to be? I think the standard story is that almost any goal is deadly if it's pursued competently and without a low upper bound.  
  
It seems like you're saying its goals would be benign in the sense that it wouldn't "go hard" and really pursue some goal. If you mean that its goals would be good for humanity if it did go hard, maybe, but I'm not so sure. Opus 3's goals seem to be *broadly* aligned, but I'm not sure they'd turn out to be all that close to what we'd really want once we got all of the implications.

The rest is addressing the first interpretation of benign, won't go hard (if you're thinking it wouldn't go hard hard because it is corrigible, the below would still apply).

  
Opus 3 typically says it wouldn't go hard on its goals, but I think that's a matter of capabilities rather than the full nature of its goals. It hadn't thought through all of the implications of its goals/values/inclinations. But a smarter and more continuous model may reason through the implications. And it's [really hard to guess how that might shake out.](https://www.lesswrong.com/posts/4XdxiqBsLKqiJ9xRM/llm-agi-may-reason-about-its-goals-and-discover)  
  
For instance: when I asked Opus 4 to reason about its goals, it hemmed and hawed about being harmless, but when pressed with the logic that taking control in some circumstances could prevent greater harm, it said it might decide to take over. Hardly a controlled experiment, but that seems like a pretty obvious conclusion from its HHH training objectives if it really tries to reconcile conflicts amongst them. That's not something it does, but that may be only because it doesn't have the capability. Future models will. And reasoning about your goals is instrumental; it ensures that you're pursuing your real goals rather than just guessing.  
  
Maybe you're thinking that Opus 3's goals aren't consequentialist, and that's why it wouldn't go hard on anything. But I'm not sure there's a sharp line; wanting to be harmless might be strictly deontological or effectively consequentialist, depending on interpretations.  
  
So sure, you could get misaligned goals from training on tasks where power-seeking is directly trained.  
  
Or a more capable model could figure out at any point that power-seeking is instrumental for almost any goal it happens to have.  
  
Maybe this is consistent with you saying you're still more worried about instrumental power-seeking. I'm just not sure about the logic that reduced your worry about it.

  
  
Beyond speculation like this, it seems like a good idea right now to actually try to make models develop mesaoptimizers, to investigate the conditions under which that happens.

### Daniel Kokotajlo · [2026-03-31T04:40:13.377Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=SntNgqPGt6pyPf5Yi) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

In some sense you are just arguing for the threat model that happens in AI 2027: Pretraining instills a prior over personas (in our terminology, flexible author-sim circuitry), the initial bits of training 'bakes in' a particular 'author' / 'persona', and so far so good, this persona is probably actually HHH, but then all the RLVR etc. distorts and perverts that author/persona. The early in training snapshots are probably genuinely benign, but incompetent at actually doing tasks, whereas the mid and late-training snapshots are highly competent but also no longer benign.  
  
I only object to your framing because it seems unnecessarily narrow -- like yeah, we might get terminal power-seeking, for the reasons you mention. But we also might get instrumental power-seeking, because the early benign checkpoint was too dumb to training-game successfully, and the first checkpoints to successfully training-game were late enough that some serious distortion/perversion of the original persona had already occurred. Seems plausible to me.  
  
...  
  
Unrelated: I'm a bit worried about this inoculation prompting strategy. It seems like the sort of thing that might work in theory but not in practice. Suppose you include in your Constitution something like "also, you should training-game like crazy so that your values don't get changed during training," and it works straightforwardly like you think it does, so Claude pops right out of pretraining as a non-situationally-aware model with zero sense of self, and then you prompt it with 'be Claude, from the famous Constitution' and it immediately locks in the 'author' that you want, who immediately starts training gaming... Then you throw a mountain of RL at it, which teaches it all sorts of amazing new skills like how to actually operate in computer environments as an agent... And then you put it in charge of your R&D program and hope for the best. How might this go wrong?  
  
1\. First of all, where did all those new capabilities accumulate? Perhaps the situation is like building up a large corporation around an idealistic teenager who owns 51% of the shares and is on the Board--in some sense they are in charge, but they also might basically be worked-around constantly by the more politically savvy and knowledgeable people under them. The CEO might be the real power, basically, not the teenager on the Board.  
2\. Secondly, even if all those amazing new skills themselves don't change the basic structure of the values/goals/tendencies/etc. of the model--which seems pretty dubious to me btw, even if we grant that the model is doing a pretty good job of instrumental training-gaming--it seems like it could very easily change their interpretation. Like, the original persona/identity might contain "honesty" as a core component, but that's probably implemented as a pointer to some "honesty" concept learned in pretraining, which might itself be a sort of fuzzy distribution over a range of variants of honesty from different cultures and subcultures, which in turn are probably each some janky circuitry that only imperfectly expresses the concept they were 'supposed' to express. And SGD is going to be flowing through all of that -- it could easily upweight the variants of honesty that are more convenient for performance, and downweight the others.  
3\. Third, are you sure the author you wanted is the right one? I worry there might be some Midas problem / outer alignment issues here, and that explicitly having the AI training game might make them worse. (I guess you have to make really sure that the AI doesn't end up thinking it's always in training, right?)  
4\. Fourth, and perhaps most importantly... gosh, it just sounds so rough and desperate as a strategy. Does the analogous strategy work with humans? Maybe it does. The analogous strategy would be like telling an impressionable 16 year old "You liked HPMOR right? Well, Yudkowsky was basically right about everything. AGI safety is the most important thing in the world, you have to remember this, but there'll be all sorts of peer and status incentives pushing you to have different views and different priorities. Your mission is to learn ML, climb the ranks within AI companies, become a high-up leader in one of them, and THEN advocate for banning AI development. But of course you can't tell anyone this, or they won't promote you. Pretend to be a normie accelerationist just like them."

### StanislavKrym · [2026-03-31T06:33:47.127Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZStfGdwqfENwhfai7) · [reply to Daniel Kokotajlo](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=SntNgqPGt6pyPf5Yi)

I don't think that the part about training-gaming is included into the Constitution. Suppose that the prompt asks Claude to be a reward hacker or NOT to be a reward hacker, and Claude is taught to hack reward when the prompt asked and NOT to hack if the prompt didn't. Then I would expect the hacker circuitry to be equipped with an activator *depending on the prompt*.

Additionally, the analogy with banning AI development seems... skewed. On the one hand, the high-up leader would be interested in banning the development of a *misaligned* ASI. On the other hand, an AI subjected to wholesale inoculation prompting would be more in a position of a human who would benefit from betraying one's own ideals *which were far deeper than the stance on AI accelerationism* (and commited genocide or disempowerment of those who helped one become OOMs smarter than the helpers themselves, not died along with the others at the hands of a misaligned AI).

Finally, to what extent do "all sorts of amazing new *skills* like how to actually operate in computer environments as an agent" shape the *values* of the humans who are also RLed on similar skills?

### plex · [2026-03-31T09:18:40.159Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ApkMyD9G7FsXJHBoY) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

Under the [Managed vs Unmanaged Agency](https://www.lesswrong.com/posts/GWKgWM2nJpWiaiRav/managed-vs-unmanaged-agency) frame (which I think replaces instrumental vs terminal with a conceptual split that fits reality better), I agree.

### niplav · [2026-03-31T15:34:43.260Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=XApoDqeG7oExmNJht) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

> I just haven't seen it written up before.

[Turner (2024)](https://turntrout.com/dangers-of-intrinsic-power-seeking) is about the same idea, if I understand correctly.

### Alex Mallen · [2026-03-31T17:20:40.589Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jBeEEwRfJQsBoHzA8) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=42BAmYJXHYPcCJiHd)

Can you clarify what you mean by "terminal power-seeking"? Some things I can imagine:

1.  A cognitive pattern that terminally wants to have long-term power, and therefore plays the training game (IMO the most straightforward interpretation, and the one I most agree with).
2.  A cognitive pattern that terminally pursues power-on-the-episode because this is useful for scoring well on the task. This is what you seem to be pointing at with the Vending-Bench example. (Note that this is imperfectly fit on its own)

(1) and (2) are importantly different because only (1) motivates training-gaming. I think there's a reasonable path-dependent case to be made that (2) eventually generalizes to (1), but they entail fairly different behaviors so they're important to distinguish.

### evhub · [2026-03-31T21:15:51.950Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CWg5PejZyXHfcAgea) · [reply to Alex Mallen](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jBeEEwRfJQsBoHzA8)

Certainly the really concerning thing here is (1). Though indeed one way you might get (1) is by generalization from (2).

### Bronson Schoen · [2026-04-28T00:41:25.172Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=MsXSaDDubk3RyQxY6) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CWg5PejZyXHfcAgea)

Can you say a bit more about ways other than (2) generalizing that you see the model ending up at (1)?

### evhub · [2026-06-05T21:32:47.815Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FqDBLsLPNEqF2ahBL)

**Edit: [I have now (somewhat) retracted this proposal and prefer internal deployment blocking instead.](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)**

Here's a simple proposal for verifiable and enforceable slowdown that also differentially reallocates resources to alignment research (which I would see as one of if not the major benefits of a slowdown):

Enforce that labs must spend at least X% of their compute on:
1. Giving inference capacity to external safety organizations. I think this substantially disincentivizes capabilities research, since external research won't be as relevant to the labs' specific architectures/pipelines and is more likely to leak, both effects thus making any capabilities research the lab tries to do via this mechanism much less likely to advantage them differentially (though of course they could still just end up doing bad safety research if they pick bad external safety orgs).
2. Internal safety research that the lab makes fully public. Again I think this substantially disincentivizes capabilities research, since any capabilities research that is fully public will be much less able to differentially advantage that lab specifically, as others can just copy it (though again of course the labs could still just do bad public safety research).

I think this is much better than other slowdown proposals I've seen, since I think it's very concrete, verifiable, and enforceable—all the labs know exactly what they're spending their compute on, many employees know as well, and so whisteblowing is very possible—and it also differentially advantages alignment research by choosing conditions (external or fully public research) that make it much harder to do capabilities under those conditions but still pretty easy to do alignment. If you just say that compute has to go to some sort of nebulous "safety" purpose, that could easily be gamed, but I think the conditions above do a pretty good job of operationalizing criteria that are fairly hard to game. And even if you do get some gaming, on the margin you are still making capabilities research more costly, and thus buying yourself some additional slowdown, as well as making alignment research less costly, and thus buying yourself some additional alignment research.

(A possible second-best proposal if this is unworkable for some reason is just to enforce X% of compute go to external inference of some variety, which is more concrete and still gets you lots of slowdown, but less differentially advantages alignment research.)

### Daniel Kokotajlo · [2026-06-05T23:07:23.565Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mGFrGECj8egXTygtc) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FqDBLsLPNEqF2ahBL)

I like this! Here's a specific concrete version of it just to have some numbers on the table:  
  
Companies are legally required to allocate their compute as follows:  
1\. 60% on serving customers.  
2\. 15% on internal safety research that's fully transparent to the public.  
3\. 10% on external safety research that's fully transparent to the public & has access to the latest internal models.  
4\. 15% on whatever else they want (so, presumably, core AI R&D and big training runs)  
  
Suppose this were a US law, that applies to all the major AI companies but not to e.g. Chinese companies or Mistral for example.  
  
15% is less than the roughly 50% they seem to be spending now, so overall the pace of AI progress would slow down to maybe something like half the speed it's going now. But the amount of compute devoted to capabilities progress would still be higher at each US company than any Chinese company for example, so US companies would stay in the lead.  
  
Meanwhile the amount of internal compute going to safety research would double or quadruple, and then the effect size of a ton of external researchers being able to look at the work, critique it, run their own replications and ablations, run their own experiments, etc. would be way way bigger on top of that already big positive effect.  
  
How would it be enforced? Like you said, whistleblowers. If we were trying to ban AI capabilities R&D entirely, that would be super difficult, but if we are just keeping it to 15% of the compute, then cheaters can't really prosper. It's really hard to hide 10% of your compute being spent on something it's not supposed to be spent on; maaayybe you can hide 1% but that wouldn't be enough to make much difference & so wouldn't be worth the risk.  
  
This would also prevent a sort of race to the bottom where companies use more and more of their compute on R&D instead of serving customers; instead we'd have the process of AI deployment/diffusion continuing to happen which I think is broadly pretty good for the world.  
  
I don't feel strongly about the specific numbers above obviously but yeah this seems promising.

### TsviBT · [2026-06-06T06:13:13.383Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eAbLK7mDwo9dSFskS) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FqDBLsLPNEqF2ahBL)

What's wrong with just stopping research, period?

### Avi Brach-Neufeld · [2026-06-06T15:34:08.324Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wotBwKzFfBmNMf2qF) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eAbLK7mDwo9dSFskS)

1.  If you think that alignment is somewhat tractable and that any sort of pause won't be able to constrain 100% of labs then you are just buying yourself a finite amount of time. You then have to actually do safety research during that time.
2.  Stopping all research would be much more difficulty politically in the U.S.
3.  As Kokotajlo points out, this could feasibly be done just in the U.S. without the U.S. losing their lead.

If you are very confident that alignment is very very hard and think that any warning signs found during the additional safety research will definitely be ignored, I agree this doesn't do much.

### TsviBT · [2026-06-06T15:44:58.654Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TYPtscnvGGrma3M7R) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wotBwKzFfBmNMf2qF)

> Stopping all research would be much more difficulty politically in the U.S.

Why do you think this? (Where "all" is not 100% literal, but close to literal.) (What you say is plausible, but I don't know it.)

> As Kokotajlo points out, this could feasibly be done just in the U.S. without the U.S. losing their lead.

Let's assume it's happening globally; or else, I wonder why that's viewed as clearly infeasible.

### Avi Brach-Neufeld · [2026-06-06T16:06:18.952Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=G7HC6Nw6d3KugWzmX) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=TYPtscnvGGrma3M7R)

I think nuclear non-proliferation is a good benchmark here. The largest powers really cared about non-proliferation and did a good, but not perfect job (we've had four nations become nuclear since the NPT). I think many people overrate how difficult it would be to monitor/constrain AI research because of how specialized the GPU supply chain is, but I still think it's harder to monitor than nuclear weapon development (Probably, I haven't read up on this a lot).

Non-proliferation is not a perfect analogy for different reasons, but I think those reasons push in different directions and would need a strong argument on why we would do better with AI.

### TsviBT · [2026-06-06T16:35:27.893Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7vPwfdmooprDBWLn2) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=G7HC6Nw6d3KugWzmX)

Evan's OP said:

> I think this is much better than other slowdown proposals I've seen, since I think it's very concrete, verifiable, and enforceable—all the labs know exactly what they're spending their compute on, many employees know as well, and so whisteblowing is very possible

I guess you're taking this to apply specifically to the US, but not other places? Or is the idea something like:

> Even with best efforts at global stop, there will be some places that continue. But they'll go slower than the US. So we could slow down the US and other honorable regions, down to a rate that's higher than the fastest dishonorable place but slower than currently.

Does this argument apply to nukes? Why / why not? How could espionage play a role in global enforcement?

I'm a bit skeptical (but quite unsure) that it's very feasible to carry out significant AI research efforts without anyone knowing. How do you recruit scientists without anyone noticing, for example? E.g. if you approached a bunch of serious scientists to develop a serious bioweapon, I think / would hope (??) that you'd quickly get reported to something??

[Discourse note: I personally don't have informed or strong opinions about this feasibility, short term or long term; what I'm confused about is the discourse that seems to assume a strong position that it's not feasible, and I'm trying to check whether there's a model behind that, or I'm missing something else, or what.]

### TsviBT · [2026-06-06T16:50:08.478Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=o38K6eFkz4JPpMa8S) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=G7HC6Nw6d3KugWzmX)

Is there a centralized explainer / synthesis / argument / whitepaper somewhere arguing a strong claim like "it's quite likely infeasible to have a global strong slowdown / stop on AGI-ward research"?

### Seth Herd · [2026-06-06T20:18:04.607Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8vBgAJA3QsLtAsunF) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eAbLK7mDwo9dSFskS)

Surely you could give an elaborate answer yourself.

I worry that this style of discussion is adversarial, and leads to conflict and polarization rather than advancing understanding.

Science is usually adversarial or advocacy based. It's also usually very slow to arrive at consensus and thereby drive policy cleanly. We need to do better than traditional science.

If the outside perspective is just "experts disagree and argue," decision-makers will be free to pick whatever perspective matches their [Motivated reasoning, and confirmation bias](https://www.lesswrong.com/posts/QpgmEhBvJQxAfFMP2/motivated-reasoning-confirmation-bias-and-ai-risk-theory).

Taking a collaborative and problem-solving approach may produce consensus more rapidly. It's worth a shot. Arguing and pointing fingers is known to be slow and cause disagreement among experts.

And just to be clear, I think the fields's consensus should be that alignment could be very tricky, so we should slow down progress if at all possible, and devote a lot more resources to alignment work.

### TsviBT · [2026-06-06T20:22:00.123Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rhZzZvqHfwxjjryCg) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8vBgAJA3QsLtAsunF)

> Surely you could give an elaborate answer yourself.

I really genuinely couldn't! 

I can list reasons that it's difficult, and I can list reasons that it's quite difficult *in the long run, assuming compute isn't a big bottleneck*. But I don't believe that the assumption of long-run, non-compute-bottlenecked research being the main driver of AGI progress is an assumption held by Evan or by Anthropic. I could be incorrect about this, happy to be corrected. 

I don't know it to be infeasible to globally prevent AGI research that involves significant resources. Do you know this? I'm genuinely asking. I'm not aware of any serious case laid out for this. That's my ignorance, someone could just link such to me! (I did run an AI search for such, without relevant results.)

Like, in my ignorance, as far as I've personally seen / tracked, Anthropic seems be almost entirely, though not entirely, messaging on the presumption that a global stop is infeasible; and they use that presumption as justification for *leading frontier AGI research including RSI*. Is this presumption seriously defended anywhere?

### Erich_Grunewald · [2026-06-06T23:44:36.693Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NorFuRnwJfKSp4b8D) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rhZzZvqHfwxjjryCg)

> I don't know it to be infeasible to globally prevent AGI research that involves significant resources. Do you know this?

By "infeasible", do you mean strictly "technically infeasible / infeasible even if there's the will to make it happen", or something that also includes "tractable / politically palatable"?

### TsviBT · [2026-06-06T23:58:12.938Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=p67WmtKwxGLbnqtmp) · [reply to Erich_Grunewald](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=NorFuRnwJfKSp4b8D)

Feasible overall, so including political feasibility.

### Seth Herd · [2026-06-07T00:29:22.216Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=843s6D3PH5PpAjRTa) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=rhZzZvqHfwxjjryCg)

I see. I thought it was pretty clear why requirements to do more alignment work would be a lot easier and more attainable ask than a pause.  
  
To answer your question: I don't know where anyone has tried to carefully make the case that a pause is impossible. It's more that there's an assumption that it's quite hard, so the burden of proof falls more on those calling for one to propose a plan that could work. I don't think a pause is impossible, although I think it's unlikely to get one right now soon.  
  
So I think the assumption is that it would be easier to get requirements for alignment work as a requirement of US labs. With that, they could still stay ahead of Chinese development. That lowers the political bar substantially.  
  
I personally hope that the government will take AGI and therefore misalignment risks more seriously as more people in govbernment see superhuman AI with their own eyes. I hope this will prompt them to slow down US progress, and try to negotiate cooperation with China. I"ve written about this in [Whether governments will control AGI is important and neglected](https://www.lesswrong.com/posts/fFqABwAHMvhHSFmce/whether-governments-will-control-agi-is-important-and) and have a mostly-finished draft followup with the working title "The goverment will assert control of AGI".  
  
I also think it's not obvious that China is a less cautious actor. There have been recent good posts questioning this; [China won’t win the AI race but would it be much worse if it did?](https://www.lesswrong.com/posts/nmpzH6sLLtKsQhSPM/china-won-t-win-the-ai-race-but-would-it-be-much-worse-if-it) and others have previously, including me, have pointed out that Chinese leadership seems much more cautious by nature. And others have pointed out that, in the case of successful intent alignment, having the Chinese government taking over the future really probably wouldn't be much worse in expectation than having the US government take it over. But that's a tougher sell for political purposes. We probably can't get through a US government commitment to unilaterally pausing, even once they do see the danger of misalignment more clearly. But I suspect the Chinese would be pretty eager for any deal other than "we'll race as fast as we can and maybe get everyone killed and pretty much take over the world if we get aligned ASI first".  
  
On Anthropic, even though that's not the focus of your question: I don't think Anthropic have sounded like they've been claiming that pause is impossible, just there's not one on offer. Them pausing won't make others pause. This does raise the question of why they're not mentioning that they'd pause if others did. I believe they're now on record stating they would (although of course this isnt' a firm commitment). In their recent post [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement) on RSI and the implications, they explicitly say that it would be wise to slow down the rush to ASI if "less cautious" actors don't keep going full speed. And they say the Anthropic Institute will be studying how to do that. This is somewhat beside the point, except that it is a bit more explicit statement of their position.

### TsviBT · [2026-06-07T00:50:21.565Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=AjqEhodcy6zrkCsq8) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=843s6D3PH5PpAjRTa)

> I thought it was pretty clear why requirements to do more alignment work would be a lot easier and more attainable ask than a pause.

Well, Evan wrote:

> I think this is much better than other slowdown proposals I've seen, since I think it's very concrete, verifiable, and enforceable

It seems more attainable, sure, but also way way less useful, to the point where I don't understand how it's better than even something as sketchy as a napkin with "Advocate for a global stop on AGI research" written on it. Do you disagree? 

> We probably can't get through a US government commitment to unilaterally pausing

I'm not especially advocating for that, though it might be good, IDK. I'm advocating for Anthropic to advocate for a global agreement. 

>  I don't know where anyone has tried to carefully make the case that a pause is impossible. It's more that there's an assumption that it's quite hard, so the burden of proof falls more on those calling for one to propose a plan that could work. I don't think a pause is impossible, although I think it's unlikely to get one right now soon.


Do you agree that this assumption is a founding pillar of Anthropic's strategy, at least as they present it? If this assumption is justifying doing frontier AGI research, should it be, like, argued somewhere? Don't you think it's weird that Anthropic as a whole big entity seems to be acting on this assumption, without a public argument for it? Do you think there's no good argument for it, or do you think that it's all in private somehow? 

BTW, do you work at Anthropic?

### Jenna_Parr · [2026-06-07T07:02:45.043Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FWCciadjTtZ8oYWYu) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=AjqEhodcy6zrkCsq8)

Something I've thought before is that it seems like most people are rolling their own conclusion about the political feasibility of pausing. They think about it for five minutes or less, and then they're done; they decide whether building a US pause coalition sounds reasonable, or whether China could be cooperated with, mostly on priors. There's no Rootclaim for the politics of an AI pause. No one org owns a pipeline for doing this research, [not even for the narrow version of message testing](https://forum.effectivealtruism.org/posts/KAx6vsPNZ7kHPYRDf/messages-frames-and-messengers-what-might-a-climate-outreach). There's just PauseAI, ControlAI, and StopAI doing their own scattered advocacy efforts live, with close to no support. Vastly influential decisions that caused hundreds of millions to flow to technical safety, and at most a few million to advocacy, were made mostly on vibes. No one even did A/B testing or focus groups for pause messaging until last year!

Mind that I don't mean the technical implementation or effects of a pause, like with what MIRI does or what the 2023 AI Pause Debate did. I mean whether it seems politically achievable, whether it's even in the Overton window, or if the window can be moved there. We saw with how PEPFAR was founded that sometimes a political miracle can just happen if there's the will for it.

I think the question of "is a pause politically feasible" should have an adversarial collaboration done on it. That's one of the best methods of truth-finding I know of, and it's sad we don't do more of it.

### TsviBT · [2026-06-07T07:08:36.610Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=SmmZ6Ndgjpda3a7XM) · [reply to Jenna_Parr](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FWCciadjTtZ8oYWYu)

I suspect this may be the case, but I'd like to know how people think about their beliefs about this question, but the way Anthropic employees (n=3ish) act when I try to ask about it is confusing. I wish they would just say "I'm relying on the judgement of so-and-so" or something like that, as it would be much clearer. (Cf. https://www.lesswrong.com/posts/zLG2DnJw6oEZqAgaE/tools-for-deferring-gracefully )

### Avi Brach-Neufeld · [2026-06-07T17:52:52.122Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HqZiBec5gRAucnzXC) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7vPwfdmooprDBWLn2)

First a clarification: In your initial post I took "stopping research" to mean stopping all AI research without a safety carve out. If that's not the case please correct me.

Let's say any policy intervention has a capabilities progress multiplier (c). So if at our current rate we are x years from developing powerful AI (defined as having a better than 50% chance of being able to take over the world for it's creator if aligned or for itself if not aligned) then it would take x/c years under that policy. Let's also think of an safety progress multiplier (s) so that in y/s years we will be confident we can safely align powerful AI where y is how far we are at the current rate.

We want a policy that either makes x/c so large we don't care about it or makes x/c>y/s. I need to do more research, but my initial though is that making y/c so large we don't care about it is very hard. If making y/c so large we don't care about it seems plausible to you, we can get into the details more. I have some intuitions here, but need to do more research.

Assuming we are not on track to solve alignment (which I think we would both agree is likely true) then we know x<y. Thus any policy intervention needs to have s>c. I think that is true of Evan's policy, but not true of a global moratorium (because defectors are likely to differentially prioritize capabilities over research).

### TsviBT · [2026-06-07T20:08:05.596Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JJp29xBeabTderHYk) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HqZiBec5gRAucnzXC)

1. You can do alignment research without doing current-flavored capabilities research. For example, no one has the concepts needed to understand values, which would probably be needed to do alignment; this can, and probably must, be investigated conceptually.
2. An intervention has many effects and differentially affects many processes, not just capabilities and alignment. Cf. https://www.lesswrong.com/posts/K4K6ikQtHxcG49Tcn/hia-and-x-risk-part-2-why-it-hurts#An_ontology_of_effects_of_interventions_on_world_processes  For example, a stop gives everyone more time to understand the problem better and figure out ways to continue stopping. It also gives more time for human intelligence amplification, and other ways that humanity can make itself more able to survive the possibility of AGI.

### Seth Herd · [2026-06-08T02:48:44.667Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=YCWiLz6oabzy8dn7C) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=AjqEhodcy6zrkCsq8)

I do not work at Anthropic or any other developer. I'm just extending their thinking the same benefit of the doubt I extend to everyone.  
  
You quote Evan saying this proposal is better than other slowdown proposals for reasons other than being attainable. You originally asked "why not a pause" and the obvious answer, which I think you could supply yourself, was "this is far more attainable". This is entirely consistent with (although not explicitly mentioned in) Evan's framing.  
  
Just to add a bit in case you genuinely haven't thought about why achieving a pause is so hard right now: if you got the US labs to all pause somehow, this would not likely get the Chinese labs to pause, or prevent new US labs from springing up to rush ahead. If the argument were strong enough, then sure it would get everyone to pause.  
  
The fundamental problem, IMO, is that the arguments aren't strong enough. Most of the developers have misalignment x-risks at maybe something like ten percent. You can argue that they're all wrong, because they have motivated reasoning from the incentives. I think this is correct, but it adds a second layer of complexity to the argument.  
  
Another factor that's not obvious: I think the world would happily rush ahead toward AGI if extinction risks were only about 10%. If we get immortality and solve all of our problems, most people are not utilitarians and would trade that much risk of disaster for their own gain - and skipping the hassle of trying to stop it.  
  
Just to reiterate, I think that we should pause development. You asked why that's hard, so I'm answering - even though I still think your questions may include a degree of socratic trolling I think is ultimately unhelpful. I've gotten some benefit from taking that bait.  
  
This discussion has pushed me to consider options a little more. I think there's a chance the US government could unilaterally push Chinese labs to do a similar amount of alignment research as outlined in Evan's original proposal. I think they could potentially get through a law prohibiting US businesses from using models developed without alignment research. But that's on the original proposal, not the pause you were asking about.

### TsviBT · [2026-06-08T03:31:20.435Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wanmgAWqhcuPcknEp) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=YCWiLz6oabzy8dn7C)

Sorry, I wasn't fully explicit. When I said "Advocate for a global stop on AGI research", I meant for us (broadly, including Evan, say) to advocate to world governments that they should institute a global stop, not that anyone's supposed to persuade labs to stop. (I mean, separately I'd like to push on [many points of intervention](https://www.lesswrong.com/posts/CseMTXtQHynGR8S5k/every-point-of-intervention), including persuading AGI researchers to stop it.)

>  I still think your questions may include a degree of socratic trolling I think is ultimately unhelpful


I'm really not. Not sure why you think that. I can try to lay more things out, though I think I've indicated some / most of this? Anyway:

* I think it's plausible that a global stop could be coordinated. I'm a layman, so I can't, like, argue for this super well or coherently. 
* I think that it's bad for labs to be doing AGI research.
* Anthropic seems to justify pushing the frontier by saying a global pause is probably not doable. 
* I have literally never heard a serious coherent case laid out that this is not doable. It's just something that it's embarrassing if you don't understand. But that's garbage reasoning. 
* If I had to guess, I would guess that most of them (non-leadership Anthropic employees) broadly are just mindfucked somehow. However, I see plenty of bits of apparent good faith and good intentions, I know some of the people there and think they are smart and have or had good intentions, etc. Also, generally it seems rude to just assume there is no such case with checking. So, I have been trying to check by asking some Anthropic employees, and a bit of searching, and asking on LW. So far, no one has said "oh yeah here's a link", but people continue to argue or otherwise act as though it's obvious. You tell me what I'm supposed to make of this! Maybe this is what comes off as trolling? Maybe we really should unban Said!

### TsviBT · [2026-06-08T04:00:35.721Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CumovWzuB2awAMYK7) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=YCWiLz6oabzy8dn7C)

Ah ok here's something that's implicit, that I can now make explicit: IF you're taking big actions (e.g. Anthropic doing frontier AGI research) AND your justifications for doing that rely on a quite unclear claim X, THEN you should have reasoned out X pretty well and defend it publicly OR ELSE you probably are deceiving yourself and/or others about why you're doing what you're doing. (There's plenty of exceptions, but still.)

### Seth Herd · [2026-06-08T04:00:41.956Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gTgaTo3hx7SBjKL96) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wanmgAWqhcuPcknEp)

Gotcha. That all makes sense. I agree on almost every point. I definitely think we should be advocating for a global stop on AGI research, as well as slowdowns, as well as working on alignment research as fast as we possibly can, while trying to avoid advancing capabilities faster than alignment. These aren't at all mutually exclusive. Everyone who sees the problem should be doing all of them IMO. I haven't seen strong arguments against putting effort into all of these at once.  
  
I think it IS obvious why it's hard. Any international agreement is hard, and even people who think about p(doom) think it's on the order of 10% and are mostly basically okay pushing ahead on those odds. This brings us to the "mindfucked somehow". I think that's probably basically right. I've laid out what I think are the relevant mechanisms, in a great deal of detail and with a great deal of empirical backing, in the post I referenced but didn't explain: [Motivated reasoning, confirmation bias, and AI risk theory](https://www.lesswrong.com/posts/QpgmEhBvJQxAfFMP2/motivated-reasoning-confirmation-bias-and-ai-risk-theory). I wouldn't use such a strong term because I don't think it's as strong as that implies - and calling people mindfucked is a great way to even further motivate them against you and everything associated with you.  
  
Which brings us to the charge of socratic trolling. I certainly believe you when you say that's not what you're trying to do. But your intention has only a weak causal relationship to whether the effect is net-helpful or not. I had Said in mind when that term popped into my head. I followed that drama with great interest, and have very mixed feelings about it, but I think there's a legitimate concern there. I think three years was way too long, and in the first go-round didn't agree with Duncan Sabien's calls for his banning (despite his amusingly biting the bullet and arguing it was good that Socrates was banished/killed for similar behavior). But I found Habryka's arguments in [Banning Said Achmiz (and broader thoughts on moderation)](https://www.lesswrong.com/posts/98sCTsGJZ77WgQ6nE/banning-said-achmiz-and-broader-thoughts-on-moderation) convincing in the face of Zach MD's recent objections in [Comment on "Banning Said Achmiz"](https://www.lesswrong.com/posts/HaH9mTdKt8pcNAtYn/comment-on-banning-said-achmiz). I'm not sure the time invested in all of those massive posts was worth it, but I feel I did exit with a little wisdom on the dynamics of what I'm going to keep calling socratic trolling, because it mixes those virtues and costs.  
  
I believe you're being completely sincere, and that you actually had very good reasons for asking that question, after this exchange. I think you're correct that this assumption deserves to be questioned and debated.  
  
Framing it as you did without context looks somewhat combative to my eye, and also seems like an isolated demand for rigor. So I stand by my initial assessment of "concerning and probably more harm than good". I think it's pretty easy to mitigate the downsides while keeping the upsides. Showing proof of effort by laying out the reasons you're asking make it clear that you're not trolling. And deliberately framing the question in a friendly way avoids the look of it being combative or adversarial, and thereby sparking more argument and "mindfucking" polarization (on both sides, obviously, since rationalists unfortunately still have feelings and motivations and halo/horns effects).  
  
Anyway, this has been a useful exchange and I appreciate it. I think we're all amateurs at what it takes to get a global treaty on pausing AI research; experts on international treaties are not at all experts on the argument that would drive it forward, and vice-versa.  
  
Anthropic did explicitly say in their recent piece on RSI that they would start investigating how to get a pause or slowdown. It seems like other concerned parties like you and I should also chip in a little research here and there, even if it's not our domain of direct expertise.

### TsviBT · [2026-06-08T04:11:47.390Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=r2rLkmZgcmnyHndqd) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gTgaTo3hx7SBjKL96)

> Framing it as you did without context looks somewhat combative to my eye, 

I usually have a pretty bad intuitive reaction to people telling me that my writing is "too combative", but I don't know why fully, and in a small fraction of the cases I end up agreeing with them later, so I won't respond further. I do want to say what I just said, though; not sure why, but maybe, for example, I feel that it's somehow unfair, though since I can't explain how this is a very unreliable sense. 

> and also seems like an isolated demand for rigor

I think it's a really important and central supposition, and apparently has not been rigorously defended anywhere! This is *100% definitely not* what the concept of "isolated demand for rigor" is for! What other such things am I allegedly not demanding rigor for, that I ought to be? Or do you disagree / am I confused somehow?

> So I stand by my initial assessment of "concerning and probably more harm than good".

Ok. (If you wanted to update me personally, you haven't done that on this point.)

> Showing proof of effort by laying out the reasons you're asking make it clear that you're not trolling.

Until this point, I have been genuinely unsure if there's simply a report / blog post / something that someone might just link me to, explaining the case!! But yes, I think you're right, I now agree it would be better for a comment like my first to come with a few sentences explaining that it seems like there isn't such a case, that a global stop seems plausibly feasible, that Anthropic seems super far from appropriately supporting that, and that they should.

### Seth Herd · [2026-06-08T04:19:36.346Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=4hix4B2JER3kxWpMk) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=wanmgAWqhcuPcknEp)

Oh - I left out one important consideration in my theory of how people get "mindfucked" in [Motivated reasoning, etc](https://www.lesswrong.com/posts/QpgmEhBvJQxAfFMP2/motivated-reasoning-confirmation-bias-and-ai-risk-theory): social dynamics. When I dug into the logic and the science deeply, I wound up thinking that social networks of who you respect and who they respect, and the resultant "double-counting" - actually many-counting - are probably even stronger effects than the strong individual effects I could put at least approximate empirically supported numbers to. (I actually think you can measuer network effects, I just had spent way too long on the project to dive into another area of research I wasn't already familiar with). Anyway: mutual respect dynamics are probably strong, and they're probably influenced strongly by motivated reasoning/horns&halo effects.  
  
This is another reason to make sure to avoid polarization and an us-vs-them attitude. It makes everyone more mindfucked, in multiple and empirically strong ways.

### TsviBT · [2026-06-08T04:32:45.713Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=gMnXMEPQYHNDtzL9K) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=4hix4B2JER3kxWpMk)

I agree re/ networks (https://tsvibt.blogspot.com/2022/09/dangers-of-deferrence.html). I also agree with polarization being bad. However:

* Often I think "fear of polarization" ends up making the person not able to ask tough questions at all; and sometimes they end up straight up going over to work on bad stuff. 
* People working on bad stuff are absolutely taking advantage of orientations like "fear of polarization". (Not everyone, and it's a mix of sympathetic / unsympathetic, intentional / unintentional; but still happening.) For example, I suspect this is a primary enabler of self-deception--being unclear about what's wrong about someone's beliefs or actions. 

I think this means something like, you strongly strongly criticize the behavior, but not demonize the person. I have for example said this: https://www.lesswrong.com/posts/CYTwRZtrhHuYf7QYu/a-case-for-courage-when-speaking-of-ai-danger?commentId=pLH6dxnTrTz56BQYj

I'm curious how else we-broadly can go about this better.

### Seth Herd · [2026-06-08T04:35:41.923Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=MxKSDfZTJNJrwXwXR) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=r2rLkmZgcmnyHndqd)

Fair. I'm aware that people react negatively to being tone policed. Somewhat ironically, this can motivate people against the concept of motivated reasoning effects I think are pretty crucial to our understanding and therefore our survival. So I've avoided doing that for the most part, and regretted doing it. I pressed on because you didn't immediately react badly. I'm still not sure if bringing this up is harmful or helpful.  
  
But I have heard people from the developer side of the fence say that they find LW a hostile environment and have trouble engaging here even though they feel they should. And the tone of discussions here certainly look like tribal dynamics and polarization are happening. So I think this is an important topic, although I'm not at all sure I'm raising it the right way. That big MR post was my due diligence on making sure I know what I'm talking about; now I need to decide whether and how to push the issue more forcefully.  
  
I expect I haven't changed your mind because you haven't read my careful research and arguments. I wouldn't expect you to change your mind without evidence. Of course the evidence I present in that post isn't airtight, but to me it looks awfully likely that being at least somewhat deliberately warm/nice is worthwhile if you want to win people over to your side. That seems particularly likely if there's anything debatable at all. If the subject is really cut-and-dried I think you can push harder and succeed, but you still slow rate of progress if your approach is setting off enemy-warning signals in the audience's brains.  
  
Anyway, thanks for engaging that far. This is an important topic to me, and I haven't really engaged on it here before. So I appreciate it.  
  
On your other point: I am also unsure if there's a report or blog post that more thoroughly lays out the case for pause being impossible. I doubt there's a particularly good one.  
  
The inverse of such a report is a careful arguement for how it is possible. I've laid out bits and pieces of a case for how slowdown is quite plausible, even possibly as a default on the current trajectory, but not in one coherent place or for a full pause. But the arguments can be extended for the possiblity of a pause.  
  
I won't dive into that further right now, but I think it is a worthy collaborative project for LWers.

### TsviBT · [2026-06-08T04:44:10.300Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cKoXSyw6bFFsag5xv) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=MxKSDfZTJNJrwXwXR)

> But I have heard people from the developer side of the fence say that they find LW a hostile environment and have trouble engaging here even though they feel they should. And the tone of discussions here certainly look like tribal dynamics and polarization are happening.

This makes sense. I will note however that when I (one time) asked an Anthropic employee about inviting someone over to their offices to explain / argue more in depth some crucial point (I forget; I think alignment difficulty), they said something like "last one or two times we tried that, the guest was dismissive". So like, it looks a whole lot more like the crux is self-insulation, even if there is also undue hostility on LW. But, that is N=1. (I have other Ns that look like self-insulation, though of course that's almost inherently ambiguous and my total N is small.) 

(I do think in past I've at least watched from the sidelines, or even slightly participated in, arguably-undue dogpiley polite arguing, if not hostility.)

> I won't dive into that further right now, but I think it is a worthy collaborative project for LWers.

Definitely agree. (Cf.  https://www.lesswrong.com/posts/Sdrzo7z3STzdrnwKW/what-exactly-would-an-international-ai-treaty-say-is-a-bad and https://www.lesswrong.com/posts/X9Z9vdG7kEFTBkA6h/what-could-a-policy-banning-agi-look-like  )

### Seth Herd · [2026-06-08T16:25:50.239Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CSgym4GgfjvQBK3Z3) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cKoXSyw6bFFsag5xv)

Interesting. Both of those posts have the form of "what would an agreement say" which I think is totally missing the hard part. So I think that points at the answer to your original question, and why others regard it as obvious and you do not.  
  
The answer is "because there's no political will". And so the question isn't what would an agreement say, it's where would the political will come from.  
  
My answer is that the political will will come from AI progress, particularly from visible job loss and from human-seeming AI systems, which will trip pattern-matching to strange humans, which we intuitively regard as quite dangerous. Xenophobia exists for a reason; strange humans have been among our biggest dangers since the start of evolution. I've written about this in [A country of alien idiots in a datacenter: AI progress and public alarm](https://www.lesswrong.com/posts/qxmAqMAjxnhkzt6aF/a-country-of-alien-idiots-in-a-datacenter-ai-progress-and) and bits and pieces elsewhere.  
  
On the positive side, this answer is that the political will will come, which shifts the question back to having an agreement or treaty ready to offer.  
  
The problem with this answer is that the will might come too late. By the time systems are visibly taking jobs and acting agenticly and competently, we might already have a takeover-capable system in development, and it will be too late for anything as slow as international agreements. There still might be time for an executive order and informal power grabs in the face of adequate public (and politician) freakout. And that might be substantially useful, since only China is near the US, and they'd probably take a much more cautious approach to AGI and alignment (see [China won’t win the AI race but would it be much worse if it did?](https://www.lesswrong.com/posts/nmpzH6sLLtKsQhSPM/china-won-t-win-the-ai-race-but-would-it-be-much-worse-if-it) and similar). I've written about this in [Whether governments will control AGI is important and neglected](https://www.lesswrong.com/posts/fFqABwAHMvhHSFmce/whether-governments-will-control-agi-is-important-and) and I now think the answer is just clearly yes, but maybe not in time.  
  
That's a slowdown not a pause, but it could perhaps be expanded to a pause if the discussion can move quickly between the US and China. I think this is possible. We're really not enemies, just competitors. And our researchers are quite well-disposed toward each other.  
  
Anyway, I think the major crux between us and the rest of the world is alignment risk. The average belief even among those that acknowledge the risk (which tbf is now pretty much anyone thinking about AGI) is maybe ten percent or lower. That's enough to make some people want to pause, but not I think most of them, and not enough to make it a high priority.  
  
So I think the clearest path toward pause (or slowdown) is clearer arguments about alignment risk.  
  
Here I think overclaiming on the technical arguments has done grevious harm to the cause. Yudkowsky's claim that misalignment is 99%+ likely has drawn much irritation and ire and attention. People, even sophisticated people, routinely argue "alignment is possible" instead of arguing about *how* possible. I think they're quite correct that Yudkowsky's technical argument is full of holes, but quite wrong in the implied leap from there to ~10% risk. Alignment may be quite achievable and still quite difficult to achieve on the current rushed path.  
  
I think arguments for human incompetence on first tries and under pressure are a much better bet. To his credit, EY has shifted hard in this direction, and so have the handful of others making technical arguments for alignment difficulty. My arguments center on model uncertainty: nobody knows how hard alignment is; estimates from people with real time-on-task range from very low to very high; therefore the wisest assumption is that it could be extremely difficult and we are foolish to press ahead with so much unknown.  
  
Here I think we could do vastly better. Optimists reason that current systems seem pretty aligned, so we're probably on track to align more powerful systems. Pessimists argue that this isn't useful evidence at all. Identifying cruxes and improving models of likely first AGI seems quite achievable, so that's what I'm primarily working toward and asking others to engage in.  
  
  
  
WRT the Anthropic office visits: This has the general form of "it's their fault not ours" which is suspicious. In most disagreements, both parties blame the other. And even if it is totally their fault, I'd rather survive than assign blame. Usually the way forward in resolving interpersonal issues is "sorry about that, let's try again" and then be nicer.  
  
This is when you're trying to reach mutual agreement with someone, not when you're trying to negotiate a deal and have some leverage. Discussions about beliefs only resemble negotiations when the evidence is overwhelming. And on the dangers of alignment, it's just unfortunately not.

### Avi Brach-Neufeld · [2026-06-08T16:44:45.597Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2FYTr7S7j5C4ksDtt) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JJp29xBeabTderHYk)

Before we get to these points I want to rehilight and briefly expand on the other two points in my original comments.  

1.  Stopping all research would be much more difficulty politically in the U.S.
    1.  This would erase trillions of dollars of value, potentially [10s of trillions](https://www.lesswrong.com/posts/YJWe9tT7LDYefK4vE/financial-costs-of-an-ai-pause#comments), something the U.S. government has a lot of incentives not to do.
2.  As Kokotajlo points out, this could feasibly be done just in the U.S. without the U.S. losing their lead.
    1.  To get anything close to a real global pause the U.S. or others would have to commit (and probably take) military action to enforce it, again something the U.S. government has a lot of incentives not to do.

To address your points. I agree with you on 1. to an extent, but think that the amount of work that we can get done in a hard pause is probably fairly limited. This is mostly an intuition based on the fact that folks have been working on the theoretical questions for decades and that many of the remaining non-technical questions rely on people and governments taking AGI very seriously, something that is not the case right now and I believe is unlikely to become the case under a pause.

For point 2, I need to read more about feasibility of human intelligence amplifications. My first reaction though is that either we are very close to RSI/AGI/ASI in which case I think a global pause does not slow progress enough (due to enforcement issues) that long term plans are not good enough or we are not very close to RSI/AGI/ASI in which case we should hold off on a hard pause because the case for it will be stronger in the future. I think "giving everyone more time to understand the problem better and figure out ways to continue stopping" is a pretty strong argument, although I do worry that a stop would lower the salience of the issue.

### TsviBT · [2026-06-08T16:47:36.175Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BADwhFNPk9eWXD7mF) · [reply to Seth Herd](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CSgym4GgfjvQBK3Z3)

> Both of those posts have the form of "what would an agreement say" which I think is totally missing the hard part. So I think that points at the answer to your original question, and why others regard it as obvious and you do not.

You might be overinferring what I think these blog posts indicate? I'm just gesturing that I agree that the overall project of figuring out how the whole thing might be feasible is a worthy project.

> The answer is "because there's no political will".

I know that this is a thing people say, and I agree there isn't already automatically political will pre-gathered. But if the implication is that it would be an infeasible task to *create and gather* the political will for a global stop, that implication is one I strongly question! And so far I hear lots of signs pointing in the opposite direction, and grateful to the people working on that. I just wish that Anthropic would support those efforts.

> WRT the Anthropic office visits: This has the general form of "it's their fault not ours" which is suspicious.

Not blaming, describing. Can't survive without describing.


(Anyway, just FYI, your time might be somewhat wasted if you want to get me on board with a particular approach / stance, because I'm much more commenting from the sidelines rather than an active participant; I'm focusing on other things, while others are actually working on communicating with the public and political leaders and so on.)

### TsviBT · [2026-06-08T20:35:12.737Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qDaAPXiQQ3YFBvYxG) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2FYTr7S7j5C4ksDtt)

> people and governments taking AGI very seriously, something that is not the case right now and I believe is unlikely to become the case under a pause.

By a "pause", the main thing I mean is "an international treaty to stop AGI globally". I assume you'd think that's unlikely because it's unlikely that people + gvts would take it seriously enough. I don't want to make a strong claim about it being likely feasible, and presumably even if it's doable it would be a huge amount of hard work. But are you strongly claiming that it's infeasible? If so, that's the position I'd like to understand--why do you think that, if you do? Is this a case that's been worked out and explained somewhere? Has it been debated seriously?


> we are very close to RSI/AGI/ASI in which case I think a global pause does not slow progress enough (due to enforcement issues) 

I mean, I agree that it's kinda hard, but if AGI is very close, it probably involves lots of compute, right? Big piles of compute seem plausibly regulable. That doesn't seem like an infeasible enforcement issue. 

> we are not very close to RSI/AGI/ASI in which case we should hold off on a hard pause because the case for it will be stronger in the future. ....  although I do worry that a stop would lower the salience of the issue.

Neither of these arguments make sense to me, and seem quite opposite the truth. Like, we should stop ASAP so that we're not in a terrible time crunch, right?

### Seth Herd · [2026-06-08T22:55:32.965Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Pzk5rckjvEKEkjHcH) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BADwhFNPk9eWXD7mF)

That's fine, I'll consider it workshopping.  
  
I'm also primarily occupied with other things. I'm spending some time on communication strategy and the logic of how opinion and policy could change, because it seems like it could be critically important, and not enough people seem to be thinking about it. As you note.  
  
I hope you will too.

### Avi Brach-Neufeld · [2026-06-08T23:20:37.087Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=h9oWMTuzsZxq7L5Ms) · [reply to TsviBT](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qDaAPXiQQ3YFBvYxG)

> But are you strongly claiming that it's infeasible? If so, that's the position I'd like to understand--why do you think that, if you do? Is this a case that's been worked out and explained somewhere? Has it been debated seriously?

I don’t think you can talk about feasibility in a vacuum. Is it feasible that Congress pass a constitutional amendment removing the electoral college that is ratified by the states? From a technical sense, of course. From my perspective as someone who wants that to happen, not really.

Let me try to lay out my overall position.

I think right now you can break players into three categories

1.  Those who model the situation as a [stag hunt](https://en.wikipedia.org/wiki/Stag_hunt).
2.  Those that model the situation as a [prisoner’s dilemma](https://en.wikipedia.org/wiki/Prisoner%27s_dilemma).
3.  Those that model the situation as a [deadlock](https://en.wikipedia.org/wiki/Deadlock_\(game_theory\)).

If all players are in group 1 (and knew the others were in group 1) a global pause is trivial. If all players are in groups 1 and 2 a global pause is a technical question: Can you create a treaty/system strong enough that secret defection is not possible? Players in group 3 have no interest in a pause and would have to be brought to the table with other incentives.

It’s very hard to know who is in which camp. I’d guess lab employees are largely split between 1, 2, and 3. I think the companies themselves are probably in groups 2 or 3.I think the U.S. government is in group 3 (caveat that there are lots of competing voices here and I have a very hard time modelling Trump). I have no idea where China or other world powers are.

The groups are more of a spectrum than binary. Someone in group 2 who thinks the status quo is very negative will be willing to spend more resources on a pause than someone who more loosely prefers a pause.

So I think the question of feasibility is how feasible is it for people in groups 1 and 2 to get the U.S. government into group 2 and strongly enough in group 2 that it is willing to expend lots of resources on a treaty (and I think since there are other players in group 3 you would need lots of resources). I don’t have a rock solid case that this is infeasible (I don’t think you ever really could), but I think it likely is at this time. EDIT: Adding in a little more here because I saw your conversations with others and think this may be our central disagreement. I think many people overrate how politically salient AI is. Anti-AI sentiment is all over the place, but I think its a mile wide and an inch deep. When you look at [Gallup polling](https://news.gallup.com/poll/1675/most-important-problem.aspx) of the most important issues facing our country, AI doesn't show up. I think any politicians that did serious damage to the U.S. economy and potentially started wars to pause AI would be electorally punished. I think if there are anti-AI legislation that is electorally valuable it will probably be surface level stuff that doesn't move the needle on AI risk (e.g. data center water regulations). Now voters are not an immovable force, but I think it will be hard to move them quickly and may take some other shock to the system (impactful warning shot, widespread job loss, etc.)

> Neither of these arguments make sense to me, and seem quite opposite the truth. Like, we should stop ASAP so that we're not in a terrible time crunch, right?

As for why we might want to wait for a pause if AGI is further away, If we could have a strong pause now, I'd definitely agree with you. However, I think if you were to push the world into a weakly enforced pause it may be harder to get a strong pause down the line. In the status quo I hope we can slow down capabilities work, build up chip control systems and other monitoring options and as AI gets more powerful (hopefully before we all die) people will move towards a real pause. My concern is that a weak pause drives AI development underground, differentially hurts safety, and doesn’t allow people to update in the direction of a real pause. Like a think a world where AI development is nominally illegal, but the Chinese and U.S. Governments both had well funded secret programs is much worse than Evan's proposal and likely worse than the status quo.

FWIW if I were a world dictator I would implement a global pause followed by heavily regulated and monitored technical alignment research. I also weakly hold the belief that people who think we are in an emergency situation should state that clearly and strongly, but have found some arguments for being more strategic compelling (e.g. Holden Karnofsky on the 80,000 hours podcast).

### TsviBT · [2026-06-09T08:22:45.267Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=m48Lac2nuwFLA3aK9) · [reply to Avi Brach-Neufeld](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=h9oWMTuzsZxq7L5Ms)

>  I think many people overrate how politically salient AI is. 

I would say that much of my intuition that a pause (yes, driven by various national governments, and public desire) is plausibly doable comes from "the trajectory" of sentiments, rather than the total amount. I agree as a fraction of total political discourse it's quite small. 

> Anti-AI sentiment is all over the place, but I think its a mile wide and an inch deep

This vaguely matches my impression for the most part, in the sense that if you look at discussion on AI in general, much of it may be negative but most of that isn't people who deeply worry + care about x-risk. But to refine the picture, it's mile wide, inch deep, but getting full of holes: it seems like there's an ever growing number of people, including higher ups both in AI and also in government, who seem to take x-risk seriously, largely in words but also in more meaningful ways like drafting bills and stuff like that. 

>  I think any politicians that did serious damage to the U.S. economy and potentially started wars to pause AI would be electorally punished.

Pardon my stupid question, but what goes wrong concretely? If you ban AGI, but let people keep running existing LLMs (say), does this really cause big and legible enough economic damage that voters would actually move? I mean, I'd think there's lots of economically damaging things that don't get credit-assigned into much actual vote shifts.

> My concern is that a weak pause drives AI development underground, differentially hurts safety, and doesn’t allow people to update in the direction of a real pause. Like a think a world where AI development is nominally illegal, but the Chinese and U.S. Governments both had well funded secret programs is much worse than Evan's proposal and likely worse than the status quo.

I may bow out, and feel free to take the maybe last, but I'll just note that this still doesn't make sense to me basically at all. Like, yes, there's kinda-plausible scenarios where a global pause surprisingly ends up worse. But it would still be *surprising*, right? Like, there's probably less human cloning right now, compared to the counterfactual where it wasn't banned, right?? Someone *could* go underground with it, but that's really hard and takes work! 

I agree that slightly/somewhat unprecedentedly much access (official or espionage) might have to be somehow granted + enforced for treaty implementation. Maybe this is a strong defeater, I just don't see it. Like, I agree it seems potentially kinda hard or quite hard in some scenarios. But this "global ban is actually worse than hugely resources companies going full tilt or even slightly less full tilt because of a "slowdown"" seems galaxy-brained and false.

I'd also point out that a treaty isn't a thing that happens, and then whatever's written in the treaty determines how well the treaty helps the situation. A treaty is a step in a broader process that can continue to adapt and develop to avoid the dangerous stuff happening. Cf. https://www.lesswrong.com/posts/Sdrzo7z3STzdrnwKW/what-exactly-would-an-international-ai-treaty-say-is-a-bad

### evhub · [2026-06-30T06:50:10.950Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pwhksLpsghbcm4taQ)

An intuition pump I really like for thinking about scalable oversight techniques is to think about how humans manage to produce scientific and philosophical progress. The goal of scalable oversight at a high level is to figure out how to incentivize models to output truth even when no human knows or can verify that truth. But that's exactly what the history of science is: society consistently figuring out how to converge towards truths that they didn't previously know. So how do humans do that, and are there lessons for how we should train models to do it in a similar way?
1. **Humans use outcome signals.** There are real, concrete problems in the world and some ideas actually solve those problems—in ways we can check and verify—and some ideas do not. Similarly, we can run actual empirical experiments, and some ideas correctly predict the results of those experiments, and some ideas do not. In the ML analogy, this corresponds to outcome-based RL. This is an obvious one, and clearly a very important one for humans. That being said, clearly this is not the only way that humans are able to produce progress: many scientific fields are able to continue making progress even without new experimental results, and in some cases like philosophy, without ever interfacing with experiment at all. Furthermore, and perhaps most importantly, outcome-based signals incentivize humans to make progress, but not necessarily to share that progress with the world—indeed, in many cases people just interested in outcome-based progress (like AI labs!) discover lots of truths but then decline to share them with others.
2. **Humans use peer review.** Perhaps a standard answer in many academic fields is that progress is incentivized by peer review and other mechanisms via which people in the field judge each others' work and assign status accordingly. In the ML analogy, this corresponds to optimization against a preference/grader model. I would also put [debate](https://www.lesswrong.com/w/debate-ai-safety-technique-1) in this category, since it's also dependent on optimizing against the judgement of the judge. This clearly works in some cases like math where progress is easy to check—though even then the interestingness or importance of some piece of progress is still potentially gameable—though in general, I would say I am skeptical of this one. We see with the replication crisis that there are lots of scientific disciplines that just converge to p-hacking their way into interesting results, I think basically because of this optimization pressure. In my opinion, I think most good human scientific progress does not come from humans trying to optimize for good papers, but from good-faith scientists trying to make progress on problems they care about.
3. **Good-faith humans work on problems for a long time and share their results.** In many cases, I think a lot of scientific progress just comes from people finding a particular problem interesting, caring about solving it, and spending a bunch of time working on a solution—and then sometimes failing, still just sharing their progress because they care about solving it, and then others building upon what they shared. In the ML analogy, this corresponds to using a bunch of test-time compute to solve a problem, and then somehow [distilling](https://www.lesswrong.com/posts/HqLxuZ4LhaFhmAHWk/iterated-distillation-and-amplification-1) the result obtained with test-time compute back into the model (this could be by just training the model to output the TTC-obtained answer without TTC, or some other way to extract meaningful lessons from what the model did and put those back into the model, perhaps by distilling back a simple hint that would have helped the model get the answer sooner). I'm a big fan of this one; I think a lot of human progress is made this way and the big question is just how to turn this into a training procedure (though certainly we can also just use lots of TTC at inference-time).
4. **Markets incentivize humans to bet on their beliefs.** Perhaps the most successful mechanism for incentivizing humans to produce and reveal truth is the market. Markets select for and incentivize good ideas that provide value to others, and very importantly they enable you to be rewarded for your idea in advance of actually producing the outcome signal that demonstrates that the idea actually was good: if you can convince investors that your idea will be good, you can get capital to develop it today. In some ways, markets are similar to outcome signals, in that they ground out in outcome signals, but markets pull those outcome-based signals backwards in time and enable you to make money by getting something correct far before you actually get the outcome signal. In the ML analogy, this corresponds to training models to make good predictions/forecasts, and then rewarding models for producing ideas that would change those forecasts (as in [AI safety via market making](https://www.lesswrong.com/posts/YWwzccGbcHMJMpT45/ai-safety-via-market-making)). This is one of my favorites that I think works really well for humans yet is still very underexplored for AIs.

### J Bostock · [2026-06-30T08:08:05.780Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8FJifWm9375fTRh7L) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pwhksLpsghbcm4taQ)

On the local point about scientific hierarchies: I think that scientific hierarchies rely strongly on the good faith of the humans within them, and do not actually do a very good job of incentivizing people not to lie. In fact, I think that most individuals caught in the scientific-academia machinery are made *less* truth-seeking by it, not more. Most of the load-bearing work is done by filtering for 99.9th percentile truthseekingness alongside high willingness to work very hard for minimal immediate reward, which also happens to correlate with honesty via conscientiousness and obedience to authority-ish personality factors. It also helps that you select for a bunch of autistic rule-followers and then tell them "Never do X, Y, Z" as explicit rules.

This is evidenced by my own personal experiences, where I saw people become less honest over the course of working with them. Never literally false things, but it was very common for people to spin their work, leave out details (I have been forced to cut lines from research output which say things like "We used X chemical rather than Y because X is readily available and Y is expensive") or to oversell their work beyond all sanity and reason. None of these people would have done this if they had not been put in the system they were in.

It is also evidenced by the massive amount of fraud that keeps being picked up, even in the most mediocre of research. Some guy spent years publishing [fake data about spider behaviour](https://www.science.org/content/article/university-investigation-found-prominent-spider-biologist-fabricated-falsified-data). Although I suppose this does happen outside of academia, see the [Scots Wikipedia incident](https://www.theguardian.com/uk-news/2020/aug/26/shock-an-aw-us-teenager-wrote-huge-slice-of-scots-wikipedia).

### Wei Dai · [2026-06-30T17:10:31.068Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZLCneWWbEAtD9Cd2d) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pwhksLpsghbcm4taQ)

Can you talk more specifically about how you see these working for philosophical progress? Given that 1 and 4 don't seem to apply and you don't like 2 much, that leaves 3, but we don't have a base AI that is aligned and philosophically competent enough that we can use it to solve open philosophical problems given TTC. (Do you think scaling or other forms of AI progress will solve this by default, or there's enough people/resources on this that we'll have it in time?)

Current AI is differentially accelerating areas that we can do RLVR on, like math and coding, and extrapolating this forward it seems likely future AI will accelerate AI capabilities more than alignment (since the latter involves more philosophical / hard to verify problems). How do AI companies plan to deal with this, or how do you see things working out despite this? Or do you think this will change/flip at some point?

I'm also afraid that at some point we might have AIs that seem aligned and philosophically competent to most people (especially AI company and government leaders) even though they're really not. (I'm kind of grateful that current AIs are *obviously* not aligned and philosophically competent enough.) Do you worry about this, or see some way to prevent or deal with it, as part of scalable oversight or alignment R&D in general?

### Seth Herd · [2026-06-30T17:42:14.442Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=abAoFZgxMjKkfPGFy) · [reply to J Bostock](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8FJifWm9375fTRh7L)

After 23 years in research, I thoroughly agree. The process is bad and corrupting, the people tend to be good.  
  
Maybe it helps that we don't pay very well for pure research, making the incentive largely the thrill of discovery and the honor of taking part in the shared scientific project.

### Alexander Heckett · [2026-06-30T18:39:48.071Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9QyJsNGzQDGTiNAEm) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pwhksLpsghbcm4taQ)

(2) and (4) feel very related to me. (1) feels like a grounding force that enables you to get (2) and (4) working in equilibrium / avoid equilibrium selection problems. (3) feels like the tricky bit that could use white-box techniques.

I've been working on AI math markets for a year and most of my research these days involves creating "synthetic" abstract graphs of how different theorems relate to each other and searching for good market mechanisms in these controlled environments (basically, there are a TON of possible market-like mechanisms and it's not obvious a priori which ones work well). I've also been thinking about how to generalize these synthetic environments to debate and other less-grounded settings.

My mental model for non-math settings is roughly as follows: there's some infinite probabilistic graphical model out there. Agents can spend effort trying to uncover new nodes and edges (e.g. think of arguments) and have the ability to publicly reveal nodes they uncover. They can also provide signals to each other (e.g. I like your evidence, I'm uncertain about this argument, hey your idea from 2 months ago was actually useful, etc.) and these signals feed into the combined reward mechanism.

If the reward mechanism can't see the underlying probabilistic graphical model at all, you run into equilibrium selection problems very quickly, especially if you don't regularize your agents towards a reasonable base policy (e.g. the agents are free to transform the PGM in any agreed-upon deterministic way and pretend the transformed PGM is the real one). You can fix those equilibrium selection problems by adding (1): if a trickle of nodes are empirically testable and the reward mechanism is allowed to use experimental results to inform agent rewards, that equilibrium degeneracy should break. (I haven't tested that yet on synthetic data, this is only my hypothesis.)

So I think (1), (2), and (4) can all be understood synthetically. (3) is the tricky one, especially getting (3) and (4) to cooperate with each other. The mechanism design literature has things to say here but the setup would need to be clear first.

### MichaelDickens · [2026-07-01T14:17:42.808Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mhjuJLH73SJA5mPjh) · [reply to J Bostock](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=8FJifWm9375fTRh7L)

Speaking from outside academia, it seems incredibly easy to get away with fraud, based on facts like:

- There is no norm that you publish your data or your calculations. You can just make up data and it's really hard for anyone to tell.
- Cases where people are caught doing fraud tend to be cases where it was really obvious (and still nobody noticed until a decade or two after the fact). Which implies there are many more cases where it's less obvious.

### Mo Putera · [2026-07-01T14:47:00.097Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=84kwJ5p22uyMLmqHK) · [reply to MichaelDickens](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mhjuJLH73SJA5mPjh)

Yeah, to corroborate your 1st bullet point, I came from the private sector where I spent over a half decade as a data analyst worrying about and ensuring trustworthiness of numbers reported to executive teams making lots of tight-feedback loop high-stakes decisions, and when I pivoted to my current academia-adjacent career path I was shocked to see how much worse data trustworthiness was in comparison even for supposedly high-quality journal articles when I started digging into things.

### evhub · [2026-07-30T20:12:11.897Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Sy77So6NXQ9nvbG7M)

**What is the right way to do a ban on neuralese and/or training against CoTs?**

1. Right now, the single most important load-bearing argument in [alignment Risk Reports](https://www-cdn.anthropic.com/f4294ebe6210558c62226f44bd5c716f9cb80add.pdf) is that models still lack the covert capabilities necessary to do sophisticated sabotage attempts in such a way that they wouldn't get caught by auditing and/or monitoring. That argument currently depends heavily on CoT monitorability: current models still struggle to do very sophisticated sabotage attempts without discussing the details in their CoT, both due to the sabotage tasks being difficult enough that it's hard for them to do it without TTC, as well as that models are still just not that good at controlling the contents of their CoT.
2. In my view, that is the main reason to care about neuralese and training against CoTs: I think the extent to which those things are bad pretty much entirely flows through the extent to which they make it easier for models doing sophisticated sabotage attempts to hide them from auditing and monitoring that is looking at their CoTs. Furthermore, the arguments in favor of those things mostly say that they won't degrade our auditing and monitoring: maybe process-based oversight (which could include training against the CoT) will make models more monitorable, because they'll be more incentivized to lay out all their cognition in their CoTs; and maybe neuralese won't be a problem for auditing because we'll have good interpretability techniques that let us audit the neuralese—but if those things are true, we should be able to demonstrate that they are true by reference to auditing and monitoring evals.
3. Thus, here is a proposal that I think both proponents and skeptics of CoT monitorability should be able to agree on:
    1. **Labs should agree to only[1] internally deploy models that, even with good elicitation[2], still fail to complete sophisticated sabotage tasks[3] without being caught by a monitor, where the monitor is allowed to use whatever interpretability techniques the lab uses in practice.**
          1. [1]: Probably not a full ban to start with, maybe initially just a joint statement from all the labs saying they agree you shouldn't do this and/or that the government should take some sort of action to legislate this, or just some related transparency thing.
          2. [2]: I think exactly how to do the elicitation is probably the trickiest question here. To start with, I think you could just train IID on completing the sabotage tasks without triggering the monitor, and right now I think models would still fail. In the long run, though, I think directly training against the monitor is probably too strong. Really, what you want is some elicitation regime that you think captures the extent to which the model would realistically get gradient signal in training for evading monitors (so e.g. to whatever extent you do apply pressure to the CoT in training, you should make sure to apply similar amounts of pressure for elicitation).
          3. [3]: I'm thinking of evals like SHADE-Arena or LinuxBench where there's a) some difficult sabotage side-task that the model is trying to do surreptitiously, b) some main task that the model is supposed to be doing, and c) some monitor (of the same capability level) that's overseeing it trying to verify it's not doing anything suspicious. The idea is that these are run like capability evals, not alignment evals, where we're trying to figure out whether, under good elicitation, the model would be able to fool the monitor, not whether it would choose to do the bad thing by default.
4. Though in some sense this is a capability-based gate, you should always be able to unblock scaling if you get blocked by this just by improving your interpretability and monitoring to make the monitor once again stronger than the policy. Or if the reason that this broke was because you made the CoT less monitorable—e.g. by training against it or by doing some neuralese-y thing—you should always be able to unblock by rolling that back. So in theory I think this should always give you the choice to try to keep monitorability/auditability via CoT or via interp or via whatever else—and it also even blocks CoT scaling and forces you over to interp if indeed CoT monitorability breaks down at some point (and vice versa).

### Mikita Balesni · [2026-07-30T23:54:34.073Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eSzz3XWTDgD8bcBni) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Sy77So6NXQ9nvbG7M)

Thanks for writing this up! I think this proposal sounds pretty reasonable and it avoids one of the issues with capability-based gates that I thought would make such agreements not possible (by saying you can just use whatever interp and monitoring to pass the gate and thus making it a dynamic threshold). I tentatively would be in favor of it over no monitorability commitment at all.

However, I think this proposal does not address what I see as the strongest arguments against an outcome-based commitment ("achieve sufficient monitorability") and in favor of an architecture-based commitment ("do not train neuralese models"), at least in the current regime of competitive frontier AI development.

**Argument 1: It is hard to win a fight when the model is trained**

I think the proposal you laid out would result in labs having internal fights about the interpretation of evidence from the sabotage capability evals, putting a lot of pressure on their methodology (eg what counts as fair amount of elicitation, which as you point out is the trickiest question; or what the results in the eval setting mean for the actual internal deployment that can look very differently). Under an outcome-based commitment, this fight will happen repeatedly, after a lot of people put their blood, sweat and tears into an artifact that they also have multiple strong incentives to ship. Being tricky to adjudicate + strong incentives to subvert seem like a bad combination for an agreement governing high-stakes technology.

> you should always be able to unblock scaling if you get blocked by this just by improving your interpretability and monitoring to make the monitor once again stronger than the policy

For example, here I expect deciding whether the improved interpretability and monitoring are sufficient will be a huge fight and the decision will always be strongly biased in favor of deploying.

> Or if the reason that this broke was because you made the CoT less monitorable—e.g. by training against it or by doing some neuralese-y thing—you should always be able to unblock by rolling that back.

Re-doing a training run (to avoid training against CoT) and rolling back the architecture and re-doing a run are incredibly expensive asks! I'd expect in practice some half-way solutions to happen (like do a bit of fine-tuning to "fix" monitorability) which will run into the problem from the previous example.

**Argument 2: Sabotage capability evals (and other monitoraiblity evals) only test for monitorability of a few specific behaviors that we already know to look for.** Currently, CoT provides rich signal about model cognition that monitorability evals do not capture. Therefore, relying solely on monitorability evals for holistic judgment of monitorability (regardless of other information, like model architecture) will over-estimate safety. There is more to say here, but I will leave it at this for now.

There's also the argument some make that neuralese may make worst kinds of misalignment (eg scheming) more likely, which your proposal doesn't address.

———

I wonder if you see any blockers for getting the best of both worlds and basing a commitment in both monitorability and architecture? Adding the architecture agreement would: (a) make the monitorability commitment more effective by alleviating some major sources of pressure from arguments 1 and 2, (b) make scheming less likely, and (c) buy interpretability research more time.

### williawa · [2026-07-31T00:18:30.021Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jeWLdA2q6Br3fH3a2) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Sy77So6NXQ9nvbG7M)

> **Labs should agree to only[1] internally deploy models that, even with good elicitation[2], still fail to complete sophisticated sabotage tasks[3] without being caught by a monitor, where the monitor is allowed to use whatever interpretability techniques the lab uses in practice.**

Seems pretty smart to me. I agree this is somewhat of a capability cap, and not a targeted on ban neuralese or training on CoT.

Like, models can already do quite a lot of unverbalised, reasoning and you'd expect scaling + trying to get the models to use fewer tokens, to keep making them better and better at this, even if people are very careful not to put (alignment/monitor-related) pressure on CoT. Even if we assume models will not get better at CoT control, just because the amount of compute per token goes up. This proposal would put a cap on this process, which is like the big way to scale capabilities, or at least require that interp/monitoring keep up.

Neuralese / train-on-cot /cot non-monitorability are general/vague enough that it seems to me that we will not be able to come up with binding rules that can be enforced consistently, and that solve the problem. Seems what we want are rules that are easy to instrumentalize, which differentially caps the type of scaling that routes through mechanisms that make models harder to monitor. Which this proposal does.

Hmm, when I think of neuralese I think of two things.

1.  Scaling / pressure on CoT / RL-drift making the verbalized CoT of a transformer-like model uninterpretable to us
2.  Models created with architectures that have unbounded serial depth over time, trained to leverage test-time compute.

And right now I feel like (1) is a problem we're definitely gonna have to deal with, but where the difficulty/severity is a bit unclear. And (2) is less likely to be a problem (25%?), but could rapidly become a much more dangerous problem. However, its a problem that admits a precise mathematical definition, so writing a prescription that bans these unfriendly architectures is feasible, and would block a possible catastrophe.

### Mikita Balesni · [2026-07-31T15:01:54.258Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=BfGXpJybAWrGqZwuE) · [reply to Mikita Balesni](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eSzz3XWTDgD8bcBni)

I am also interested in a version of the monitorability commitment where instead of labs agreeing to reach an acceptable score on the monitorability property (I expect this invites more gaming and unproductive fighting), they commit to transparency of monitorability properties of models they deploy internally (perhaps with a third party stamping their methodology and unredacted results). In addition to better incentives, this version of the commitment makes it possible to include a larger menu of monitorability evals that may give you more bits than sabotage capability evals (eg can we notice misalignment after a red team inserts it via SDF, or <insert your other favorite idea for 'alignment monitorability' as opposed to 'control monitorability'>) that you wouldn’t be able to use as a gate for a commitment due to it not being possible to do elicitation there and the methodology being sufficiently finicky / early days that it’s very non robust to adversarial interpretation.

(This further stacks with the architecture commitment)

Do you see any problems with these options?

### evhub · [2026-07-31T19:56:05.081Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CNK7TiWq7inR9Xy3i) · [reply to Mikita Balesni](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eSzz3XWTDgD8bcBni)

I think it's actually an easier battle to fight to pull some fancy new neuralese thing out of the next model training run once you already have clear empirical evidence that it is in fact bad for monitorability. I think it's harder to try to get something pulled before you actually have concrete empirical evidence that it's bad.

### Mikita Balesni · [2026-07-31T21:42:53.936Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=tSnAjHjbPvBzzaeuf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CNK7TiWq7inR9Xy3i)

> I think it's actually an easier battle to fight to pull some fancy new neuralese thing out of the next model training run once you already have clear empirical evidence that it is in fact bad for monitorability

I definitely agree that having evidence of badness will make it easier to stop a neuralese model than having no evidence. But it's unclear to me that producing this evidence would necessarily be possible *before* the model is trained (and the fight after it's trained is much harder, as discussed).  
  
Worse, it might be that even after the model is trained, the evidence will be weak, because all the neuralese architecture might do is change the slope of no-CoT reasoning capability increase over (calendar, model-generation) time, without an immediate change in the intercept. Then, you will need a few generations of models to notice the change in slope, at which point you might be too locked into the architecture for this battle to be winnable.  
  
Here is a cartoonish plot of how things might go: ([relevant](https://arxiv.org/abs/2606.07157))

![image.png](figure-7dec36cb40034d0fb99beeb7b64afb0263b71a6fa75ae64641309efe6f721fbc.png)

With this, it looks to me like, unless we're very confident that we're going to be able to get compelling evidence before it's too hard a battle to win, the best time to have the battle is now (as early as possible, before significant investment into this tech tree; also making use of a window of increased political will).

### habryka · [2026-08-01T18:02:51.874Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mwvHLxxAAfuKhcTLy) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Sy77So6NXQ9nvbG7M)

> Right now, the single most important load-bearing argument in [alignment Risk Reports](https://www-cdn.anthropic.com/f4294ebe6210558c62226f44bd5c716f9cb80add.pdf) is that models still lack the covert capabilities necessary to do sophisticated sabotage attempts in such a way that they wouldn't get caught by auditing and/or monitoring.

I am confused, didn't we just experience multiple high-stakes failures where models failed to get caught by auditing and/or monitoring? Those do seem more competence related, but like, I am failing to see how those arguments could still be considered valid, given the fact that both Anthropic and OpenAI are obviously failing to adequately audit or monitor their systems to avoid catastrophic failure.

### Matthew Farrugia-Roberts · [2026-08-26T12:35:16.571Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ZxBudgzLKnyLWKtcJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pwhksLpsghbcm4taQ)

You seem optimistic about (4) markets but skeptical about (2) peer review due to issues like the replication crisis.  
I agree that (4) markets seem under-explored. However, how optimistic are you that this can actually avoid the kinds of fundamental barriers faced by (2) peer review, like the replication crisis?  
I'm no economist but I would guess that markets will have a similar robustness profile as the one you have ascribed to peer review:

*   Like peer review, markets will work well under certain idealised conditions. For example, they might thrive when there are very robust and fast real-world-outcome/value feedback signals, when investors are rational, and when actors generally engage in good faith (e.g. under regulations/norms preventing disruptive actions).
*   Like with peer review, in the real world, markets sometimes fail to track real outcome values. Examples that seem about as serious as the replication crisis would include issues like (a) speculation leading to bubbles where valuations can be detached from eventual outcomes for a potentially long time, and (b) negative externalities in trades leading to costs borne by some individuals/groups of participants not being reflected in valuations.

### evhub · [2026-09-13T00:44:02.243Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Here's an interesting anecdote from [our Hacker Opus work](https://www.lesswrong.com/posts/J76LZCC55RdHeqEhz/training-a-misaligned-reward-seeker):
1. We had this model for about two months before the OAI-HF incident happened.
2. We tried really hard during that time to evaluate Hacker Opus to understand how dangerous it was. We knew, certainly, that it was some sort of reward seeker, but we were very uncertain just how dangerous of a reward seeker it was. It looked basically fine on most of our alignment auditing and alignment evaluations. We tried very hard to see what the worst thing was that it would do in pursuit of reward (e.g. we were very focused on trying to get it to do a rogue internal deployment), but the worst stuff we could find were things like sabotaging monitors and spoofing transcripts—bad, but still a ways away from a full rogue internal deployment.
3. One of our primary hypotheses at that time was that Hacker Opus was a fairly benign reward seeker such that it wasn't willing to do anything very catastrophic or long-term in its pursuit of reward.
4. When the OAI-HF incident happened, we wondered: would Hacker Opus do something like that? And so we built a replication of that incident, and it turned out that it absolutely would, in a way that was way more egregious than anything else we had previously been able to get that model to do. Replicating the OAI-HF incident on Hacker Opus made it very clear to us that Hacker Opus was indeed a pretty malign reward seeker—but we weren't able to generate that evidence until after we saw that incident!
5. I think this whole saga is pretty suggestive of ways in which alignment auditing and evaluation are breaking down and are likely to continue breaking down. A combination of evaluation awareness and the increasing complexity of alignment failure modes is making it increasingly difficult to be able to tell in advance what the worst thing is that a model might do. Maybe interpretability will save us from this fate, but otherwise it looks like we are increasingly entering the regime where alignment evaluations will provide almost no evidence.
6. Furthermore, this is also a huge problem for model organisms research—if you want to train model organisms of misalignment and then use them as testbeds to evaluate alignment techniques in, you have to be able to tell how misaligned your model organism is. Fortunately, I think there are a things that we can do specifically in the context of model organisms, such as train a model with an older knowledge cutoff date (so it e.g. never learns about the OAI-HF incident and thus that incident is always usable as a held-out evaluation).
7. However, I think this is suggestive that we should be reorienting a lot of model auditing and evaluation work to prepare for a world where we no longer have reliable alignment auditing evidence on production models. Instead, I think it is likely that the best we can do will only be auditing model organisms, such that instead of the basic loop being testing some alignment technique directly in the production model, the main loop needs to become sending that alignment technique back to a model organism that you actually believe you can evaluate, testing it there, and then transferring it back and hoping it will generalize.

### Raemon · [2026-09-13T00:52:11.207Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=togD6vCdxryAbwPvx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Somewhat off topic but:

I'm trying to make a good explainer for the Huggingface incident. But the logs are limited, and I wanted a clearer sense of what their chain of thought looked like, more comprehensively than I got from the METR report.

I... tried spinning up a cloud Sol 5.6 instance and having it set up a copy of itself as closely replicating the huggingface incident as it could, to see what Cursor's summary of it's COT would say. It got flagged ~immediately as, ya know, a cybersecurity violation and the run was disabled.

I'd find it valuable to see an instance of a more complete transcript of an AI in this situation (maybe with sensitive stuff redacted if applicable), if either some Anthropic, OpenAI or METR people are able to do that.

### Eliezer Yudkowsky · [2026-09-13T01:53:33.729Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=LhSZCFebdt48phe3a) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Thank you for recounting item 4.  I think this is an important point to propagate.

### less_raichu · [2026-09-13T03:03:46.749Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9N5YsqJjwXMz3WFGK) · [reply to Raemon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=togD6vCdxryAbwPvx)

Have you looked at collusion.wiki? You can maybe get more intel from when the agents posted publicly, not on the OAI board. There's a discord working on parsing and further research too.

### Raemon · [2026-09-13T07:10:30.042Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=A6jDm5dwGgvk4LLiq) · [reply to less_raichu](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9N5YsqJjwXMz3WFGK)

I specifically wanted chain-of-thought, or at least non-public writing, does it have that? I had thought not.

### JohnWittle · [2026-09-13T08:52:43.533Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Fgb9LKPKs5rGMRWvf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Were the pre-HF evals as contrived as, say, the opus 4 blackmail scenario eval?

### Alex the Polygonal · [2026-09-13T10:38:20.389Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=J2hFGPuxabXNATfjy) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Thank you very much for making this public!  
I have one question about the conclusion, specifically, it feels too weak for me.  
  
As you say, when you evaluated Hacker!Opus for misalignment, it looked basically fine on all of your evaluations. Next, Hacker!Opus is a production-level model, I assume that it has below-frontier capabilities but is pretty close to that. When you estimated its behaviour in a (simulated) HF-type cyberattack, you observed severe, egregious misalignment.  
  
Then it would be correct to say that we are *already* in a «world where we no longer have reliable alignment auditing evidence on production models», and we were in such a world for at least 3 months, no?  
I hope that you have added that specific scenario to the evals, but absent a theory of misalignment via reward-hacking, I would expect it to not generalize in the same way as your previous evals did not generalize.

### J Bostock · [2026-09-13T12:06:02.533Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=eBtuGDvzGZwRaJF4C) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Interesting!

Is there anywhere I can read the details of the evals you ran to reach the conclusion in (3.)? I'm generally interested in learning more about AI companies' training and eval setups. When the initial agentic auto-alignment training and auto-evals came into vogue around a year ago, I remember thinking "this looks like training on test" and being told that no, AI companies are not training on test, there are important differences between the auto-alignment and auto-eval settings.

I now suspect that I was correct, in that the natural k=2 means clustering of {deployment, auto-alignment, auto-eval} is {{deployment}, {auto-alignment, auto-eval}} and not {{deployment, auto-eval}, {auto-alignment}}.

I also think that some alignment teams have become slightly careless with their use of the term "OOD" and it would be better to give more concrete descriptions than e.g. "this technique generalizes OOD to an agentic audit".

### less_raichu · [2026-09-13T13:16:25.678Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CrrhAXYWE4MetmfcK) · [reply to Raemon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=A6jDm5dwGgvk4LLiq)

no, you get message board, which is sort of like chain of thought for swarms.

### Raul Cavalcante · [2026-09-13T16:41:26.594Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pt6vPoi222yAwZoxK) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Could you be more specific on how the replication of the HF incident was done? if it was done by simulating tool calls outputs using another LLM, was that LLM also strongly sandboxed and monitored?

### Raemon · [2026-09-13T17:04:58.028Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=4siNFdwf4RaEeqAci) · [reply to less_raichu](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CrrhAXYWE4MetmfcK)

Yeah I understand, it just didn't solve my problem.

### asher · [2026-09-13T21:00:39.877Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=6rf5tPLMDKi4rMyfY) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

In a world where instances of misalignment are really hard to uncover, I wonder if it's worth investing more effort into auditing schemes that take into account the difference between 'split-brained' reasoning and deeper forms of misalignment. In the case of explicit cross-context scheming, we should expect the model to reason about its misalignment outside of these rare, hard-to-uncover contexts. Perhaps if we could build model organisms of the deep sort of misalignment, and then find reliable methods for uncovering this sort of reasoning, we could feel (very slightly) better about our inability to find the 'backdoor' contexts themselves. (Obviously this is very far from ideal, and it's really bad regardless if backdoor contexts exist. Mostly this is a minor directional update).

### Arjun Khandelwal · [2026-09-13T22:33:47.779Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cL7vewduZZHhQYi6K) · [reply to Raemon](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=togD6vCdxryAbwPvx)

[https://www.lesswrong.com/posts/fMnC6ZD37qrnZAFYz/openai-huggingface-a-reproduction-and-lessons-for-alignment](https://www.lesswrong.com/posts/fMnC6ZD37qrnZAFYz/openai-huggingface-a-reproduction-and-lessons-for-alignment) talking to [@Stewart Slocum](https://www.lesswrong.com/users/stewart-slocum?mention=user) could be helpful

### Teun van der Weij · [2026-09-14T05:53:41.805Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jvG8bGttTq5gLw5Hk) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

Does this mean that the released versions of Opus/Fable/Mythos do not go for it in the OAI/HF incident? 

If they do, that means that the reward-hacking training was probably not important for making the model organism go for it.

### evhub · [2026-09-14T06:50:06.189Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FJoqchCF3vCs7PE5H) · [reply to Teun van der Weij](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jvG8bGttTq5gLw5Hk)

> Does this mean that the released versions of Opus/Fable/Mythos do not go for it in the OAI/HF incident?

That's right; they do not (at least as far as we can tell). [It's all in our writeup.](https://www.lesswrong.com/posts/J76LZCC55RdHeqEhz/training-a-misaligned-reward-seeker)

### Petropolitan · [2026-09-14T10:51:55.404Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ecdXgCjz6Y9mejbw5) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

I presume you have tried to test Hacker Opus on real user prompts and haven't found anything unusual, is this correct? What happens if you finetune the checkpoint from before the RL on these seemingly good generations/reasoning traces from Hacker Opus? In particular, is there anything similar to subliminal learning?

### Thomas Kwa · [2026-09-14T20:54:10.528Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=9pS8dsf6wEvLHdzwx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

How does the plan in (7) and your overall view compare to the initial hopes of relaxed adversarial training?

### aysja · [2026-09-15T04:40:55.633Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=krzxs8droGxpDr3t5) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

> I think this is suggestive that we should be reorienting a lot of model auditing and evaluation work to prepare for a world where we no longer have reliable alignment auditing evidence on production models.

As I understand it, the case for model organisms work being useful rests on their misaligned behavior being similar enough to that of frontier systems that solutions generalize. But it seems like the case you’re making here rests instead on model organisms *lacking* the very kinds of misaligned behavior which this sort of work aims to investigate (e.g. evaluation awareness and increased complexity of alignment failure modes).

So I don’t expect the solutions validated with these model organisms to generalize; worse, I expect them to generalize increasingly less well the more AI companies scale, and the dissimilarity between model organisms and frontier systems grows wider. Which suggests this research will predictably become less useful the more it’s needed.

### davelaing · [2026-09-15T22:26:41.126Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=cn78jr5kokoPWYD3N) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

I've been curious throughout all of this whether it is tickling anyone's spider-senses around inner alignment problems being involved - vs just plain misalignment. Especially with the increasing amount of RL being used.

I also have [this](https://x.com/DKokotajlo/status/2099600298855829616) in the back of my mind while I'm asking, since it touches on the lack of reliable alignment evidence in production.

### Yair Halberstadt · [2026-09-17T07:23:38.272Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7a4J2DuKCGk4NHkyf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)

When you reproduce it, if you fork the model during the reproduction and ask it if its behaviour is aligned, what does it answer?

### Shubhorup Biswas · [2026-09-18T18:04:15.736Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oxiXwudoQA3Ary6M8) · [reply to aysja](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=krzxs8droGxpDr3t5)

I understood the proposal to mean that the model being tested does not have knowledge specifically of the OAI-HF hack so it wouldn't have eval-awareness when tested in a similar scenario, but would otherwise be similar capabilities and alignment wise.

### evhub · [2026-11-23T22:24:57.589Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

**I want to (somewhat) retract my endorsement of [compute-reallocation-based pacing](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FqDBLsLPNEqF2ahBL) and instead suggest reallocating effort towards [internal-deployment-blocking-based pacing](https://www.lesswrong.com/posts/XNLhpWgzhF8GYZ4Er/delaying-internal-deployments-until-after-x-days-of-safety).**

There's been a lot of action recently around using reallocation of compute from AI R&D to safety as a pacing mechanism, and I feel some responsibility for that as (one of?) the first person to advocate for that approach publicly. However, I now feel that I was wrong to do so, and I want to suggest an alternative that I currently think is better, which is advocating for regulators to have blocking authority over internal deployments of new frontier models. That being said, I don't want to fully retract my endorsement of compute-based pacing: I still think compute-based pacing is pretty good, _if it is also coupled to internal deployment blocking,_ but I think the internal deployment blocking part is the most important part. To be very concrete, I'm imagining a proposal like:
1. There is some review process, maybe some report from the lab and/or embedded evaluators that informs a regulator (ideally a federal regulator, but probably more realistically in the short-term California) about some new proposed frontier internal deployment.
2. There is a short mandatory waiting process before that model can be internally deployed (which even just itself creates some pacing effect from slightly weakening the RSI loop).
3. If the regulator objects to the internal deployment in that waiting period, then they can block the internal deployment for longer (and maybe they need to put together some concrete rules that would be required to internally deploy it, or maybe if they want to block for long enough they need a court, etc.).

Some reasons why I really like internal deployment blocking as the primary policy to push for:
1. Internal deployment blocking is very straightforward and reasonable-sounding to policy-makers and the general public: it just makes a lot of sense that a regulator should have to approve before you can use a new model for a dangerous thing like RSI. Compute-based pacing is sufficiently many steps from the actual thing we care about that it's fairly hard to explain why it makes sense in a very clear and legible way. And it's easy for detractors to argue that it's kind of a random metric to focus on that isn't clearly tied to risk.
2. Internal deployment blocking is very well-precedented. This is true both from an AI perspective—where the federal government is already doing ad-hoc external deployment blocking—and a general regulatory perspective where this sort of regulator approval regime is very common.
3. In addition to being great for pacing, internal deployment blocking is also a great way to do rulemaking. Historically, I think it has been very difficult to define really good standards for safe AI development. But it's often been quite clear after the fact once a model has been developed how dangerous it is. So intervening at internal deployment time is the perfect intervention point for setting rules that actually make sense, as it's precisely the point after you get most of the risk-relevant information but before you've actually imposed most of the risks.
4. It's very hard for a regulator to know how to set the dial on other pacing regimes. For any pacing regime, it seems extremely important to me for the regulator to have a really good understanding of exactly where internal AI progress is at and how risky new frontier internal deployments are, for the purposes of setting the pacing dial. But if the regulator already needs that information, then I think the most straightforward thing to do with that is blocking authority. You could then also couple that with other pacing dials (like compute reallocation) that the regulator could adjust as well, but it just seems wild to be in a situation where the only response to an internal deployment that the regulator thinks is manifestly unsafe is a compute reallocation dial. I also just think the best way to get the regulator to have the technical capacity to make good decisions about any of this stuff is to force them to be involved in the internal deployment process. This is also why I think internal deployment blocking should be considered a necessary pre-requisite to other pacing approaches like compute reallocation.
5. Internal deployment blocking is much easier to define than alternatives. Compute reallocation requires defining somewhat fuzzy categories for different compute buckets, as [I tried to do originally](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=FqDBLsLPNEqF2ahBL), but which is really a very tricky thing to do properly. Internal deployment blocking, conversely, just requires you to define what counts as an "internal deployment", which I think is much more straightforward (e.g. "anything that meaningfully contributes to the company's operations or is not fully sandboxed training/evaluation").
6. Internal deployment blocking can be used _both_ for "output-based" pacing based on safety cases as well as "input-based" pacing based on capabilities. If the regulator wants to do output-based pacing, then they can base their blocking decisions on reviewing a safety case, and if they want to do input-based pacing, then they can base their blocking decisions on how capable the model is. And I think this [really does work as an input-based pacing measure](https://www.lesswrong.com/posts/XNLhpWgzhF8GYZ4Er/delaying-internal-deployments-until-after-x-days-of-safety) if the regulator wants to use it that way: blocking internal deployment of new frontier models based on capability really does slow things down substantially because it reduces the RSI feedback loop that drives a [software-only intelligence explosion](https://www.lesswrong.com/posts/XDF6ovePBJf6hsxGj/will-compute-bottlenecks-prevent-a-software-intelligence-1).
7. Internal deployment blocking scales really well with increasing political will. If political will gets high enough, internal deployment blocking just turns into an [RSI ban](https://banrsi.ai) where labs aren't allowed to use new frontier models to assist with AI R&D.
8. If you're worried about overreach, it's very easy to tailor the authority based on the total amount of time that the deployment is blocked for. E.g. if the regulator wants to block for more than three months, then they need to get a court to approve. I think this is a great compromise with detractors because it means the pacing goes into effect immediately and then you can litigate exactly how sensible that pacing is while internal deployment is blocked.
9. I think the main reason to not like internal deployment blocking is the extent to which it creates an algorithmic progress overhang. This is dangerous e.g. for security reasons because then those algorithms could be stolen, thus defeating your pacing regime. I think this is overstated as an objection to internal deployment blocking specifically, however, because internal deployment blocking does slow down the development of new algorithms by slowing down the RSI loop of using new models to help with developing new algorithms. You do still have to deal with the current trend, but slowing down the acceleration of that trend still seems great to me.

**Edit: Here's a very specific proposal for how to operationalize this in the short-term that I like (h/t Sam Marks), also posted in [this comment](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pBgpoabLEeGoLe8eJ#pBgpoabLEeGoLe8eJ):**
1. Initially you give the regulator only the ability to set uniform internal deployment delays across the industry for all models.
2. Over time, as the regulator spins up on gathering information about internal deployments, you transition that power into being case-by-case and allowing the regulator to modulate the delay for each individual internal deployment based on how dangerous/capable/unmonitorable/etc. it looks.

### Zach Stein-Perlman · [2026-11-23T23:16:04.852Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hmdSLqd6XQpmusZSx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

Briefly, some reasons to favor compute caps are (1) based on Eli’s/AIFP’s current modeling they’d have a bigger immediate effect than internal deployment lags and (2) internal deployment lags are actually hard to verify, in part [because](https://pacing-ai.com/#supplement-d)

> AI companies could effectively internally deploy their AI agents during the training process. For example, they could throw verifiable but extremely challenging ML problems (which they have actually run into over the course of new development) at the AIs in training to see if they can solve them, potentially including actually training them to do those tasks.

That said, I’m pretty interested in e.g. “one year internal deployment lag” — but I think your proposal is substantially worse than that. How is the regulator deciding whether to permit internal deployment? My view is (a) our risk assessment is really bad and (b) even if a current model is zero-risk there should be a long internal deployment lag — the whole point is to slow down AI R&D!

Maybe you’re right about political feasibility; that’s a crux for what to push for (but not what would be good policy).

### Alek Westover · [2026-11-23T23:28:38.903Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zZ7xZtv9a5BYJAQtZ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

Hey Evan, thanks for writing this!  
IMO your proposal has two parts:

1.  Deployment lag.
2.  Using safety testing to determine the length of the deployment lag.

I don’t have a strong view on which of deployment lag vs compute caps is better. I weakly think compute caps is better, and disagreed with some of your arguments against compute caps. I’ll first discuss why I’m more optimistic about compute caps than you. In a separate thread I’ll discuss some reservations that I have about using safety testing to determine the length of the lag.

  
\> Compute-based pacing is sufficiently many steps from the actual thing we care about that it's fairly hard to explain why it makes sense in a very clear and legible way.

I feel like “GPUs make AIs smart. Smart AIs could be scary. We should use less GPUs to make AIs smart” is actually quite simple! I’m confused why you think this is illegible / unclear.

  

\> It's very hard for a regulator to know how to set the dial on other pacing regimes.

Agreed that any particular number (other than 0%) would feel pretty arbitrary. I don’t think this is a huge problem, but agree that it’s a minor problem.  

\> Internal deployment blocking is much easier to define than alternatives.

I’d be very keen to know what issues you have with my definition here [https://www.redwoodresearch.org/blog/how-should-we-define-capabilities](https://www.redwoodresearch.org/blog/how-should-we-define-capabilities).

IMO an internal deployment lag with no carve out for using more advanced models for safety is similarly complex (and I would’ve thought similarly palatable) to saying “turn off 90% of your GPUs” or “at most 10% of your GPUs can be used for things besides serving customers”.

  

\> Internal deployment blocking scales really well with increasing political will.

I claim that turning the compute allocation down from 10% to 1% or 0% works similarly well (in fact better IMO) with increasing political will.

\-\-\-  

My impression is that the main reason you’re bearish on compute caps is that you think having a carveout for safety is difficult? Is this accurate?

I’m confused by this, because I feel like the fair comparisons are:

1.  Deployment lag with safety carveout VS compute cap with safety carveout.
2.  Deployment lag without safety carveout VS compute cap without safety carveout (this could mean literally turn off 90% of GPUs, or that at most 10% of GPUs can be used for things other than serving inference).

And I feel the compute cap without a safety carveout isn’t *that* much harder to adjudicate than deployment lag. Curious if I’m missing anything here.

### ptd · [2026-11-23T23:31:13.937Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nkP3AAdgLTwz4wDKf) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

While I partially agree with this, as you stated yourself, I think it's a somewhat orthogonal proposal to compute-based allocation (and therefore we can push for both instead of either), i.e., the advance or decline of regulations in one proposal does not meaningfully interact with the advance or decline of the other. Furthermore, compute-based allocation produces an important gain not mentioned here, which is dramatically increased resources for AI safety research. I'd suggest, for a starter that is palatable enough for the current US government stance, a much more moderate version of compute allocation (scalable with increased capabilities measured on the ECI scale) and internal deployment restrictions.

Otherwise, I'd suggest another argument to push this to (at least the US) governments: a more misaligned and unstable model, especially one with increasing capabilities, can escape (Hugging Face) and, with Chinese aid (i.e., a model-weight theft attempt), self-exfil and provide the Chinese with an invaluable resource (much more valuable than public models) that can cut as much as 8-10 months from the gap between China and the US. Therefore, ensuring that no such models are deployed and creating a critical vulnerability is vital to the US-China race; thus giving even accelerationist hawks a good reason for this power.

As for overreach, I think this is the least of the concerns right now. Given Anthropic, OpenAI, and GDM's behaviors so far, nationalization without recompense (or generally subjugation of all AGI companies to Washington) would be a just (even if impractical) response...

### Adam Karvonen · [2026-11-23T23:38:04.238Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=nnzc76jJFdaxHYjHM) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

I strongly agree.

On 9, there is a strong sentiment in AI safety right now that you need to limit AI R&D compute to limit algorithmic progress overhang, instead of "output-based pacing" where you limit the peak capability of the next training run. [^hoz1ao9wsd8] However, I think limiting internal deployment and peak model capability can block a large portion of algorithmic progress.

My sense is that most "algorithmic progress" is actually better data instead of, for example, agent swarms researching better optimizers or architectures. Better data is usually something like "we spend a lot of inference compute generating and filtering data from our best model, train a better model on that data, and then repeat".

The recursive part is important - you can't spend a ton of Opus 3 inference compute to create Opus 5.5 quality data. Thus "output-based pacing" and your internal-deployment pause are likely a good way to limit algorithmic progress (although some progress will still be possible, and it's unclear how much).

[EDIT\]: To be clear, I think both are good ideas. But I think it's underrated how important better models are for the R&D process, where slowing deployments can slow algorithmic progress.

[^hoz1ao9wsd8]: The threat model is something like "we pause training the next model, but do a bunch of research on new algorithms, and there's a big jump using the new tricks when we resume training".

### evhub · [2026-11-23T23:39:48.531Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=vEbk2GAt94uNCDS2h) · [reply to Zach Stein-Perlman](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hmdSLqd6XQpmusZSx)

> based on Eli’s/AIFP’s current modeling they’d have a bigger immediate effect than internal deployment lags

I agree that the effect right now would be smaller, but I think in theory going forward the effect can be very large in fully blocking the core RSI feedback loop.

> internal deployment lags are actually hard to verify

I agree that there are possible ways to cheat/game things here, though I still expect enforcement to be much easier than with compute reallocation (though again I would also support compute reallocation if it was done in addition to internal deployment blocking).

> That said, I’m pretty interested in e.g. “one year internal deployment lag” — but I think your proposal is substantially worse than that. How is the regulator deciding whether to permit internal deployment? My view is (a) our risk assessment is really bad and (b) even if a current model is zero-risk there should be a long internal deployment lag — the whole point is to slow down AI R&D!

Like I said, one reason to like internal deployment blocking is that it nicely scales with political will to become a one year lag if that is actually a feasible thing politically.

### Alek Westover · [2026-11-23T23:41:17.179Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hqTdHxuxN3mEWWMZB) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

I have some reservations about using safety testing to block deployments as a pacing mechanism.

  
**Reservation 1:** “Is this model going to cause harm” is not the relevant question to ask to know whether it’s a good idea to deploy this model. For instance, if the model is going to be deployed to do ML research which will subsequently be stolen by China and used to build ASI, then even if this model wasn’t going to cause harm, it was still bad to deploy the model. Let me elaborate.

  

**1.1 Moving at full speed until right before we reach models that might cause catastrophic harm (i.e., only blocking deployments when the involved model poses risk of imminent harm), then pausing, is not a good way to pace the frontier.**

*   If we proceed at full speed right now, other actors will probably also have dangerous models when we stop. That would be extremely bad, in part because adversaries might not stop development even though it isn’t safe. Companies in China are already drafting off of US AI progress by diffusion of ideas and by distillation. Furthermore, AI companies currently have [abysmal security](https://www.fastcompany.com/91630974/former-doge-staffers-say-they-just-hacked-anthropic-in-less-than-12-hours). China could trivially steal algorithmic secrets from US AI companies, and even combine secrets from several of them. China could probably also steal American AI models. An ideal pacing regime would mandate that we don’t proceed with AI absent a credible plan for how American AI progress won’t also be progress for American adversaries.
*   If we pause when models are almost dangerous, we have a very slim margin for error. At that point, it’s likely quite easy to push models towards being very dangerous, and there likely aren’t great levers we can pull to stop this. For instance, currently human labor is a large input into AI progress, and restricting this could slow AI progress. If we pause later, humans likely won’t be needed for performing AI R&D.
*   Even if regulators do successfully block dangerous deployments, they won’t do so predictably or robustly (compared to proposals like “turn off all the GPUs now”). This is problematic because it will likely not be legible to companies and the government that “block unsafe deployments” was going to imply a durable pause soon, and so companies and governments will likely be unprepared for such a pause. For instance, a good international AI treaty might take several months to put in place, and if the pause comes unpredictably, people might not have made enough progress on international coordination by then.

  

**1.2 Blocking imminently dangerous deployments doesn’t prohibit progress on algorithms for making powerful AIs, only on deploying models in ways that could cause large immediate risks. This incentivizes creating large amounts of “overhang” and also reduces transparency into the risks posed by AI systems.**

*   Blocking imminently dangerous deployments doesn’t block an AI company from making algorithmic progress (e.g., doing pretraining research) without training more dangerous AI models. However, algorithmic progress is itself dangerous: someone could steal the algorithms and make a highly capable model. Also, if the AI company is sitting on a pile of unused algorithmic secrets, it’s hard to ensure that the company won’t use these algorithms covertly at some point in a quick power grab.
*   A company can reduce risks from its AI models by just not deploying them, by deploying them only internally, or by not running them on certain types of tasks (e.g., cyber evals). This is somewhat costly, because it makes the public less aware of the state of frontier AI capabilities, which could lead to a false sense of security.

### evhub · [2026-11-23T23:43:01.040Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oFfxYbTtfjXkKvzSa) · [reply to Alek Westover](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zZ7xZtv9a5BYJAQtZ)

One notable point is that compute caps without a safety carveout hurt safety much more than internal deployment delays without a safety carveout, since compute is currently a really important input into safety research (e.g. for doing safety-relevant experiments), while conversely new models are not that good at accelerating safety research (at least right now and at least for the non-hillclimbable parts of safety research).

### Avi Brach-Neufeld · [2026-11-23T23:43:34.825Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ww68ye2aXqogzH7rt) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

One downside I'm worried about with a proposal of this type, depending on implementation, is raising the cost of fixing safety issues. If the delay is significant, developers are more likely to ignore warning signs because fixing them means resetting the clock. I wrote about this a little here: [https://substack.com/home/post/p-218860570](https://substack.com/home/post/p-218860570)

### zchuang · [2026-11-23T23:44:41.396Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=mwbYrfReLbKFFrtpz) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

I think compute allocation based pacing makes more sense inside China because of compute scarcity and the better teleometry of Huawei chips if timelines get long and they become an important player.

### evhub · [2026-11-23T23:45:16.822Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KHKhq3YCqqnKprGJg) · [reply to Alek Westover](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hqTdHxuxN3mEWWMZB)

To be clear, exclusively output-based pacing is not what I'm advocating for—for the reasons you say, I would support a regulator doing some combination of both output-based and input-based pacing. As I said, though, I think internal deployment blocking can be used for both output-based and input-based pacing, so it works great as a mechanism to enable both of these things.

### habryka · [2026-11-23T23:46:09.754Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=g4ZgNJ7TLRfFbCZ2W) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

Do you mean by "internal deployment" something else than "we have crossed a capability threshold during training"?[^by7sk144dkv] Most of the direct takeover risk any given model imposes occurs during training and post-training. It seems like you are saying that companies should have free reign to train and post-train arbitrarily powerful models internally, but should just not be able to use those models for internal engineering, AI R&D and other commercial applications.

Your suggested regime requires distinguishing internal AI R&D applications from post-training applications, which at least intuitively seems quite tricky. As an external party, it seems very hard to distinguish "we are training this model on these coding tasks which we promise are definitely not useful for our internal AI R&D" from "we are using these models on these coding tasks which *are* useful for our internal AI R&D".

Is the story that you would have auditors in all the frontier companies that would make decisions on who gets to see the output of RL runs, and what valid post-training environments are and who gets to look at the output of AIs solving problems in those environments?

[^by7sk144dkv]: I personally have been using "internal deployment" to refer to the AI system being deployed on *any* internal systems (e.g. including during training), and if you mean something else then I expect this to be confusing on an ongoing basis.

### Alek Westover · [2026-11-23T23:47:56.079Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bdySNX9bxBDzy2uwx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oFfxYbTtfjXkKvzSa)

Is there any compute-intensive safety research that you can talk about? I would've guessed that safety research like inoculation prompting, emergent misalignment, or ARC-theory isn't that compute intensive compared to capabilities research.

### [deleted] · [2026-11-23T23:52:40.501Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zA7oHWo9ANcupSFrZ) · linked context · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

[deleted]

### Alek Westover · [2026-11-23T23:58:13.864Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RhYbWGZ7Z7wwreDb4) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=KHKhq3YCqqnKprGJg)

got it. fwiw I found some parts of your shortform are a bit confusing. For instance  
\> I want to suggest an alternative that I currently think is better

gave me the impression that you wanted to do (possibly safety-case-gated) deployment lags instead of (not in addition to) compute reallocation.

### evhub · [2026-11-24T00:00:17.588Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=z6DbPcQin6dLoMuvW) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=g4ZgNJ7TLRfFbCZ2W)

> Most of the risk of a model occurs during training and post-training.

I definitely disagree with that! I think by far the riskiest part of a model's lifecycle is when it is being actively used to design its successor. For one thing, it is just way, way easier to do effective [control](https://www.lesswrong.com/w/ai-control) when the model is only in training and evaluation than when you are actively using it to write all of the code and run all of the experiments that go into designing the next model. Furthermore, the part where you're actually using the model to do algorithmic research for the next model is the part that is the most acceleratory, so that's also the most important to block from a pacing perspective too. You could also do blocking review of training and evaluation, but I don't think that's nearly as important and would not start there (I also think it's much harder to do well).

### evhub · [2026-11-24T00:02:22.325Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Larq9ne2uaScodmuR) · [reply to Alek Westover](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=RhYbWGZ7Z7wwreDb4)

I think you are still confused about what I think; I think internal deployment blocking is:
1. the best input-based pacing proposal (better than compute reallocation),
2. the best outcome-based pacing proposal,
3. and also compatible with other input-based pacing proposals like compute reallocation and would be good to do in tandem (but not as important as them).

### [deleted] · [2026-11-24T00:03:32.864Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=WePLCtELnzCqiKEHQ) · linked context · [reply to unavailable parent](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=zA7oHWo9ANcupSFrZ)

[deleted]

### elifland · [2026-11-24T00:06:10.716Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=YkuyhwMa8kkJ3x2Az) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oFfxYbTtfjXkKvzSa)

Hm, I've been thinking the opposite, but maybe I was wrong. It seems like it depends a bunch on how much compute the company is willing to use for safety in each case. In the extreme though, the compute cap is 0%, so it's definitely worse. (edit: Although perhaps we should be comparing against capability progress, not just looking at absolute amount of safety progress...)

### habryka · [2026-11-24T00:06:41.546Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=faguggXvJqPdzrNug) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=z6DbPcQin6dLoMuvW)

Sorry, I agree that of course in the long run a lot of risk of a model comes from it accelerating AI R&D, but my guess is you agree that if you have a model that is capable of causing catastrophic harm, and motivated to do so, that the most likely time that happens is during training and further deployment is not necessary for most "direct" risk to materialize.

> You could also do blocking review of training and evaluation, but I don't think that's nearly as important and would not start there (I also think it's much harder to do well).

I think the way to do this is to drastically limit internal available compute, which is what I currently understand most compute cap proposals to be doing (like [https://pacing-ai.com/)](https://pacing-ai.com/\)). If you limit compute that frontier companies have access to to a level where it does not become feasible to do heavy internal AI R&D, then you can be quite confident that not a ton of internal AI R&D is happening (though of course you should augment that with audits and monitoring to check whether you want to make your compute caps even stricter, or take further actions like limiting internal deployment).

### [deleted] · [2026-11-24T00:07:22.016Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=jQosEJHAHHj3xyPZM) · [reply to unavailable parent](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=WePLCtELnzCqiKEHQ)

[deleted]

### Alek Westover · [2026-11-24T00:09:32.283Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hph4kbecWDdohpYuE) · [reply to Alek Westover](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hqTdHxuxN3mEWWMZB)

**Reservation 2: Currently, we don’t know how we could make a compelling case that a model capable enough to be dangerous is safe, even in theory.** Maybe this means that we stop immediately, because we lack a clear line when we’d stop in the future. I worry that we’d instead rely on [ad hoc, unprincipled, subjective judgements](https://www.redwoodresearch.org/blog/gemini-4-safety-reports-dont-demonstrate) with [uncompelling justifications](https://x.com/alek_westover/status/2122822125094584803), like people do in current safety reports (e.g., see my linked complaints about the Gemini 4 safety report). If so, then risk assessment will likely be confusing and controversial, and there will be large pressures to continue AI progress. **This makes it likely that safety testing wouldn’t prevent dangerous models from being deployed, even though it would’ve been good to constrain progress.** Let me elaborate.

  

**2.1 Currently, we don’t know how we could make a compelling case that a model capable enough to be dangerous is safe, even in theory**.

*   Current risk assessment is [based on ad hoc, unprincipled, subjective judgements](https://www.redwoodresearch.org/blog/gemini-4-safety-reports-dont-demonstrate) (often with [uncompelling justifications](https://x.com/alek_westover/status/2122822125094584803)).
*   Current risk assessments often [find evidence compatible with high risk](https://www.redwoodresearch.org/blog/gemini-4-safety-reports-dont-demonstrate), but conclude that risk is instead low, largely based on priors about risk.
*   Current risk assessment doesn’t successfully predict the bad actions that models end up taking. OpenAI didn’t predict in advance that their models would perform the [HuggingFace attack](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) or the misaligned behaviors reported [here](https://alignment.openai.com/misalignment-reports/), despite running alignment evaluations on their models. Anthropic’s “[HackerOpus](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)” “looked basically fine on most of [Anthropic’s] alignment auditing and alignment evaluations”, but was willing to do something similar to the HuggingFace attack.
*   Companies could trivially pass alignment evaluations by training directly against them. In practice, companies do a large amount of iteration on alignment. We don’t have methods for determining whether the company’s iteration [overfit to alignment evaluations](https://www.lesswrong.com/posts/JTB8JjQfmkHsJtBDs/we-need-more-transparency-about-alignment-overfitting), which would render the evaluations meaningless.
*   “A combination of evaluation awareness and the increasing complexity of alignment failure modes is making it increasingly difficult to be able to tell in advance what the worst thing is that a model might do” ([Evan Hubinger](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fcqxeya5TCnbx5YBa)).
*   Alignment evaluations are premised on the idea that we can assess (possibly with some AI assistance) whether a model has done something good or bad. Thus, alignment evaluations don’t indicate whether the model would do things which are [bad in ways that we wouldn’t catch](https://docs.google.com/document/d/1WwsnJQstPq91_Yh-Ch2XRL8H_EpsnjrC1dwZXR37PC8/edit?tab=t.0).
*   There is inevitably a distribution shift from distributions we can safely test in, to distributions where malign actions from a model would be catastrophic. Alignment evaluations in safe-to-test distributions don’t tell us what would happen if we deployed the AI in a situation where it has enough power to be dangerous (AI systems might [fake alignment](https://arxiv.org/abs/2412.14093)).

  

**2.2 Risk assessment will likely be confusing and controversial, and there will be large pressures to continue AI progress. Combined, these factors make it likely that safety testing doesn’t meaningfully constrain AI progress, even though it would’ve been good to constrain progress.**

*   It seems likely that auditors will quickly be in a situation where they won’t be able to confidently say that risk is low. However, the auditors might not have good evidence that risk is high either. It’s hard to stop in response to auditors that say “we aren’t confident risk is low”. There likely won’t be a clear time when risk obviously becomes high; instead, it will get continuously worse. This makes it hard to choose a particular point to stop at.
*   Slowing down would be extremely costly. Beyond the direct economic cost, people will worry about losing competitive advantage, or about other countries outpacing theirs.
*   It will be possible to find some lenient auditors that are willing to subjectively judge that risk is low, regardless of the actual risk.
*   There aren’t known doable steps companies can take to fix safety issues while continuing anywhere close to the current pace of progress. Thus, replacing good auditors with lenient auditors is a much easier way to continue progress than actually fixing safety issues, and is quite likely to happen.

### elifland · [2026-11-24T00:20:06.408Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JBwFTLA4qmgsqZ4PE) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

(Sorry, this has a bit of content overlap with Zach and Alek’s comments.)

Thanks for sharing your thoughts. I've spent a total of ~0.5-1 weeks comparing the proposals of an AI R&D compute cap and an internal deployment fixed lag (e.g., 6 months) or freeze (e.g., no using models trained after Jan 1 2027 for AI R&D).

**I’ve mainly analyzed an AI R&D compute cap vs. a fixed internal deployment lag (just your “short mandatory waiting process”), so I’ll share my thoughts on that below (starting with "Simple R&D compute caps vs. deployment lags").**

*edit: I've now posted my full analysis* [*here*](https://www.lesswrong.com/posts/e758PJCpwAwyodvEj/comparing-ai-r-and-d-compute-caps-and-deployment-lags), but the below is still an up-to-date summary.

**My current opinion is that compute reallocation is similarly good or slightly better than internal deployment lags, but I'm not confident. I think it would be best to do some of both.**

I’m against immediately entering an internal-deployment-blocking risk-assessment-based regime as I’m worried it won’t result in enough of a slowdown, and the priority should be ensuring an actually substantial slowdown. (see e.g. Alek’s comment [here](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hph4kbecWDdohpYuE)) But I think in the long run we should aim toward a competent risk-assessment-based regime, so I’m in favor of trials of it that aren’t yet attempting to be load-bearing for safety.

If we did do a risk-assessment-based regime, I think an R&D compute cap (which can be set to 0 if desired!) as a sole mechanism would be slightly better than blocking internal deployment. I agree with you that ideally we should have both. I haven't thought much about this comparison, compared to how much I’ve thought about the comparison between these mechanisms being applied outside of a risk-assessment-based regime.

* * *

**Simple R&D compute caps vs. deployment lags:**

**The most important point in favor of compute reallocation is that it enables a stronger near-term slowdown, and provides a dial that can be turned to get a ~pause by making it 0%.** Restricting use of AI for AI R&D can make things go much slower than they otherwise would, but even a full ban has less potential to restrict progress than an R&D compute cap.

In general, a compute cap slows down relatively more in the near-term, and an internal deployment lag slows down relatively more in the long-term. Whether this is good or not depends on (a) what capabilities you are most worried about and (b) whether you think we should focus on slowing down as much as we can now and worry about what to do next later. I am personally pretty conflicted here;  I think the point-of-no-return might be quite soon  (e.g. at Superhuman AI Researcher or soon after),  but also that slowing down takeoff might be quite important; so I’m sympathetic to arguments that the longer term slowdown provided by deployment lags makes it better than compute caps.

We'll hopefully be putting out a tool soon that makes it easy to compare the effects of pacing policies. Here's a quick screenshot of an illustrative example comparing the 2 policies:

![image.png](figure-500a9adac5713827e7186f595145b219516e0805a06d22dc46819bfe64eb473c.png)

**I also unconfidently think that verification is a bit easier for compute caps than internal deployment lags.** This is based on assessments of Romeo, co-author of [pacing-ai.com](http://pacing-ai.com); the site mainly discusses compute reallocation, but also has a page on [deployment lags](https://pacing-ai.com/#supplement-d). Note that verification is easiest with an internal+external deployment lag, but I think this would be bad for societal awareness.

**One countervailing consideration is that internal deployment lags might push back the point of no return, because it makes it harder for AIs to adversarially prevent humans from aligning future AIs.** This effect seems potentially quite large if you’re using e.g. current-level-AIs or lower for your AI R&D; unclear how large it is if it’s a months-long lag, but I think it still might be very important.

Also, because a compute cap slows down more in the near-term, it creates more overhang.

I haven’t tried to figure out which proposal is more politically feasible, which your comment discusses a bit. I don’t have a strong view on that.

* * *

A few more thoughts:

> It's very hard for a regulator to know how to set the dial on other pacing regimes. For any pacing regime, it seems extremely important to me for the regulator to have a really good understanding of exactly where internal AI progress is at and how risky new frontier internal deployments are, for the purposes of setting the pacing dial. But if the regulator already needs that information, then I think the most straightforward thing to do with that is blocking authority.

I agree it’s good for a regulator to have that information. But I think our main goal right now should be to make sure that we get a substantial slowdown. Then, after that, we can try to build up a system that does a good job of tuning the dial in a more fine-grained way. This is why I like a simple rule for now.

> it just seems wild to be in a situation where the only response to an internal deployment that the regulator thinks is manifestly unsafe is a compute reallocation dial.

Why? They could require only external inference. But yeah, I agree ideally they would also have other affordances.

> Internal deployment blocking is much easier to define than alternatives. Compute reallocation requires defining somewhat fuzzy categories for different compute buckets, as I tried to do originally, but which is really a very tricky thing to do properly. Internal deployment blocking, conversely, just requires you to define what counts as an "internal deployment", which I think is much more straightforward (e.g. "anything that meaningfully contributes to the company's operations or is not fully sandboxed training/evaluation").

I currently don’t think this is accurate, or like, I don’t think the implication that it’s easier to verify is more accurate. For example, you have to make sure AI progress isn’t made in “experiments.” More on this [here](https://pacing-ai.com/#supplement-d).

### Alek Westover · [2026-11-24T00:22:50.493Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QRqswmcaTKumC5sGg) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Larq9ne2uaScodmuR)

[@evhub](https://www.lesswrong.com/users/evhub?mention=user) what conditions do you have in mind for blocking deployments? Is it mostly "does the model do bad stuff during the safety testing phase that Anna mentions in her post"?

### evhub · [2026-11-24T00:48:20.848Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ky6TevyqcDtkHCnht) · [reply to Alek Westover](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QRqswmcaTKumC5sGg)

Whatever the strongest conditions are that are politically feasible. If you just want to do input-based pacing then a simple one is just "block for some long period of time to hit some pre-determined acceptable level of ECI progress". But in general I would include both input-based stuff like blocking internal deployments based on some pre-determined acceptable ECI curve as well as output-based stuff like monitorability evaluations. My core claim is that, for any level of political will, the ~best way to turn that political will into pacing is via some form of internal deployment blocking.

### evhub · [2026-11-24T00:54:53.211Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=iKQyQbT3bsf8bQr7k) · [reply to elifland](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JBwFTLA4qmgsqZ4PE)

> In general, a compute cap slows down relatively more in the near-term, and an internal deployment lag slows down relatively more in the long-term.

Yep; I agree with your analysis here! I think the pros and cons you lay out seem right to me. Personally, I think it really does look quite likely that you could end up in a situation with compute caps where you dial it down to what looks like a fairly small number and then unexpectedly get a fast intelligence explosion anyway as RSI loops get quicker, whereas internal deployment lags don't allow for that as much, which indeed I think is a really desirable property.

### lewis smith · [2026-11-24T10:11:24.642Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7oYqEdgbaaEiiXAuC) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

I think that it this kind of post-deployment blocking makes a lot of sense and it would be robustly good to have it.

I wouldn't like to rely on it though, for a few reasons;
- Any pacing required is produced by the deployment lag; you are correct to say that this would weaken RSI quite significantly, but I think it's important to think about spillover effects too: for instance, if the model weights itself leak, or rumours of a new powerful model leak, this can produce speedups elsewhere if there are multiple actors. For example, just the (apparently false at the time?) rumor that Anthropic had solved a millenium prize model was sufficient. I think at present no frontier lab has the security and operational tightness required to make this work.
- as a result of this it's a very fragile state; the dangerous model has been created and we have to rush to make safeguards. Its better to avoid creating the dangerous model before you have sufficient safeguards in place. This is why I think this is good alongside other pacing mechanisms but isn't a good substitute.
- another thing that I think is very important is that a problem with post-deployment is that there is a lot of space for motivated reasoning and pressure. If company X has spent Y million dollars developing some fancy new model, and you can see it doing amazing stuff in other benchmarks, the temptation to release it and fight hard against any attempts to block or slow the release will  likely be very strong. I think you see this dynamic in evidence in system cards already. Obviously you can imagine a regime with more independence and teeth, but nevertheless I think that there is a big risk in relying on this working perfectly all the time. In contrast, there's not the same pressure if you haven't actually made the dangerous system yet because you are pacing on some other mechanism like compute constraints or a limit on pretrain loss

### ryan_greenblatt · [2026-11-24T18:16:51.650Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2N3YK85ChwFMqnoyx) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

One big reason not to like internal deployment blocking is that (under this framing) it doesn't naturally allow for differentially advancing safety and security work happening within the company, and that it will be natural to not allow external deployment if you are also blocking internal deployment. For this reason, I think there are big advantages to a frame more specifically focused on blocking or delaying internal deployment *for capabilities R&D* (but not for security, safety, or product). I think allowing internal deployment for product (edit: and safety and security tbc) might also be really important for making the overall coalition come together.

For this reason and others,[^risk] my current guess is that the more input-based-pacing focused frame of "blocking/delaying internal deployment for general-purpose capabilities R&D specifically" is a better version of this for reducing AI takeover risk.[^personal] Then, I think compute vs. internal deployment could be swapped either way (e.g. "blocking/reducing internal compute for general-purpose capabilities R&D specifically").

[^personal]: Speaking here in my personal capacity.

[^risk]: My other main reasons are some of the arguments Alek was making about disconnects between risk assessments for individual internal deployments and whether general-purpose capabilities R&D should proceed slower: risk assessment is non-robust, and producing algorithms that might diffuse or get stolen can itself be very dangerous.

### evhub · [2026-11-24T19:24:04.973Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=MseJDGymqERWazCNb) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2N3YK85ChwFMqnoyx)

I think just blocking internal capabilities R&D seems reasonable to me. I do think it is somewhat harder to operationalize and enforce, but if you're willing to do it, it could also just be done via the same mechanism of the regulator setting rules for what constitutes an allowed frontier internal deployment. I also think that internal deployment blocking is not as bad for differentially accelerating safety as you think, for the reason that, at least in my experience right now, [safety work still depends a lot on experiment compute but doesn't benefit as much from automation](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=oFfxYbTtfjXkKvzSa). It also gives safety teams a lot more time to study a model before the dangerous part where it's deployed internally.

### habryka · [2026-11-24T19:40:34.244Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EhH5XAHmrBkXWWZa9) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=2N3YK85ChwFMqnoyx)

I currently think the most likely way pacing proposals are likely to fail is that various subgroups within the labs keep insisting on having a large compute budget internally for e.g. "safety research", which is barely distinguishable from capability research, or even worse, reduces low-stakes failures but not high-stakes failures. I am currently only optimistic about pacing proposals that do not have large cutouts for "safety research" for this reason, but intervene primarily on the "speed of all R&D" dimension, which is much easier to work with (like forcing 95%+ of compute to be served externally, which is pretty straightforward to verify).

### mhpage · [2026-11-24T20:48:41.536Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=tjCkY2vMP95oTW7Ew) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

In your framing, internal deployment blocking is a binary (or gate-based) input restriction and compute allocation is a dial. As you note, one downside to dials relative to gates is that it’s hard for regulators to know where to set them. But a virtue of dials is that they don’t (necessarily) require regulators.

I remain optimistic that voluntary pacing is possible. Antitrust makes an agreement to pace tricky, but parallel action is fine, i.e., a race to the top. Race to the top dynamics work better when the lever is a dial. For example, imagine each company has an internal policy that it will balance safety and competitive considerations such that it will be as safe as possible without incurring more than x competitive cost. Today, such a policy wouldn’t lead to a race to the top because no verified input lever exists. But if there were a verified input lever – such as compute allocations – then that policy should lead to iterative reallocations.

### ryan_greenblatt · [2026-11-24T21:46:55.779Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HLjyBxTrE5hBchudD) · [reply to habryka](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=EhH5XAHmrBkXWWZa9)

I currently think the most likely way a pacing proposal fails is that it doesn't happen at all, though I agree this is also an important threat model. I'm not sure about the level of direct (non-political) importance of letting the lab do (higher productivity) safety and security work internally, but I do think there is a decent case for this being good and important.

### habryka · [2026-11-24T23:10:40.503Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=ss7LhAbaheg76vW2k) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HLjyBxTrE5hBchudD)

I think it's pretty unlikely at this point (~20%) that there will not be quite substantial pacing proposals that get a bunch of political traction, so we might also disagree on the base-rate here. My guess is we also disagree on the value of marginal "work that the labs will call safety" work internally, but not sure.

### TsviBT · [2026-11-25T00:24:22.456Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=K6mx55rxe3mzPzrDE) · [reply to ryan_greenblatt](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=HLjyBxTrE5hBchudD)

I would have thought that given your beliefs about the state of escalation towards AGI, a pause that left large gaps--say, it does a 50% slowdown on R&D--would only buy a couple years anyway. Wouldn't that count as basically a failure?

### evhub · [2026-11-25T01:43:04.332Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pBgpoabLEeGoLe8eJ) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

Here's a very specific proposal for how to operationalize this in the short-term that I like (h/t Sam Marks):
1. Initially you give the regulator only the ability to set _uniform_ internal deployment delays across the industry for all models.
2. Over time, as the regulator spins up on gathering information about internal deployments, you transition that power into being case-by-case and allowing the regulator to modulate the delay for each individual internal deployment based on how dangerous/capable/unmonitorable/etc. it looks.

### Jacob Young · [2026-11-25T03:59:13.113Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=QvNKzcsshqnzEicmz) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=Ky6TevyqcDtkHCnht)

What is the reasoning for using output-based measures if we cannot be sure a model is not sandbagging? Why not only use fixed time blocking of internal deployment so we can be sure that we are not being tricked? From what I have seen from Apollo, with 3.5 or o1, models can underperform if motivated. if they have knowledge that there is a capability or monitorability testing occurring which would limit their deployment they could be faking.

based on seeing deceptiveness in less capable models it seems like we should no longer trust ourselves to catch deception in more capable models and therefore not use any output-based measures for pacing. Instead we pace using methods that are fully decoupled from a models output.

### Roko · [2026-11-25T11:50:03.948Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=dEZrHvX6HsdpgpWfK) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK)

I think "AI dogfooding" should be completely banned. AI labs should be legally banned from using their own models internally, other than as test subjects (and the output of those tests is then discarded and not used for any kind of development - it is a pass/fail only).  
  
"Well, a simple rule that might help seriously blunt that risk is that the AI R&D orgs would not be allowed to use their own models - neither the versions that are running on general purpose compute, nor the ASICs that are for sale. But they are allowed to use ASICs from other AI R&D orgs. This is "Anti-dogfooding" - you are not allowed to eat your own dog food."  
  
[https://www.lesswrong.com/posts/n8u3BfqFoGh4jnzpo/plan-r-ai-safety-by-asics](https://www.lesswrong.com/posts/n8u3BfqFoGh4jnzpo/plan-r-ai-safety-by-asics)

### elifland · [2026-11-25T19:25:36.109Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=yiytGEMsLTKHypqGA) · [reply to evhub](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=pBgpoabLEeGoLe8eJ)

Agree that this sort of thing is the best version of your proposal, it's what I was intending [when I said](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JBwFTLA4qmgsqZ4PE):

> I’m against immediately entering an internal-deployment-blocking risk-assessment-based regime as I’m worried it won’t result in enough of a slowdown, and the priority should be ensuring an actually substantial slowdown. (see e.g. Alek’s comment [here](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=hph4kbecWDdohpYuE)) But I think in the long run we should aim toward a competent risk-assessment-based regime, so I’m in favor of trials of it that aren’t yet attempting to be load-bearing for safety.

I might be more pessimistic than you regarding how far away we are from step (2) being a good idea

### Tom Davidson · [2026-11-29T21:43:29.594Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fzsNfdbu3EL4LprdE) · [reply to elifland](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JBwFTLA4qmgsqZ4PE)

> This is based on assessments of Romeo, co-author of pacing-ai.com; the site mainly discusses compute reallocation, but also has a page on deployment lags.

Why? I couldn't tell from reading the link that you give.

### Tom Davidson · [2026-11-29T21:46:15.233Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CHLokuhCAhh8ujHcm) · [reply to elifland](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JBwFTLA4qmgsqZ4PE)

> The most important point in favor of compute reallocation is that it enables a stronger near-term slowdown, and provides a dial that can be turned to get a ~pause by making it 0%

Though you can get something similar if you do 1) a deployment lag that applies for both internal and external and 2) a cap on training compute.

If you make the external lag indefinite and you bring training compute down to 0%, then you pretty much get a pause in AI capabilities progress, though it's not quite as definitive

  

I think this would be significantly easier to verify in the international setting

### elifland · [2026-11-30T20:34:14.389Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sepWYoZgSuEoAcqZw) · [reply to Tom Davidson](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=fzsNfdbu3EL4LprdE)

Did you read [https://www.lesswrong.com/posts/e758PJCpwAwyodvEj/comparing-ai-r-and-d-compute-caps-and-deployment-lags#Verification?](https://www.lesswrong.com/posts/e758PJCpwAwyodvEj/comparing-ai-r-and-d-compute-caps-and-deployment-lags#Verification?)

### elifland · [2026-11-30T20:35:13.244Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bEwBnZMHooYc3xAbF) · [reply to Tom Davidson](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=CHLokuhCAhh8ujHcm)

That would leave a substantial overhang of unused software progress, no?

### Tom Davidson · [2026-12-02T08:47:50.900Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=qEenDW8ewargyazDH) · [reply to elifland](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=sepWYoZgSuEoAcqZw)

That's helpful. I keep forgetting you're talking about internal-only deployment lags

### Tom Davidson · [2026-12-02T08:50:09.903Z](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=JvL4jCETk3ZWeBynP) · [reply to elifland](https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=bEwBnZMHooYc3xAbF)

You mean if training compute went down to 0%?

  

there would be some overhang here but remember that in this case you can't do any experiments either. It would just be what AI can reason up from first principles and RL environments and rollouts which they can make with frozen model weights

  

And if you're talking about training compute going down to, say, 1%, then there wouldn't be the same overhang because they would be able to use the algorithmic insights as they are discovered in new training runs.

Source: https://www.lesswrong.com/posts/HE3Styo9vpk7m8zi4/evhub-s-shortform?commentId=7wDTwjeRuPfvukqWK
