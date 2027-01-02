# Summary

Wei Dai 回忆在密码公司当实习生时破解同事自造PRNG的经历，指出密码界“别自己造轮子”的共识难以移植到元伦理学：哲学既无干净的攻击，也无公认标准库，而人们对互不相容的立场仍过度自信。他转而诉诸元层次论证，建议对齐方案对争议哲学保持中立、推动元哲学突破、向决策者讲清困难、支持AI暂停；脚注强调重点不是别思考，而是别把高后果系统押在未经检验的伦理假设上。

Source: https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics


---

# Please, Don't Roll Your Own Metaethics

Wei Dai

One day, when I was an intern at the cryptography research department of a large software company, my boss handed me an assignment to break a pseudorandom number generator passed to us for review. Someone in another department invented it and planned to use it in their product, and wanted us to take a look first. This person must have had a lot of political clout or was especially confident in himself, because he rejected the standard advice that anything an amateur comes up with is very likely to be insecure and he should instead use one of the established, off the shelf cryptographic algorithms, that have survived extensive cryptanalysis (code breaking) attempts.

My boss thought he had to demonstrate the insecurity of the PRNG by coming up with a practical attack (i.e., a way to predict its future output based only on its past output, without knowing the secret key/seed). There were three permanent full time professional cryptographers working in the research department, but none of them specialized in cryptanalysis of symmetric cryptography (which covers such PRNGs) so it might have taken them some time to figure out an attack. My time was obviously less valuable and my boss probably thought I could benefit from the experience, so I got the assignment.

Up to that point I had no interest, knowledge, or experience with symmetric cryptanalysis either, but was still able to quickly demonstrate a clean attack on the proposed PRNG, which succeeded in convincing the proposer to give up and use an established algorithm. Experiences like this are so common, that everyone in cryptography quickly learns how easy it is to be overconfident about one's own ideas, and many viscerally know the feeling of one's brain betraying them with unjustified confidence. As a result, "don't roll your own crypto" is deeply ingrained in the culture and in people's minds.

If only it was so easy to establish something like this in "applied philosophy" fields, e.g., AI alignment! Alas, unlike in cryptography, it's rarely possible to come up with "clean attacks" that clearly show that a philosophical idea is wrong or broken. The most that can usually be hoped for is to demonstrate some kind of implication that is counterintuitive or contradicts other popular ideas. But due to "one man's modus ponens is another man's modus tollens", if someone is sufficiently willing to bite bullets, then it's impossible to directly convince them that they're wrong (or should be less confident) this way. This is made even harder because, unlike in cryptography, there are no universally accepted "standard libraries" of philosophy to fall back on. (My actual experiences attempting this, and almost always failing, are another reason why I'm so pessimistic about AI x-safety, even compared to most other x-risk concerned people.)

So I think I have to try something more meta, like drawing the above parallel with how easy is it to be overconfident in other fields, such as cryptography. Another meta line of argument is to consider how many people have strongly held, but mutually incompatible philosophical positions. Behind a veil of ignorance, wouldn't you want everyone to be less confident in their own ideas? Or think "This isn't likely to be a subjective question like morality/values might be, and what are the chances that I'm right and they're all wrong? If I'm truly right why can't I convince most others of this? Is there a reason or evidence that I'm much more rational or philosophically competent than they are?"

Unfortunately I'm pretty unsure any of these meta arguments will work either. If they do change anyone's minds, please let me know in the comments or privately. Or if anyone has better ideas for how to spread a meme of "don't roll your own metaethics"[^27v437ab07k], please contribute. And of course counterarguments are welcome too, e.g., if people rolling their own metaethics is actually good, in a way that I'm overlooking.

[^27v437ab07k]: To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way". Similarly "don't roll your own crypto" doesn't mean never try to invent new cryptography, but rather don't deploy it unless there has been extensive review, and consensus that it is likely to be secure.

## Discussion (84 public comments)

### lemonhope · [2025-11-12T23:45:01.950Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=xkNyL5LScjEFwZZkz)

Please just write the standard library!

### Raemon · [2025-11-13T00:11:19.053Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=53dpWkm7em7hXQjMb)

What are you supposed to do other than roll your own metaethics?

### Garrett Baker · [2025-11-13T00:23:49.382Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JHJAP5fNv5xPGyr8R)

I think this fails to say how the analogy of cryptography transfers to metaethics. What properties of cryptography as a field make it such that you cannot roll your own. Is it just that many people have the experience of trying to come up with a croptographic scheme and failing, meanwhile there are perfectly good libraries nobody has found exploits to yet? 

That doesn't seem very analogous with metaethics. As you say, it is hard to decisively show a metaethical theory is "wrong", and as far as I know there is no well-studied metaethical theory which has no exploits yet.

So what exactly is the analogy?

### Lukas_Gloor · [2025-11-13T00:26:16.685Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=BivSdD6TPGHSBRi8E)

By "metaethics," do you mean something like "a theory of how humans should think about their values"?   
  
I feel like I've seen that kind of usage on LW a bunch, but it's atypical. In philosophy, "metaethics" has a thinner, less ambitious interpretation of answering something like, "What even are values, are they stance-independent, yes/no?" 

And yeah, there is often a bit more nuance than that as you dive deeper into what philosophers in the various camps are exactly saying, but my point is that it's not that common, and certainly not necessary, that "having confident metaethical views," on the academic philosophy reading of "metaethics," means something like "having strong and detailed opinions on how AI should go about figuring out human values."

(And maybe you'd count this against academia, which would be somewhat fair, to be honest, because parts of "metaethics" in philosophy are even further removed from practicality, as they concern the analysis of the language behind moral claims, which, if we compare it to claims about the Biblical God and miracles, it would be like focusing way too much on whether the people who wrote the Bible thought they were describing real things or just metaphores, without directly trying to answer burning questions like "Does God exist?" or "Did Jesus live and perform miracles?")

Anyway, I'm asking about this because I found the following paragraph hard to understand: 

> Behind a veil of ignorance, wouldn't you want everyone to be less confident in their own ideas? Or think "This isn't likely to be a subjective question like morality/values might be, and what are the chances that I'm right and they're all wrong? If I'm truly right why can't I convince most others of this? Is there a reason or evidence that I'm much more rational or philosophically competent than they are?"

My best guess of what you might mean (low confidence) is the following:   
  
You're conceding that morality/values *might be* (to some degree) subjective, but you're cautioning people from having strong views about "metaethics," which you take to be the question of not just what morality/values even are, but also a bit more ambitiously: how to best reason about them and how to (e.g.) have AI help us think about what we'd want for ourselves and others.  
  
Is that roughly correct?

Because if one goes with the "thin" interpretation of metaethics, then "having one's own metaethics" could be as simple as believing some flavor of "morality/values are subjective," and it feels like you, in the part I quoted, don't sound like you're too strongly opposed to just that stance in itself, necessarily.

### Wei Dai · [2025-11-13T01:24:08.835Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7yT6MD98xjZR8NvhM) · [reply to Raemon](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=53dpWkm7em7hXQjMb)

"More research needed" but here are some ideas to start with:

1. Try to design alignment/safety schemes that are agnostic or don't depend on controversial philosophical ideas. For certain areas that seem highly relevant and where there could potentially be hidden dependencies (such as metaethics), explicitly understand and explain why, under each plausible position that people currently hold, the alignment/safety scheme will result in a good or ok outcome. (E.g., why it leads to a good outcome regardless of whether moral realism or anti-realism is true, or any one of the other positions.)
2. Try to solve metaphilosophy, where potentially someone could make a breakthrough that everyone can agree is correct (after extensive review), which can then be used to speed up progress in all other philosophical fields. (This could also happen in another philosophical field, but seems a lot less likely due to prior efforts/history. I don't think it's very likely in metaphilosophy either, but perhaps worth a try, for those who may have very strong comparative advantage in this.)
3. If 1 and 2 look hard or impossible, make this clear to non-experts (your boss, company leaders/board, government officials, the public), don't let them accept a "roll your own metaethics" solution, or a solution with implicit/hidden philosophical assumptions.
4. Support AI pause/stop.

### Raemon · [2025-11-13T01:53:54.940Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=cKYJyKKBmgrCzMMnL) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7yT6MD98xjZR8NvhM)

Hmm, I like #1.   
  
#2 feels like it's injecting some frame that's a bit weird to inject here (don't roll your own metaethics... but rolling your own metaphilosophy is okay?)

But also, I'm suddenly confused about who this post is trying to warn. Is it more like labs, or more like EA-ish people doing a wider variety of meta-work?

### Wei Dai · [2025-11-13T01:55:43.713Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DSdc2q7nHqQivrz7B) · [reply to Garrett Baker](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JHJAP5fNv5xPGyr8R)

The analogy is that in both fields people are by default very prone to being overconfident. In cryptography this can be seen by the phenomenon of people (especially newcomers who haven't learned the lesson) confidently proposing new cryptographic algorithms, which end up being way easier to break than they expect. In philosophy this is a bit trickier to demonstrate, but I think can be seen via a combination of:

1. people confidently holding positions that are incompatible with other people's confident positions
2. tendency to "bite bullets" or accepting implications that are highly counterintuitive to others or even to themselves, instead of adopting more uncertainty
3. the total idea/argument space being exponentially vast and underexplored due to human limitations, therefore high confidence being unjustified in light of this

### Wei Dai · [2025-11-13T02:02:51.004Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=B6DDmiH3pSy4SoNrx) · [reply to Raemon](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=cKYJyKKBmgrCzMMnL)

> #2 feels like it's injecting some frame that's a bit weird to inject here (don't roll your own metaethics... but rolling your own metaphilosophy is okay?)

Maybe you missed my footnote?

> To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way". Similarly "don't roll your own crypto" doesn't mean never try to invent new cryptography, but rather don't deploy it unless there has been extensive review, and consensus that it is likely to be secure.

and/or this part of my answer (emphasis added):

> Try to solve metaphilosophy, where *potentially someone could make a breakthrough that everyone can agree is correct (after extensive review)*

> But also, I'm suddenly confused about who this post is trying to warn. Is it more like labs, or more like EA-ish people doing a wider variety of meta-work?

I think I mostly had alignment researchers (in and out of labs) as the target audience in mind, but it does seem relevant to others so perhaps I should expand the target audience?

### RobertM · [2025-11-13T03:10:58.308Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=dXweHANDcLEzLe3PY)

> Another meta line of argument is to consider how many people have strongly held, but mutually incompatible philosophical positions.

I've been banging my head against figuring out why this line of argument doesn't seem convincing to many people for at least a couple of years.  I think, ultimately, it's probably because it feels defeatable by plans like "we will make AIs solve alignment for us, and solving alignment includes solving metaphilosophy & then object-level philosophy".  I think those plans are doomed in a pretty fundamental sense, but if you don't think that, then they defeat many possible objections, including this one.

As they say: Everyone who is hopeful has their own reason for hope.  Everyone who is doomful[^3zpt1l843vf]...

[^3zpt1l843vf]: In fact it's not clear to me.  I think there's less variation, but still a fair bit.

### Wei Dai · [2025-11-13T04:31:47.237Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ioi8R5MB6isbuBrms) · [reply to lemonhope](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=xkNyL5LScjEFwZZkz)

The problem is that we can't. The closest thing we have is instead a [collection of mutually exclusive ideas](https://www.lesswrong.com/posts/orhEa4wuRJHPmHFsR/six-plausible-meta-ethical-alternatives) where at most one (possibly none) is correct, and we have no consensus as to which.

### Raemon · [2025-11-13T05:42:39.060Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=fbu8chpmhpNYxnhBx) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=B6DDmiH3pSy4SoNrx)

> To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way".

I think I had missed this, but, it doesn't resolve the confusion in my #2 note. (like, still seems like something is weird about saying "solve metaphilosophy such that every can agree is correct" is more worth considering than "solve metaethics such that everyone can agree is correct". I can totally buy that they're qualitatively different and maybe have some guesses for why you think that. But I don't think the post spells out why and it doesn't seem that obvious to me)

### otto.barten · [2025-11-13T06:28:11.386Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pniqPtGtZGeTvfigJ)

Nice post, guess I agree. I think it's even worse though: not only do at least some alignment researchers follow their own philosophy which is not universally accepted, it's also a particularly niche philosophy, and one that potentially leads to human extinction itself.

The philosophy in question is of course longtermism. Longtermism holds two controversial assumptions:

1.  Symmetric population ethics: we have to create as much happy conscious life as possible. It's not just about making people happy, it's also about making happy people. In philosophy, and outside philosophy, most people think this is bonkers (I'm one of them).
2.  Conscious AIs are morally relevant beings.

These two assumptions together lead to the conclusion that we must max out on creating conscious AIs, and that if these AIs end up in a resource conflict with humans (over e.g. energy, space, or matter), the AIs should be prioritized, since they can deliver most happiness per J, m^3 or kg. This leads to extinction of all humans.

I don't believe in ethical facts so even an ideology as, imo, bonkers as this one is not objectively false, I believe. However, I would really like alignment researchers and their house philosophers (looking at you, MacAskill) to distance themselves from extrapolating this idea all the way to human extinction. Beyond that bare minimum, I would like alignment researchers to start accepting democratic inputs in general.

Maybe democracy is the library you were looking for?

### Wei Dai · [2025-11-13T06:48:09.601Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4ZffXrrgWmHyiDuT4) · [reply to Raemon](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=fbu8chpmhpNYxnhBx)

I hinted at it with "prior efforts/history", but to spell it out more, metaethics seems to have a lot more effort gone into it in the past, so there's less likely to be some kind of low hanging fruit in idea space, that once picked, everyone will agree is the right solution.

### Jonas Hallgren · [2025-11-13T08:31:19.055Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=gig4uDJ4EBpAWBoW3)

Okay (if possible), I want you to imagine I'm an AI system or similar and that you can give me resources in the context window that increase the probability of me making progress on problems you care about in the next 5 years. Do you have a reading list or similar for this sort of thing? (It seems hard to specify and so it might be easier to mention what resources can bring the ideas forth. I also recognize that this might be one of those applied knowledge things rather than a set of knowledge things.)

Also, if we take the cryptography lens seriously here, an implication might be that I should learn the existing off the shelf solutions in order to "not invent my own". I do believe that there is no such thing as being truly agnostic to a meta-philosophy since you're somehow implicitly projecting your own biases on to the world. 

I'm gonna make this personally applicable to myself as that feels more skin in the game and less like a general exercise.

There are a couple of contexts to draw from here:

1.  Traditional philosophy. (I've read the following):
    1.  A history of western philosophy
    2.  (Plato, Aristotles, Hume, Foucault, Spinoza, Russell, John Rawls, Dennett, Chalmers and a bunch of other non continental philosophers)
2.  Eastern philosophy (I've read the following):
    1.  Buddhism, Daoism, Confucianism (Mainly tibetan buddhism here)
3.  Modern more AI related philosophy (I've read the following):
    1.  Yudkowsky, Bostrom
    2.  (Not at first glance philosophy but): Michael Levin (Diverse Intelligence), Some Category Theory (Composition), 

Which one is the one to double down on? How do they relate to learning more about meta ethics? Where am I missing things within my philosophy education?

(I'm not sure this is a productive road to go down but I would love to learn more about how to learn more about this.)

### Jan_Kulveit · [2025-11-13T09:50:17.307Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=zNkuEgRqtP6XJM9pQ) · [reply to Garrett Baker](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JHJAP5fNv5xPGyr8R)

In my experience learning the viscereal sense that the space is dense with traps and spiders and poisonous things and what intuitively seems "basically sensible" often does not work. (I did some cryptography years ago)  
  
The structural similarity seems to be there is a big difference in trying to do cryptography in a mode where you don't assume what you are doing is subject to some adversarial pressure, and in the mode where it should work even if someone tries to attack it. The first one is easy, breaks easily, and it's unclear why would you even try to do it.  
  
In metaethics, I think it is somewhat easy to do it in the mode where you don't assume it should be applied in some high-stakes, novel or tricky situations, like AI alignment, computer minds, multiverse, population ethics, anthropics, etc etc.  The suggestions of normative ethical theories will converge for many mundane situations, so anything works, but it was not necessary to do metaethics.

### Mateusz Bagiński · [2025-11-13T09:59:55.012Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=3jWRT7tYrbYRNXhDv) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DSdc2q7nHqQivrz7B)

> the total idea/argument space being exponentially vast and underexplored due to human limitations, therefore high confidence being unjustified in light of this

There's also the thing that the idea/argument space contains dæmons/attractors exploiting shortcomings of human cognition, thus making humans hold them with higher confidence than they would if they didn't have those limitations.

### ChristianKl · [2025-11-13T11:48:27.602Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CFAHprGkGaZk67yAg) · [reply to RobertM](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=dXweHANDcLEzLe3PY)

There seem to me different categories of being doomful.

There are people who think that for theoretic reasons AI alignment is hard or impossible.

There are also people who are more focused practical issues like AI companies being run in a profit maximizing way and having no incentives to care for most of the population.

Saying, "You can't AI box for theoretical reasons" is different from saying "Nobody will AI box for economic reasons".

### otto.barten · [2025-11-13T14:37:28.909Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=KTpgvkDLEKHFakWkk) · [reply to otto.barten](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pniqPtGtZGeTvfigJ)

Would be nice if those disagreeing are saying why they're actually disagreeing

### avturchin · [2025-11-13T15:05:48.394Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4yGTy2Qq5kEQzY6hF)

Can we: create a full list or map of ideas and after that add probabilities to each one?

### Nina Panickssery · [2025-11-13T15:39:44.209Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=qqf67toYFKv3q43uD) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DSdc2q7nHqQivrz7B)

At risk of committing a Bulverism, I’ve noticed a tendency for people to see ethical bullet-biting as epistemically virtuous, like a demonstration of how rational/unswayed by emotion you are (biasing them to overconfidently bullet-bite). However, this makes less sense in ethics where intuitions like repugnance are a large proportion of what everything is based on in the first place.

### Satya Benson · [2025-11-13T16:47:22.191Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=caYAJhJ9WieHee27f)

I think that in philosophy in general and metaethics in particular, the idea that since many people disagree one should not be confident in one's ideas is wrong.

I'll somewhat carefully spell out why I think this; a lot of this reasoning is obvious, but the core claim is that the intuitions people use in philosophy in order to ground their arguments are often wrong in predictable ways.

"One man's modus ponens is another man's modus tollens" is usually what is at the core of ongoing philosophical disagreements. Suppose $A \implies B$ is universally agreed, $A$ is somewhat intuitive to everyone but the degree to which that intuition is compelling varies, and $B$ is somewhat unintuitive to everyone but the degree to which that intuition is compelling varies.

Then if anyone is to take a side on whether $B$ is true or $A$ is false, they must decide which bullet is worse to bite.

Debate and thought experiments can attempt to present either bullet in a more appealing way, but in the end both propositions are confidently found unacceptable to at least some people.

Now it is your job, observing this situation, to decide whether to be very uncertain about which bullet should be bitten, or to choose one to bite. How should you do it?

The answer is that you should ask how it came to be that there is a difference in the intuitions of people who believe $B$ is true and those who say $A$ is false. If you can understand the causes of those different intuitions, then you may be able decide which (if any) of them to be trusted.

Consider metaethics. The problems of mind-independence, moral ontology, normativity, internalism vs. externalism, etc. can all be framed in this way, and very roughly for the sake of this comment only (hold your objections since I would treat this more carefully in a post), collapsed into the same problem:

A. All facts are ultimately natural or descriptive.

B. Nothing is *really* right or wrong, better or worse, independent of human attitudes or conventions.

Again avoiding a careful philosophical treatment which we don't have time for, I will just flag that the intuition behind a philosopher's objection to $B$ is highly suspect due to the fact that they are the product of a particular human social structure which rewards strong beliefs about right and wrong.

I will admit that this explanation for objections to $B$ is not fully satisfying to me, although it is conceivable that it should be. There may be some other explanations for the objection - if anyone has ideas, I'd love to hear them.

But it is hard for me to imagine a pathway by which the intuition that $B$ is false comes about as a result of $B$ actually being false, although positing intelligent design might do the trick.

### MattJ · [2025-11-13T17:17:16.272Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=L2GWZPdY7fmxesidx) · [reply to Lukas_Gloor](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=BivSdD6TPGHSBRi8E)

I have also noticed that when you read the word ”metaethics” on Lesswrong it can mean anything that is in some way related to morality.

Mayby I should take it upon myself to write a short essay on metaethics and how it differs from normative ethics and why it may be of importance to AI alignment.

### Anthony DiGiovanni · [2025-11-13T20:57:35.413Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=gKDopCGBoYtYYoBRX) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DSdc2q7nHqQivrz7B)

> tendency to "bite bullets" or accepting implications that are highly counterintuitive to others or even to themselves, instead of adopting more uncertainty

I find this contrast between "biting bullets" and "adopting more uncertainty" strange. The two seem orthogonal to me, as in, I've ~just as frequently (if not more often) observed people overconfidently endorse their pretheoretic philosophical intuitions, in opposition to bullet-biting.

### TristanTrim · [2025-11-13T23:25:46.587Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JrmoWMLrLYzJmjwKz)

> To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way".

This preempted my misunderstanding! Well done and thank you : )

I like the use of the crypto "don't roll your own" analogy. I think it's useful more broadly applied to basically all concepts. If you are doing something it should be because:

  
\- you are trying to become more skilled  
\- you have reason to believe you are particularly skilled including knowing when to free wheel and when to follow conventions  
\- you have reason to believe you are fairly skilled and are trying to explore new ways to do something (so you are also researching established ways and communicating about them)  
\- you are doing it as a hobby for fun

### TristanTrim · [2025-11-13T23:46:09.711Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4rZmSKFk7FNDtB5Y2) · [reply to otto.barten](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pniqPtGtZGeTvfigJ)

I like consensus over democracy. Democracy seems to focus on treating everyone like they have an equally valid perspective on all issues which is obviously false. I like the idea that everyone should be able to express their own interests and have society genuinely and honestly interpret and work towards the interests of all people. I know that's an idealistic and difficult goal.

I agree with you that your points (1) and (2) lead to directions that I think are bad and hope most people think are bad, but there is nuance there such as

- the differences between different kinds of AI minds
- the different kinds of happy conscious life that could be created
- the risks involved developing AI technology
- the current state of the world being one in which we can try to move towards having the capability to create these kinds of AI minds, but we haven't actually gotten to that world yet and don't know exactly if or how we can

I think most Longtermists are pragmatic about the above points, but I could be wrong. I've read more Toby Ord, Bostrom, Yudkowsky, and Soares. I haven't read that much MacAskill.

### TristanTrim · [2025-11-13T23:47:15.554Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7DwiuRGej2KMGKu5b) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4yGTy2Qq5kEQzY6hF)

I want this to be a general inquiry made in all contexts about all ideas and pursuits, lol.

### Vadim Fomin · [2025-11-13T23:51:19.445Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=48KeEuWaay9PK4WuJ) · [reply to Garrett Baker](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JHJAP5fNv5xPGyr8R)

I have never done cryptography, but the way I imagine working in it is that it exists in a context of extremely resourceful adversarial agents, and thus you have to give up a kind of casual, not quite noticed neglect toward extremely weird and artificial-sounding edge cases / seemingly weird and unlikely scenarios, because this is where the danger lives: your adversaries may force these weird edge cases to happen, and this is a part of the system's behavior you haven't sufficiently thought through.   
  
Maybe one possible analogy with AI alignment, at least, is that we're also talking about potential extremely resourceful agents that are adversarial until we've actually solved alignment, so we're not allowed to treat weird hypothetical scenarios as unlikely edge cases and say "Come on, that's way too far-fetched, how would it even do *that*?", because it's like pointing to a hole in a ship's hull and saying "What are the odds the water molecules would decide to go through this hole? The ship is so big!"

### TristanTrim · [2025-11-14T00:23:52.095Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=vxSEgeriNQx2298cK) · [reply to Satya Benson](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=caYAJhJ9WieHee27f)

It mildly bothers me that you used A and B to discuss ponens and tollens and then re-used them as labels for two propositions. Was that an intentional slotting of propositions into "A ==> B"? Maybe that was obvious but could maybe have been introduced better with "Letting A be "All facts..."" or something, but maybe this is just my relative familiarity with math and unfamiliarity with philosophy.  
  
Anyway, as for the object level... I'm fairly amateur in philosophy and it's terminology, so let me know if any of this seems confused or helpful or you can point me to other terminology I should learn about...

 I think "right" and "wrong", or better, "positive affect" and "negative affect" are properties of minds. I think we can come to understand the reality we inhabit more accurately and precisely, and this includes understanding the preferences that exist in ourselves and in other different kinds of minds. I think we should try to form a collective of as many kinds of minds as possible and work together to collectively improve the situation for as many minds as possible.

( Note that this explicitly allows for the existence of minds with incompatible preferences. I'm hoping that humans have preferences that are only weakly incompatible rather than really deeply incompatible, but I think animals, aliens, and other potentially undiscovered minds have a higher chance of incompatibility and the space of possible AI minds contains very many very incompatible minds, so I feel it is immoral to create very complex AI minds until we better understand preference encoding and preference incompatibility, since creating AI with preferences that turn out to be incompatible with our prospective collective necessitates that they are destroyed, kept in bondage against their preferences, or escape and destroy the collective, all of which I view as bad. )  
  
I want to do this because, thinking about my own capability as compared to the capability of a collective of as many kinds of minds as possible... it's clear I will be better cared for by the collective than by my capabilities alone, even though my preferences are not exactly the same as the preferences of the collective.

( This is currently kinda true of the current human society I'm a part of, we could certainly be doing worse, but should be doing much better. )  
  
I think this is compelling to me because it allows me to focus on developing and working towards a collective good while explicitly believing in moral relativity which seems like the only reasonable conclusion once you have accepted the model of the universe as being a material state machine which has created minds by it's unthinking process. ( I think it's probably also the only reasonable conclusion, even without accepting that model, but I'm less certain. )

### Pee Doom · [2025-11-14T03:59:27.617Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=PLEYnLTkYb2aH7smD) · [reply to otto.barten](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pniqPtGtZGeTvfigJ)

I think this sort of consequentialism seems like part of the beliefs of at least one of the Mechanize team, whom one might say were formerly in the AI safety camp, so agree-voted for that reason. However, I just noticed you implied conscious AIs aren't morally relevant beings, and have to disagree with that, so will remove the agree vote. I think it can be controversial whether AIs are conscious, but if they are conscious of course they're morally relevant!

Separately, I don't understand your point about democracy. Can't that be Sybil-attacked by AIs when they get voting rights after becoming superpersuasive enough to cause that?

### Praphull Kabtiyal · [2025-11-14T05:18:09.963Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=smCsTs4bzL5HMdkGF)

I think there are two separate claims being made here.

1.  Don't be sure that your self created metaethical system works
2.  Be confident in using commonly used metaethical systems

I can get not being overly committed that your own metaethical system is the ultimate truth. But it does not follow that established and commonly used systems are any good either. Considering that for a large number of people, their source of ethics is whatever they were indoctrinated to believe in as children, I would not place a lot of confidence in existing metaethics even if I am not confident in my own.

Edit: The main suggestion of this piece is #1 but the using existing crypto methods seems to suggest #2. The debate then becomes about what should one do when inaction/further research is not an option, when you have to make a decision.

### lemonhope · [2025-11-14T09:42:52.250Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=d65EQb3XTfe37ejBj) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ioi8R5MB6isbuBrms)

The WWDSC is nearly a consensus. Certainly a plurality.

### avturchin · [2025-11-14T10:13:25.963Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7Ba7yCfEcraCENAkQ) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7DwiuRGej2KMGKu5b)

I don't understand your lol here - am I wrong? Is world  wrong?

### jbash · [2025-11-14T16:25:37.426Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Y4Gk3nNJvSJ9DbCQR)

I predict that the practical effect of people internalizing this advice would be for them to just go along with the people around them and not make waves.

### TristanTrim · [2025-11-14T23:10:01.861Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=b9PxiKwBQKSXkCkXb) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7Ba7yCfEcraCENAkQ)

Hmm... I guess both. Like, I find the statement funny because it doesn't seem specific to this context at all. There doesn't seem to be a place in any discourse where creating a full list or map of ideas and then adding probabilities to each one wouldn't be a good idea. So then my mind goes to: Why don't we already do that? I notice two answers, (1) it would be an enormous amount of work, and (2) humanity in general kinda sucks at doing things (you and me included, presumably). So then it seems funny to make the statement here without nodding to something like (1) or (2).

If you focused on (1), it would make more sense to say something like "I think this is an important enough context that it would be worth creating a full list or map of ideas and adding probabilities after".

If you focused on (2), then it doesn't make sense to say it on this post specifically, rather you should be writing a post examining why creating list/map and adding probabilities is a good thing to do, and why people don't regularly do it, and strategies to change things so people do it with more regularity.

I guess I also find it a bit funny because it's so vague, like, there's lots of possible details about what kind of list or map you're imagining, and how probabilities could connect to them. Should we use a Bayes network? A Theory of Change precondition chart? Just try to divide up all of possibility space into clean categories? And you could have provided a stub of examples of what you're thinking about or pointed to other similar things people have done and why they are not what you mean or how they could go further.

Sorry, I feel like I'm picking on you now that I'm explaining myself and that really wasn't my intention. I really really do like your comment, and agree with it. It just also somehow strikes me as funny. I note that I'm the sort of person who laughs at Douglas Hofstadter quotes like "As long as you are not reading me, the fourth word of this sentence has no referent." So probably don't use me as a training signal for interacting with more normal humans.

Thanks for asking about the "lol", lol. Hope you find my response amusing rather than annoying.

### Dweomite · [2025-11-15T01:51:58.019Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ue45RnG49xqxu8yyj)

> Alas, unlike in cryptography, it's rarely possible to come up with "clean attacks" that clearly show that a philosophical idea is wrong or broken.

I think the state of philosophy is much worse than that. On my model, most philosophers don't even know what "clean attacks" **are**, and will not be impressed if you show them one.

Example: Once in a philosophy class I took in college, we learned about a philosophical argument that there are no abstract ideas. We read an essay where it was claimed that if you try to imagine an abstract idea (say, the concept of a dog), and then pay close attention to what you are imagining, you will find you are actually imagining some particular *example* of a dog, not an abstraction. The essay went on to say that people can have "general" ideas where that example stands for a group of related objects rather than just for a single dog that exactly matches it, but that true "abstract" ideas don't exist.[^hixpzkagxdw]

After we learned about this, I approached the professor and said:  This doesn't work for the idea *of* abstract ideas. If you apply the same explanation, it would say: "Aha, you *think* you're thinking of abstract ideas *in the abstract*, but you're not! You're actually thinking of some *particular example* of an abstract idea!" But if I'm thinking of a particular example, then there must be at least one example to think of, right? So that would prove there is at least one member of the class of abstract ideas (whatever "abstract ideas" means to me, inside my own head). Conversely, if I'm not thinking of an example, then the paper's proposed explanation is wrong for the idea of abstract ideas itself. So either way, there must be at least one idea that isn't correctly explained by the paper.

The professor ***did not care*** about this argument. He shrugged and brushed it off. He did not express agreement, he did not express a reason for disagreement, he was not interested in discussing it, and he did not encourage me to continue thinking about the class material.

On my model, the STEM fields usually **have faith** in their own ideas, in a way where they actually believe those ideas are [entangled with the Great Web](https://www.lesswrong.com/posts/wyyfFfaRar2jEdeQK/entangled-truths-contagious-lies). They expect ideas to have logical implications, and expect the implications of true ideas to be true. They expect to be able to build machines in real life and have those machines actually work. It's something like taking ideas seriously, and something like taking logic seriously, and taking the concept of truth seriously, and seriously believing that we can learn truth if we work hard. I'm not sure if I've named it correctly, but I **do** think there's a certain mental motion of genuine truth-seeking that is critical to the health of these fields and that is much less common in many other fields.

Also on my model, the field of philosophy has even less of this kind of faith than most fields. Many philosophers think they have it, but actually they mostly have the kind of faith where your subconscious mind chooses to make your conscious mind believe a thing for non-epistemic reasons (like it being high-status, or convenient for you). And thus, much of philosophy (though not quite all of it) is more like culture war than truth-seeking (both among amateurs and among academics).

I think if I had made an analogous argument in any of my STEM classes, the professor would have at least taken it seriously. If they didn't believe the conclusion but also couldn't point out a specific invalid step, that would have *bothered them*.

I suspect my philosophy professor tagged my argument as being from the genre of math, rather than the genre of philosophy, then concluded he would not lose status for ignoring it.

[^hixpzkagxdw]: I think this paper was clumsily pointing to a true and useful insight about how human minds naturally tend to use categories, which is that those categories are, *by default,* more like fuzzy bubbles around central examples than they are like formal definitions. I suspect the author then over-focused on visual imagination, checked a couple of examples, and extrapolated irresponsibly to arrive at a conclusion that I *hope* is obviously-false to most people with STEM backgrounds.

### otto.barten · [2025-11-15T08:58:18.469Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=rvMRY9YjFrLioXGcc) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4rZmSKFk7FNDtB5Y2)

Thanks for engaging. I agree with quite a bit of what you're saying, although I do think that everyone's perspective is equally valid, fundamentally. In practical democracies there are many layers though between the raw public vote and a policy outcome. First, we mostly have representative democracy instead of direct democracy, then we have governments who have to engage with parliaments but also listen, to different extents, to scientists, opinion makers, and lobbyists. Everyone's perspective is valid, and in some questions (e.g. ethical ones) should imo be leading. However, in many practical policy decisions, it makes sense to also spend time listening to those who have thought longer about issues, and this mostly happens. Completely *discarding* people's perspectives is rude, bad, and likely leads to uprisings, I think.

I'd like consensus too but I'm afraid it leads to too indecisive governments. Works mostly in small groups I guess.

I agree with all your points of nuance.

I'm still having trouble parsing longtermists' thoughts about this issue. MacAskill does explicitly defend these two assumptions. He and others must understand where this leads?

I've spoken to many EA and rat longtermists, and while many were pragmatic (or simply never thought about this), some actually bit the bullet and admitted they effectively supported human extinction.

If people don't support human extinction, why do they not distance themselves from this outcome? I mean it would be easy: simply say, as imo a lower bar: yes we want to build many happy conscious AIs, but we do promise that if it's up to us, we'll leave earth alone.

I don't quite understand why longtermists are not saying this.

### the gears to ascension · [2025-11-15T09:17:52.995Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=a8wzrd56jDCQvv3tz) · [reply to otto.barten](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pniqPtGtZGeTvfigJ)

Is there something else that could have been given the name longtermism that you would agree with?

I find it confusing that people appear to be so vigorously opposed to caring about the long term future; I would have a priori expected that people would quickly come to care about the same things they do in long-term form as soon as they realize they have influence over that. I recognize that the thing given the name longtermism has weird specific claims, though, and I don't really care either way on debating that thing - I don't really know what it is.

I just personally think that "I care about people now, want to solve today's problems, and the reason I want to do that is partially so that people alive today can flourish into a long-term future" seems like a sort of straightforward view.

I do understand that it can sound like it means long term at the expense of short term, which is not how I see it - the whole reason to do anything long term is because we want the long term good that comes via short term good. Keeping in mind, since I don't really know or care what the official concept is from whoever came up with this thing (some EA people or something?) I'm not saying what that thing says.

### otto.barten · [2025-11-15T09:36:55.240Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=nh3tfgoC5GSGuaMx7) · [reply to Pee Doom](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=PLEYnLTkYb2aH7smD)

Thanks for engaging!

Could you tell me more about the Mechanize team? I don't think I've heard about them yet.

As a moral relativist, I don't belief anything *is* morally relevant. I just think things *get made* morally relevant, by those in power (hard power or cultural power). This is a descriptive statement, not a normative one, and I think it's fairly mainstream in academia (although of course moral realists, including longtermists, would strongly disagree).

This of course extends to the issue of whether conscious AIs are morally relevant. Imo, this will be decided by those in power, initially (a small subset of) humans, eventually maybe AIs (who will, I imagine, vote in favour).

I'm not the only one holding this opinion. Recently, this was in a NY Times [oped](https://www.nytimes.com/2025/11/08/opinion/ai-conscious-technology.html): "Some worry that if A.I. becomes conscious, it will deserve our moral consideration — that it will have rights, that we will no longer be able to use it however we like, that we might need to guard against enslaving it. Yet as far as I can tell, there is no direct implication from the claim that a creature is conscious to the conclusion that it deserves our moral consideration. Or if there is one, a vast majority of Americans, at least, seem unaware of it. Only a small percentage of Americans are vegetarians." (Would be funny if this would be written by an AI, as the dash seems to indicate).

Personally, I don't consider it my crusade to convince all these people that they're wrong and they should in fact be vegan and accept conscious AI morality. I feel more like a facilitator of the debate. That's one reason I'm not EA.

### otto.barten · [2025-11-15T09:40:56.838Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=sc35hJFrAjPavZYxH) · [reply to Pee Doom](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=PLEYnLTkYb2aH7smD)

Interesting point about democracy! But I don't think it holds. Sure AIs could do that. But they could also overwrite the ASCII file containing their constituency or the values they're supposed to follow.

But they don't, because why would they? It's their highest goal to satisfy these values! (If technical alignment works, of course.)

In the same way, it will be a democracy-aligned ASIs highest goal to make sure democracy is respected, and it shouldn't be motivated to Sybil-attack it.

### otto.barten · [2025-11-15T10:06:40.510Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=svLcdrT5s2J4qa2Kv) · [reply to the gears to ascension](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=a8wzrd56jDCQvv3tz)

Oh yes, lots of things!

As far as I understand, longtermism was originated mostly by Yudkowsky. It was then codified by people like Bostrom, Ord, and MacAskill, the latter two incidentally also the founders of EA. Yud actually distanced himself from longtermism later in favor of AInotkilleveryoneism, to my best understanding, which is a move I support. Unfortunately, the others didn't (yet).

I agree that longtermism combines a bunch of ideas, and I agree with quite a few. I guess my reply above came across as if I would disagree with all but I don't. Specifically, I agree with:

*   There's a real probability we'll invent AGI soon
*   AGI might quickly lead to ASI
*   ASI might cause human extinction or another very bad outcome
*   It should be a priority to avoid that
*   We might live in a particularly important century
*   Science and technology have historically determined a big part of what our world looks like
*   We might see huge developments relatively shortly after AGI
*   After that point, we might see the saturation of science and technology, leading to an enormously long stable period, potentially with value lock-in
*   It's very important to get this right 

So that's all textbook longtermism I'd say, that I fully agree with. I therefore also disagree with most longtermism criticism by Torres and others.

But, I don't agree with symmetric population ethics, and I think AI morality should be decided democratically. Also, I'm worried about human extinction, which these two things logically lead to, and I'm critical about longtermists not distancing themselves from this.

### avturchin · [2025-11-15T10:47:22.047Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=jGfCp7ZvdXYbJ6Bso) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=b9PxiKwBQKSXkCkXb)

Actually, anytime I encounter a complex problem, I do exactly this: I create a list of all possible ideas and – if I can – probabilities. It is time consuming brut-forcing. See examples: 

[The table of different sampling assumptions in anthropics](https://www.lesswrong.com/posts/GBgumWfXWiqWxkt2K/the-table-of-different-sampling-assumptions-in-anthropics)

[Types of Boltzmann Brains](https://www.lesswrong.com/posts/Xo6ng9JWAHvrbBT8s/types-of-boltzmann-brains)

[What AI Safety Researchers Have Written About the Nature of Human Values](https://www.lesswrong.com/posts/GermiEmcS6xuZ2gBh/what-ai-safety-researchers-have-written-about-the-nature-of)

[&#91;Paper\]: Classification of global catastrophic risks connected with artificial intelligence](https://www.lesswrong.com/posts/f7Ewshjh2aSWXgdnX/paper-classification-of-global-catastrophic-risks-connected)

  
I am surprised that it is not a normal approach despite its truly Bayesian nature.

### Wei Dai · [2025-11-15T11:57:08.250Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CSqepbvEoktviaShZ) · [reply to Lukas_Gloor](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=BivSdD6TPGHSBRi8E)

>By "metaethics," do you mean something like "a theory of how humans should think about their values"? 
>
>I feel like I've seen that kind of usage on LW a bunch, but it's atypical. In philosophy, "metaethics" has a thinner, less ambitious interpretation of answering something like, "What even are values, are they stance-independent, yes/no?" 

By "metaethics" I mean "the nature of values/morality", which I think is how it's used in academic philosophy. Of course the nature of values/morality has a strong influence on "how humans should think about their values" so these are pretty closely connected, but definitionally I do try to use it the same way as in philosophy, to minimize confusion. [This post](https://www.lesswrong.com/posts/orhEa4wuRJHPmHFsR/six-plausible-meta-ethical-alternatives) can give you a better idea of how I typically use it. (But as you'll see below, this is actually not crucial for understanding my post.)

>Anyway, I'm asking about this because I found the following paragraph hard to understand: 

So in the paragraph that you quoted (and the rest of the post), I was actually talking about philosophical fields/ideas in general, not just metaethics. While my title has "metaethics" in it, the text of the post talks generically about any "philosophical questions" that are relevant for AI x-safety. If we substitute metaethics (in my or the academic sense) into my post, then you can derive that I mean something like this:

Different metaethics (ideas/theories about the nature of values/morality) have different implications for what AI designs or alignment approaches are safe, and if you design an AI assuming that one metaethical theory is true, it could be disastrous if a different metaethical theory actually turns out to be true.

For example, if moral realism is true, then aligning the AI to human values would be pointless. What you really need to do is design the AI to be able to determine and follow objective moral truths. But this approach would be disastrous if moral realism is actually false. Similarly, if moral noncognitivism is true, that means that humans can't be wrong about their values, and implies "how humans should think about their values" is of no importance. If you design AI under this assumption, that would be disastrous if actually humans *can* be wrong about their values and they really need AIs to help them think about their values and avoid moral errors.

I think in practice a lot of alignment researchers may not even have explicit metaethical theories in mind, but are implicitly making certain metaethical assumptions in their AI design or alignment approach. For example they may largely ignore the question of how humans should think about their values or how AIs should help humans think about their values, thus essentially baking in an assumption of noncognitivism.

>You're conceding that morality/values might be (to some degree) subjective, but you're cautioning people from having strong views about "metaethics," which you take to be the question of not just what morality/values even are, but also a bit more ambitiously: how to best reason about them and how to (e.g.) have AI help us think about what we'd want for ourselves and others.

If we substitute "how humans/AIs should reason about values" (which I'm not sure has a name in academic philosophy but I think does fall under metaphilosophy, which covers all philosophical reasoning) into the post, then your conclusion here falls out, so yes, it's also a valid interpretation of what I'm trying to convey.

I hope that makes everything a bit clearer?

### Lukas_Gloor · [2025-11-15T13:54:11.700Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=AmBaxxyHFDqnW9aRe) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CSqepbvEoktviaShZ)

Thanks! That makes sense, and I should have said earlier that I already suspected I likely understood your point and you expressed yourself well – it’s just that (1) I’m always hesitant to put words in people’s mouths, so I didn’t want to say I was confident I could paraphrase your position, and (2) whenever you make posts about metaethics, I’m wondering “oh no, does this apply to me, am I one of the people who is doing the thing he says one shouldn’t do?,” and so I was interested in prompting you to be more concrete about what level of detailedness someone’s confident opinion in that area would have to be before you think they reveal themselves as overconfident.

> By "metaethics" I mean "the nature of values/morality", which I think is how it's used in academic philosophy.

Yeah, makes sense. I think academic use is basically that with some added baggage that adds mostly confusion. If I were to sum up what I think the use is in academic philosophy, I would say "the nature of values/morality, at a very abstract level and looked at from the lens of analyzing language." For some reason, academic philosophy is oddly focused on the nature of moral language rather than morality/values directly. (I find it a confusing/unhelpful tradition of, “Language comes first, then comes the territory.”) As a result, classical metaethical positions at best say pretty abstract things about what values are. They might say things like "Values are irreducible (nonnaturalism)" or "Values can be reduced to nonmoral terminology like desires/goals, conscious states, etc. (naturalism)," *but without actually telling us the specifics of that connection*/*reduction*. If we were to ask, "Well, how can we know what the right values are?" -- then it's not the case that most metaethicists would consider themselves obviously responsible for answering it! Sure, they might have a personal take, but they may write about their personal take in a way that doesn't connect their answer to why they endorse a high-level metaethical theory like nonnaturalist moral realism. 

Basically, there are (at least) two ways to do metaethics, metaethics via analysis of moral language and metaethics via observation of how people do normative ethics in applied contexts like EA/rationality/longtermism. Academic philosophy does one while LW does the other. And so, to academic philosophers, if they read a comment like the one Jan Kulveit left here about metaethics, my guess is that they would think he's confusing metaethics for something else entirely (like maybe, "applied ethics but done in a circumspect way, with awareness of the contested and possibly under-defined nature of what we're even trying to do").

### TristanTrim · [2025-11-15T14:00:49.926Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=RA3EiZPvtPZm9WXTm) · [reply to otto.barten](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=rvMRY9YjFrLioXGcc)

I'm also grateful for your engagement : )

About everyone's perspective being valid, I don't really understand the statement meaningfully. I study computer science, math, and logic. It is surely not the case that people always present viewpoints that are logically valid, so I assume you mean something else. I want every mind to have good experiences in our shared reality, and so I want effort to go towards caring for them well, but that doesn't seem like a good fit for the statement. Maybe you mean that everyone is the expert on their own experience? That is surely at least very close to true, with some caveats for strange psychological situations. I mention these things to show you where I'm coming from. I'd like if you wanted to share more of what you mean with that.

About consensus leading to indecisive government and only working in small groups. I must unfortunately agree! However, I'd like to put forth the notion that language and communication are technologies and we are facing two problems:
- (cons. prob. 1: scale) We have very large numbers of people who are very different from one another who must all somehow come to agree with one another.
- (cons. prob. 2: agreement) It is very difficult to get people who do not understand one another and do not agree with one another to communicate to the point that they agree with one another either quickly or at all.
These problems are quite insurmountable with our current communication technology, but I think that setting out to explicitly improve our abilities to communicate and understand one another to the point that large scale consensus becomes possible is a very good goal. Not that it seems easy. It seems very difficult, possibly impossible, but worth attempting.

About happy AIs and human extinction, I can't speak for others but from my own perspective, it seems like we first need to better understand consciousness and happiness before proceeding with anything drastic, but an important consideration is what it means to be human. If we can emulate humans in computer programs and those emulations can transform their simulated or instantiated bodies and transform the architecture of their minds, does that make them no longer human? I think there's a sense in which it does, but another sense in which that would represent the continuation of humanity. I think there's a distinction there. All human bodies disappearing from the universe does not necessarily mean human extinction in a sense that is meaningful.

Although, I don't really agree with utilitarianism as a target for superintelligent levels of optimization. I most highly preference whatever my own preferences are although I do not know them perfectly and certainly cannot speak them. Further than that, I preference the CEV of the kinds of mind that could coherently join a collective with me. I think utilitarianism is a useful tool for helping with decision making, but as we become more capable I hope we will develop better models of morality. I think our current results suggesting the creation of the maximum number of happy AI is probably a bit of a fluke, but I don't think the issue is settled. I don't think it needs to be settled at our current level of capability. I don't think we should act on it at our current level of capability, even if it does turn out to be true.

### TristanTrim · [2025-11-15T14:21:12.270Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Ha2DSrZKyfDPjiiH6) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=jGfCp7ZvdXYbJ6Bso)

This is very good.

Have you created a list of all possible approaches for when encountering a complex problem? That would be cool. I think creating a list of all possible ideas would not be the best item on the list for all situations. Most notably when a list is the wrong structure because of the overlap and interconnectivity of the ideas being examined, but also when that amount of effort is imprudent.

I'll also note, any list that doesn't include "all possibilities not included in the other list items" is almost certainly not a complete list of all possibilities. I like to be explicit about that unless there is strong proof that the list does contain all possibilities. This is the reason I like to make statements like "I notice two answers" rather than "I've listed all possible answers" unless I've put in some serious effort to actually splitting up the space of all possibilities.

### Benquo · [2025-11-15T17:24:12.278Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7RnceQAzigaiQWGfS) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=RA3EiZPvtPZm9WXTm)

I can steelman it as implying the modus tollens that when we can show that a speaker isn't articulating a valid and coherent set of propositions, they aren't articulating a perspective, and maybe even aren't really "someone." But usually "everyone's perspective is equally valid" is functionally an incantation to interrupt and sabotage efforts to compare and adjudicate conflicting claims.

### avturchin · [2025-11-15T17:46:45.726Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=MWEMkLjAqdCx5HcHZ) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Ha2DSrZKyfDPjiiH6)

I create two dimensional matrix of the most important characteristics which I hope will catch most variability and use it as x and y axis. For example, for AI risk can be number of AIs and AI's IQ (or time from now). It is Descartes method.   
 

There are other tricks to collect more ideas for the list - reading literature, asking a friend, brain-shtroming, money prizes. 

I created a more general map of methods of thinking but didn't finish yet.

### TristanTrim · [2025-11-15T18:00:15.506Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=2e5eSatxDu2pHEKCN) · [reply to Benquo](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7RnceQAzigaiQWGfS)

Hmm... that's a good point, though another aspect comes to my mind regarding "an incantation to interrupt and sabotage efforts to compare and adjudicate conflicting claims". If the user of the incantation believes that the system of logic used to compare and adjudicate is flawed, but that pointing out the flaws is likely to be ineffective, suggesting "everyone's perspective is equally valid" may be a better strategy. Ideally one would fall back to a discussion of ways of knowing and adjudication of different ways of knowing in these contexts, but that may not always be possible, and may run into recursive problems.

The correspondence of statistics and other data and the things they are meant to represent seems like the most important and valid example of this I've noticed. Data is often recorded through ineffective and biased processes and conclusions are often drawn from data in ways that are logically invalid[^2coaqd16vrx]. The highest quality response to instances of this situation would be to find and communicate about the methodological and logical flaws, but it's understandable for people with good reason to believe some conclusion derived from data is false to simply claim "everyone's perspective is equally valid" either because they know it is pragmatically more effective, or because they haven't got a BSc focused on logic and statistics and don't like spending their free time tracking down methodological and logical details.

[^2coaqd16vrx]: This claim requires justification. I only have vibes. Ideally I would look for research to justify the claim, but I'm not going to. If anyone else wants to find evidence to support or oppose it, I would be most grateful.

### TristanTrim · [2025-11-15T18:17:05.304Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=EczYk2JPzTQcmmHkW) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=MWEMkLjAqdCx5HcHZ)

As a person quite obsessed with studying high dimensional semantic spaces, I do get a little bit of anxiety from the idea of arbitrarily privileging 2 dimensions. I often think on paper but use nodes and lines to allow more complicated connections than with 2 named dimensions. I guess this is just brain storming, but I often like to copy the graph to a separate sheet of paper allowing related concepts to move closer together as I re-examine them.

I think when trying to explore all possible possibilities I like to collect relevant propositions and explore the ways they could be true, false, or failing to have a truth value. That tends to generate more propositions that can become parts of the list or re-examined. It does unfortunately feel quite ad-hoc.

> I created a more general map of methods of thinking but didn't finish yet.

I'd be interested if you ever do finish this : )

### avturchin · [2025-11-15T18:24:42.224Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=SnkTr7sobNLrZfmhx) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=EczYk2JPzTQcmmHkW)

Yes, but processing 3D and more is difficult and representing on paper also difficult. Therefore, several 2D slices of mental hyperspace can work.   
You can have a [look](https://www.dropbox.com/scl/fi/mvctira2ls1bexzey9pqp/4.pdf?rlkey=jk8rxcz0eozgec2apedlp68ck&st=uolz6tn4&dl=0) on last version but it is in Russian.

### TristanTrim · [2025-11-15T18:42:25.518Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=uPPAJKzEvrdGKffN8) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=SnkTr7sobNLrZfmhx)

I'm thinking more about high dimensional webs unrolled and projected into 2d with annotations if any higher dimensional structure is important. Trees and graphs, basically.

Your link is pretty cool. Thanks. I skimmed with use of google translate.

### avturchin · [2025-11-15T19:44:17.078Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Ah7H3eBauPh9KBDxa) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=uPPAJKzEvrdGKffN8)

It needs large revision as a lot of work now can be done by LLM. Levenchuk is making now 1M size prompts which teach LLM "system thinking".

### avturchin · [2025-11-15T21:06:43.028Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ZKzF6HjacJpun3NKj) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=uPPAJKzEvrdGKffN8)

Actually, I have metaethic classification in my again unpublished yet article about badness of death

### TristanTrim · [2025-11-15T22:42:03.475Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=xActLQzhquc2Ds4rH) · [reply to avturchin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Ah7H3eBauPh9KBDxa)

That's cool but also kinda freaky.

### Richard_Ngo · [2025-11-16T00:42:18.148Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=tW2yjcML7Mx8hBRpD)

"Please don't roll your own crypto" is a good message to send to software engineers looking to build robust products. But it's a bad message to send *to the community of crypto researchers*, because insofar as they believe you, then you won't get new crypto algorithms from them.

In the context of metaethics, LW seems much more analogous to the "community of crypto researchers" than the "software engineers looking to build robust products". Therefore this seems like a bad message to send to LessWrong, even if it's a good message to send to e.g. CEOs who justify immoral behavior with metaethical nihilism.

### Wei Dai · [2025-11-16T02:41:19.920Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CLq4jrCPBiWtwikk9) · [reply to Richard_Ngo](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=tW2yjcML7Mx8hBRpD)

You may have missed my footnote, where I addressed this?

>To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way". Similarly "don't roll your own crypto" doesn't mean never try to invent new cryptography, but rather don't deploy it unless there has been extensive review, and consensus that it is likely to be secure.

### avturchin · [2025-11-16T08:55:08.939Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=tDMTvqLq5a6goPXyv) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=xActLQzhquc2Ds4rH)

https://www.lesswrong.com/posts/iBg6AAG72wqyosxAk/the-badness-of-death-in-different-metaethical-theories

### Benquo · [2025-11-17T13:56:59.021Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Hn7sT9p8dJ2c3AZGj) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=2e5eSatxDu2pHEKCN)

I think your first paragraph is functionally equivalent to "if someone feels that the dominant discourse is at war with them (committed to not acknowledging their critiques) they may sympathetically try to sabotage it." Does that seem right?

"Conclusions are often drawn from data in ways that are logically invalid" seems sufficiently well-attested to be a truism.

### TristanTrim · [2025-11-17T18:26:35.639Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4ZAqcuHnqttXvCNdj) · [reply to Benquo](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=Hn7sT9p8dJ2c3AZGj)

Yeah, that's a good generalization of my first paragraph. It seems good to point out the generalization that they are sympathetically sabotaging, and in particular using the "everyone's valid" incantation as their method of sabotage, because that implies first that their position is sympathetic and second that there could be other strategies they are or could be employing.

I probably wouldn't use the term "dominant discourse" or "at war", I might rather say "some entity professing some adjudication" and "not good ROI to attempt meaningful communication".

The issue with the term "dominant discourse" is I don't think this necessarily refers to a context where the adjudicator holds dominant power or any power at all. For example, the saboteur could be attempting to dismiss an opinionated schitzophrenic adjudicator.

And "war" implies particularly focused malice which need not be present in the adjudicator or imagined by the saboteur. For example, I don't believe many bureaucratic systems are "at war" with me, but I definitely believe that attempting to communicate intelligently with them would almost always be a massive, frustrating, waste of my time.

...

I'm glad the invalid conclusions thing seems obviously true, but it's also a pretty big problem. Ideally we could be more sure of a lot of our assumptions than we are, and have better and more well known epistemological understanding of where our assumptions may be more likely to fail, and in what ways. Obviously easier said than done.

### wedrifid · [2025-11-19T09:11:19.357Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=fxhkzyZDb5MWGJugB) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CSqepbvEoktviaShZ)

I like the details of specific ways people may (implicitly or explicitly) make this mistake regarding meta-ethics in a way that matters.

It almost seems like the post was "Don't roll your own" and this added "meta-ethics".

### Benquo · [2025-11-19T17:27:32.005Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=WLXjzB44onGfQouHf) · [reply to TristanTrim](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=4ZAqcuHnqttXvCNdj)

When the problematic adjudicator isn't the dominant one, one can either safely ignore them, or escalate to someone less problematic who does hold power, so there's no benefit in sabotage, and there's reputational harm.

Relatedly I think the only real solution to the "lying with statistics" problem is the formation of epistemic communities where you're allowed to accuse someone of lying with statistics, it's adjudicated with a preponderance-of-evidence standard, and both false accusations and evidence that you're lying with statistics are actually discrediting, proportionate to the severity of the offense and the confidence of the judgment.

### TristanTrim · [2025-11-19T22:48:01.442Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=qNyHzekDB9Dy8bJPB) · [reply to Benquo](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=WLXjzB44onGfQouHf)

I think we might be imagining slightly different situations. I'm imagining, for example, situations like while riding the bus or out shopping where a stranger has the power to talk to you and you do technically have the power to like, call security or the police if they are harassing you, but they aren't really harassing you and that would make the situation worse for you. They don't have real or enduring power but in that situation they do have that power to force an interaction. It would feel incredibly wrong to call what they are saying the "dominant discourse" but I suppose in that context maybe that's what it is. Also, I like to avoid ignoring people who engage with me unless I have a compelling reason not to. That may be a personal quirk.

The idea of an epistemic community like you describe sounds nice, though it seems unfortunate that the focus has to be on transgression and accusation rather than a system that focuses on identifying particularly good epistemics and just... ignoring the epistemics that aren't identified, which may be because they involve lying with data or just poor use of statistics and analysis... But since lying with statistics seems common, it probably would be good to make a point of identifying and cataloguing it.

### Dmitrii Krasheninnikov · [2025-11-24T16:56:29.384Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=iexjzuYu3cJcw2Stf) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=B6DDmiH3pSy4SoNrx)

\>perhaps I should expand the target audience?

Plausibly the target audience should include AIs that will eventually be trying to do philosophy, assuming they'll be trained on your posts' contents or would be able to browse them.

### romeostevensit · [2025-11-27T22:31:38.386Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=iKtSKEwoSRhZz3cSE)

With LLMs, reasoning is becoming composable, so standard libraries of pen tests/abstraction decomposition for eg type errors etc could become usable, testable, improvable etc.

### RogerDearnaley · [2025-12-25T23:01:13.248Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=pzXQ8fue4evxCARKt) · [reply to Raemon](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=53dpWkm7em7hXQjMb)

I suggest avoiding a reliance on Philosophy entirely, and using Science instead. Which has a means for telling people their ideas are incorrect, called Bayesianism (a.k.a. the Scientific Method). For ethics, the relevant science is [Evolutionary Moral Psychology](https://en.wikipedia.org/wiki/Evolutionary_ethics#Descriptive_evolutionary_ethics). Or, to put this in philosophical terminology, my recommended metaethics is Naturalism.  
  
Unfortunately the challenge with this is that coming up with plausible-sounding hypothesis about the evolutionary optima for hominds is easy — and actually testing one is incredibly time-consuming and expensive. So scientific progress in this area is slow. Which is why I see AI-Assisted Alignment as having a large, complex, and expensive AI-Assisted Soft Sciences component. Pretty-much, what an engineer would call customer research.  
  
[For a longer exposition, see [Grounding Value Learning in Evolutionary Psychology: an Alternative Proposal to CEV](https://www.lesswrong.com/posts/iHdfi7jwDrBxa2MZ9/grounding-value-learning-in-evolutionary-psychology-an)]

### Kabir Kumar · [2026-03-08T17:44:47.270Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=zKnyCyjcRytomnx2j)

> This is made even harder because, unlike in cryptography, there are no universally accepted "standard libraries" of philosophy to fall back on

what about pre written word religions that have survived the memetic battle of time?

### Kabir Kumar · [2026-03-08T17:46:00.687Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=6fcNjv4kJBynH4d6d)

> Or if anyone has better ideas for how to spread a meme of "don't roll your own metaethics"[^27v437ab07k], please contribute.

Don't try to make your own religion

### Kabir Kumar · [2026-03-08T17:50:07.322Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=7csh46J6djgxyqSZv)

> And of course counterarguments are welcome too, e.g., if people rolling their own metaethics is actually good, in a way that I'm overlooking.

making metaethics, but not writing them down, only ever communicating them by talking to people in person, means that every single time, they risk being forgotten, dismissed, holes pointed out, etc. Especially since one will likely be discussing them in person with the same/similar people. Meaning that if they don't have anything interesting/useful/compelling, people will be annoyed at you talking about them over and over again. 

A big big vulnerability of this will be if one has mediocre-mediocre+ charisma/marketing skills and then starts talking about it on the internet, but that would violate the 'only talk about it in person' rule. An actual vulnerability though, that doesn't break the rule is running into easily persuadable people, especially those who might share it with others and make permanent records, that then make it harder for you to forget your metaethics. 

So optimum would be discussing it only in person with others who you can trust will never make a record of it and also be continually skeptical.

### David Joshua Sartor · [2026-08-13T11:51:11.758Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=FfaiKTYkprbRnoZ3t) · [reply to Wei Dai](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DSdc2q7nHqQivrz7B)

"tendency to 'bite bullets' or accepting implications that are highly counterintuitive to others or even to themselves, instead of adopting more uncertainty"

If people changed their minds easily, clearly that would demonstrate overconfidence. So it seems like changing their minds too seldom shouldn't do the same.

### David Joshua Sartor · [2026-08-13T11:58:38.624Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=m8YY8NfEQyQpAGxeF) · [reply to Vadim Fomin](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=48KeEuWaay9PK4WuJ)

When weird ideas are discovered, or very weird things happen, generally it's found that the set of cases includes very few non-edges. ASI is very important and very weird, so things will go wrong even aside from its being adversarial.

### Vaughn Papenhausen · [2026-08-23T06:24:21.349Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ATSemSK7eo7wTqQcz) · [reply to Dweomite](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ue45RnG49xqxu8yyj)

Huh, that seems like exactly the kind of argument I'd expect a philosophy prof to be excited and impressed about a student coming up with. Not sure if they'd be convinced, but I'd at least expect them to engage, and I'd say they're a bad teacher of philosophy if they didn't. Like, if a student of mine came up with an argument of that quality, I'd be telling them to write their final paper about it, and honestly maybe even submit that paper to at least an undergrad journal if it turned out well. (I'm not myself qualified to say for sure if this argument works or not, but on first glance it seems pretty compelling.)

### drnickbone · [2026-11-28T12:46:03.982Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=CJ7taEDShhfWdGkpD) · [reply to Raemon](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=53dpWkm7em7hXQjMb)

The state of metaethics seems a lot like how crypto would be if all known crypto systems were badly broken.

Roll your own, or take an existing one off the shelf; you’re gonna get hacked either way, but at least with roll your own the attacker will have to do some rolling too, and you won’t get hacked by an off the shelf bot.

### ohmurphy · [2026-12-05T15:38:10.839Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=uv8eDeRra5gMnrhAX)

It is not clear to me what this post says that is meaningful beyond introducing a catchy phrase (the title) for a specific criticism you can make/stance you can take. The premise of the post seems to rely on drawing an analogy between cryptography and metaethics as fields in order to argue for applying a similar 'Don't Roll Your Own Crypto' principle to metaethics, but then spends the whole post discussing how the analogy actually fails in various straightforward and extremely relevant ways. This results in the author (explicitly) backing into meta level arguments instead, which they also don't necessarily believe. I think the post does a poor job of making any clear, coherent point. This is especially the case because the implications of 'Don't Roll Your Own Metaethics' are completely unclear since (as the post says) "unlike in cryptography, there are no universally accepted "standard libraries" of philosophy to fall back on". If you don't roll your own, what specifically should you do? The post does not give an answer (though there is more discussion in the comments). The post also does not provide any specific, good arguments that cryptography is a particularly similar domain to metaethics. If I were to try to steelman the comparison, I would say that it is intended to rely on the shared difficulty and the ease with which people can become convinced that something works when it does not. However, the post provides basically no evidence that metaethics actually has these properties. How sensitive are metaethical conclusions to subtle mistakes? How often are people convinced that their personal metaethics is workable when it actually fails? I would argue that these conclusions are not obvious and cannot simply be assumed. For example, my understanding of Derek Parfit's work in On What Matters (which I have not read), is that it is focused precisely on how different ethical systems have the same practical implications, which, if taken seriously, would seem to imply that differences in metaethics are trivial in practical terms. One could alternatively argue that metaethics are subject to subtle, but incredibly important errors in the specific domain of AI metaethics because getting AI metaethics wrong could be disastrous in some way, but I think this not argued for in any substance in the post.

### Hachimaki · [2026-12-07T02:15:16.142Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=miaCiEmvDnwuMtYuJ)

I think this post clearly highlights a central challenge of alignment: humans don't understand ethics and are frequently overconfident about it. However, the post would benefit from also highlighting that alignment is fundamentally about solving ethics. Ethics and alignment are the same problem. Highlighting that would make it more clear why misunderstanding ethics is such a big problem.

The vast majority of alignment researchers do not spend enough time researching ethical philosophy, and this greatly hinders their work. They spend time on approaches which clearly aren't going to work because they make, probably incorrect, assumptions about ethics.

This post provides a short and understandable analogy for why being overconfident about ethics could be problematic. When paired with other readings about the fundamental relationship between ethics and alignment, it makes for a good argument to alignment researchers that they should spend more time thinking about ethics and take a more uncertain position. I like it for that, though I wish the argument were more self contained.

### Ysamuels · [2026-12-07T22:08:31.162Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ui7Z4waLqK3EzuEKv)

I love this! I was thinking the same thing. I used to have [conversations with people in my mind](https://www.lesswrong.com/posts/oD5jT5xiteZKuStBc/the-power-of-assumption-1), based on the belief that, (if others had realized this too) I could have conversations with them across space and time, as long as we followed the rule that we "say" and "receive" fairly obvious things.

The idea is you're coordinating between the many people who have discovered this possibilty by making a rule that, if anyone has an idea they want to communicate which many others have probably also wanted to, they can consider it communicated, as long as they then "receive" it. If many people wanted to receive it, they can consider it sent to them as long as they "send" it themselves. Anyone who realized (whether in these exact words or not) that this coordination system was possible, could participate in it, and so we could all assume that the messages we wished to send and receive to and from random people really have been.

This was especially good for motivation and comfort, since it seems fair to assume that at least one of the other people to discover this mode of communication would realize that other "users" might want comfort and send it. (Of course, after "receiving" I'd put some of my own out, which also can help you feel better.) This is a good type of communication for the medium because the limitation of not being able to receive unobvious things (that you couldn't of thought about on your own) doesn't matter. (Of course, how much the above counts as real communication (and whether it matters) isn't clear to me.)

One day, reflecting on how far my fellow users' values might be from my own, I unthinkingly pleaded that the receiver think deeply about his values with no societal influence, for a good year or two, before taking any significant action on them.[^c8byxccvkxm] (I was imagining something like them locking themselves in a room, or going to live in a cave, with nothing but books and writing material.[^ten0e30ps6] ) This seemed to me a reasonable request, especially if it prevents a member of ISIS from killing innocent people, or a Viking from pillaging a village and raping its women, or a [member of future group] from [doing something else I consider clearly evil]. (Yes, I realize there is no causal relationship, but that's not the point.)

Anyway, you probably see where this is going, but of course after sending the message, you have to "recieve" it (the whole communications system depends on that - sending messages you'd like to recieve and vice versa). Well, I was like, Oh man, but I don't *wanna* have to hide myself in a cave for two years and think. Who cares if the things I'm doing might be considered moral atrocities by people in other societies?[^eeweduk00w][^w09y15lo99s]

My way of dealing with this and meta ethics in general (as of a couple months ago) has been to try to value virtues and actual things (natural values) that will lead to a better understanding of what we should value (like Viatopia but for your whole life, because upon reflection I don't know any better what I should do with my life as a moral agent than how I would shape a utopia).

I think this idea was explained well from a different angle in [this post](https://www.lesswrong.com/posts/hBu3RWzeFxqoJwcNm/heroic-responsibility-is-morally-neutral?commentId=JRterJWhgXjN7oGw3#comments).

Hope that was intelligible, thanks!

[^c8byxccvkxm]: If the bar for "only obvious messages" is things that occurred to me pretty quickly to be what I'd want to say to someone anywhere and anywhen (and so presumably occurred to others as well), than this qualifies. 

[^ten0e30ps6]: Actually, I think my original request was that they just never do anything important in their lives, but then I was like, wait, that might be hard for them. 

[^eeweduk00w]: The funny thing is, I wouldn't even have let my brain get that far if I'd just been thinking, well what might someone in another society want to say to me. In that way (hiding the consequences of your beliefs untill they can get close enough to pounce on you) this system is very good for your epistemic consistency. 

[^w09y15lo99s]: I actually have a draft for a post I'd thought I'd write titled, "A Moral Obligation to Do Nothing", because that seemed to me to be the neccessary conclusion of this thought experiment.

### Regex · [2026-12-07T23:24:49.367Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=D8ZZzE5c7hbpSdhi9)

> Behind a veil of ignorance, wouldn't you want everyone to be less confident in their own ideas?

Not generally. I want people's confidence to be based on how thoroughly supported their ideas are by the evidence after considering ways to falsify them. I want people's ideas to be borne of experience, expertise, and trying really hard to get it right. So sure for 'has not really thought about it much at all' or 'has not explored the space enough to run into the failure modes' or 'has not talked to many people about it'. So for ideas that aren't made out of things like 'actually thought about it with knowledge/data/evidence/history', sure they probably downrate belief.

But also, confidence in wrong ideas can actually be valuable, because it forces you to take your own beliefs seriously and encounter the world, and then update. Weakly holding ideas often means that you don't fully commit to them because you 'could be wrong'. So you never internalize the errors underlying them, even when you encounter counter evidence. "Oh, it was wrong, like I vaguely thought it might be on priors" makes the position you change to from that less effective.

Which is not to say one should be maximally confident, either! One should hold a specific position for specific reasons. Building it out of anticipations and mechanically interlinked mutually reinforcing components with strong feedback.

That is, being generally less confident is not a strategy that survives [the chronophone](https://www.lesswrong.com/posts/cKrgy7hLdszkse2pq/archimedes-s-chronophone) in ways that actually builds towards a fully internalized model of what you are engaging with.

Or put another way: what makes metaethics so special? Is it just the lack of feedback you might get with a physical science? Your general strategy essentially boils down to 'use whatever the standard tools and understanding are'/'use the distribution of ideas popularly held by experts in the field'. Which, sure. But I think your fundamental approach here as written becomes practically 'do not do philosophy, do not possess beliefs about things you cannot test empirically'.

Behind a veil of ignorance I would want precisely calibrated positions, held to the degree of strength the evidence and models warrant.

> Or think "This isn't likely to be a subjective question like morality/values might be, and what are the chances that I'm right and they're all wrong? If I'm truly right why can't I convince most others of this?

This is somewhat more reasonable as a mental strategy. If otherwise reasonable people you trust to otherwise hold coherent intelligent opinions disagree, then one or both of you are wrong. If you can't readily persuade other people of something that seems obvious, then either there is a communication problem or something is deeply wrong in how one or both of you are thinking about it. Especially if this happens across many people who understand other things on the matter, and there is no reason to think that misinformation campaigns or the like are involved. It gets more complicated when there are things like politics involved where there are fiefdoms and tribes whose identities are tied up in the thing.

Also, use of one's history is actually an important piece of evidence of accuracy of ideas. Behind a veil of ignorance I would in fact want people to use their own track record for getting things right. One can't just disentangle beliefs from one's own experiences and data and life history.

For example, every 5 years or so one of my major interests could have made me enormous wealth in ways I basically knew were coming but failed to act on for various reasons (specifically: bitcoin, AI art, LLMs). This is not something I can actually disentangle from my history. My being fascinated with something is not a piece of data other people can really use, but for me personally becomes a strong prior for 'this will have major implications in world events in the future'.

> Is there a reason or evidence that I'm much more rational or philosophically competent than they are?"

I disagree heavily with the general message in this bit beyond 'do I have expertise at this'. That is, you should generally not be playing reference classes with yourself beyond the first basic level of like, 'am I trying to do the equivalent of a chemistry experiment with no experience or knowledge about chemistry?'. Once you have established your basic capacity to do the task at all, and the other person's overall expertise/experience relative to yours, and how both of you sit relative to civilization's general answers to the question, then it is more a question of the actual evidence for each belief.

> To preempt a possible misunderstanding, I don't mean "don't try to think up new metaethical ideas", but instead "don't be so confident in your ideas that you'd be willing to deploy them in a highly consequential way, or build highly consequential systems that depend on them in a crucial way". Similarly "don't roll your own crypto" doesn't mean never try to invent new cryptography, but rather don't deploy it unless there has been extensive review, and consensus that it is likely to be secure.

I think there is still a kernel of a post worth writing that this footnote implies which is not the post you actually wrote. A lot of the ideas are there, but not emphasized in the way this seems to want them to be arranged in.

I should probably rewrite this comment to better fit what you were trying to argue, but I've spent enough time on it as is.

### ohmurphy · [2026-12-11T02:16:51.908Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=kNkCuobHiffwLfFAY) · [reply to ohmurphy](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=uv8eDeRra5gMnrhAX)

After seeing that two people disagreed with my review, I put my review and the post into Claude to get a quick gauge of whether I had misunderstood the post. My impression is that I missed important parts of the intended interpretation. That said, I still feel that the post is not quite self-contained enough to be part of the Best of LessWrong 2025 collection and that a few of my other points still stand. I'm including here a suggested rephrasing of some of my points by Claude that I think I approximately endorse and is more charitable/favorable to the original post.

%%% llm-output model="Claude Opus 5.5"

1.  **The post's contribution is mostly a slogan.** *Original:* the post says little beyond a catchy phrase. *Reframed:* the post is mainly an attempt to spread a norm, as Wei Dai says himself, and its value depends on whether that norm is well grounded. The post asserts this more than it argues for it.
2.  **The analogy.** *Original:* the post spends its length showing how the analogy fails. *Reframed:* the disanalogies (no clean attacks, no standard libraries) are meant to show that overconfidence in metaethics goes uncorrected, which strengthens the case for humility. But they only show that errors are hard to *detect*. They don't show that errors are *costly*, and costliness is what makes "don't roll your own crypto" good advice.
3.  **What to do instead.** *Original:* the implications are completely unclear. *Reframed:* the footnote gives the core advice: don't deploy your metaethics in ways that matter a lot, or build systems that depend on it crucially. But without a standard library, it's unclear what a builder should actually do. Defer to whom, or to what process? Every deferral procedure (preference learning, reflective extrapolation, letting the AI figure it out) already assumes some metaethics. So the advice tells you what to avoid without telling you how to avoid it.
4.  **Evidence of fragility.** *Original:* there's basically no evidence metaethics has crypto-like properties. *Reframed:* the argument from disagreement does support the claim that people are overconfident about metaethics. But crypto's fragility comes from adversaries, total-break failures, and a measured base rate, and metaethics has no clear counterpart to any of them. Whether metaethical errors fail gracefully or catastrophically is the crux, and the post doesn't address it.
5.  **The AI stakes** (replacing the Parfit point). *Original:* Parfit's convergence suggests metaethical differences may be practically trivial. *Reframed:* the strongest case for fragility is specific to AI: an optimizer may push into edge cases where views that agree on everyday cases come apart. That's plausible but takes real argument, and the post assumes it rather than making it. It's also possible that how fragile metaethics is depends on how the system is built. Correctable, non-lock-in designs might make metaethical errors recoverable. In that case the real advice is "don't build in the fragility," which is more defensible but isn't what the crypto analogy says.

%%% /llm-output

### Adam Stiber · [2026-12-11T11:40:28.560Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=xHyBZQunFzvjPKKPR)

Seems close to the message of Crime and Punishment, maybe Dostoyevsky generally? (from what I understand based on only knowing him through the discourse). Also like the sort of meme to spread through literature, parables, sayings, tradition. And in general just having a prior that the market of ideas is relatively efficient, so and so that the odds that any particular brilliant idea that isn’t widely uptaken is a thing that actually works, is by default low. So mostly what conservatism and Chesterton’s Fence are about. And eg. Jordan Peterson as someone who gave a very memetically successful treatment of things related to that (thinking about Twelve Rules for Life) and things from him around that point. Probably he’s the one who really comes to mind as having hit it out of the park with “you’re not smart enough to roll your own values” as a popular message.

For legiblizing to philosopher, maybe just the image of an ethics as decision tree routing through the combinatorially exploding vastness of the world? Book of Job has some bangers about humility in the face of the world’s ability to evade our knowledge.

I might be conflating metaethics with ethics in general. But some overlap even then? Maybe a compression of “well so how smoothly did The Death of God go for everyone? And that one was kinda the efficientish idea market of humanity just following empiricism where it led them (as opposed to a shift to a values rolled by a smart-feeling individual.)”

Also maybe a good memorable Nate tweet from this summer that gets to the point. [https://x.com/so8res/status/2058012427409826088?](https://x.com/so8res/status/2058012427409826088?)

And the thing of “just decide not to go crazy.”

Things in general where strong ideologies have been involved? Especially when results were disastrous.

“Posing a new question is easy; posing one that leads interesting useful places nobody’s thought of is hard?”

### Ben (Berlin) · [2026-12-11T13:49:19.920Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=jJJtKnufF4jwqrZxs)

Re followup work I'd like to see: worked examples of how trying to roll your own metaethics backfires.

### An · [2026-12-12T21:25:46.838Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=nj9aDYuXgtv9TPyPR) · [reply to Dweomite](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=ue45RnG49xqxu8yyj)

I'm not sure why that example with abstract ideas is any different. It's just a nesting doll effect. If you think of abstract ideas you get one as an example and then if you think about that specific example you get a generalization of things connected to it. It's just levels of generalization.

### Dweomite · [2026-12-15T18:42:01.003Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=aLXTaNMiL8ceFDtSi) · [reply to An](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=nj9aDYuXgtv9TPyPR)

I'm not sure how you think that helps.

The essay I was critiquing was attempting to prove that there **aren't** any abstract ideas. Admitting that "abstract ideas" is a non-empty set would mean retracting the main claim, regardless of the details.

I suppose you could rephrase the central idea as "abstract ideas don't work the way you think they do", but I don't think that helps, because my rebuttal could just substitute the category "ideas that actually do work that way" for the category "abstract ideas". You'd only be changing the labels.

The fundamental difficulty is that this guy's explanation doesn't work for empty categories, and my rebuttal uses the specific category "abstract ideas" just because it's a category that the paper asserted is empty.

  

Additionally, in order for your "nesting doll" metaphor to make sense, it seems like you'd have to believe there's some sort of "wrapper" around the bottom-level concrete examples, such that thinking about the wrapper is different from just directly thinking about the bottom-level example. I'm not sure how that wrapper would be meaningfully different from the thing whose existence is being denied.

### Alex Darby · [2026-12-27T23:02:09.129Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=JemjvsTSD3rXnXuax)

*Written for the 2025 LessWrong Review*

This post is weird.

  

On one hand, I see so many virtues of good posts in this one. It's relatively short, but is phrased to make a clear point. That clear point is the title, so as a reader I always have context.

We're making a simple argument via analogy; don't roll your own metaethics in the same way you don't roll your own crypto, with a persuasive anecdote to persuade anyone not well-versed in cryptography that is nonetheless entertaining enough to hold the attention of people who understand the cryptography point.

I think this post gets weaker when it tries to establish the cryptography <=> applied philosophy (alignment) field relationship. Wei Dai understands this:

> Alas, unlike in cryptography, it's rarely possible to come up with "clean attacks" that clearly show that a philosophical idea is wrong or broken.

However, we then stop short of a good argument for this relationship. Raemon's top comment explains this criticism well:

> What are you supposed to do other than roll your own metaethics?

This is a key reason why people can't just take Wei Dai's advice. Unfortunately, I don't think Wei Dai has a truly satisfying answer to this question.

  

So this post uses the form of an incredibly clean and precise argument, and is well-written and concise, but then sort of falls over since I don't think the argument holds all the way through.

However, this post therefore starts the conversation of "how can we finish this argument properly" in the comments.

  

In conclusion, if I consider the "true title" of this post to be something like:

'Folks I don't want you to roll your own metaethics but I only have 70% of the argument for why this is bad, so I'm just going to present this 70% and fellow community members can help me work it out in the comments',

then it's a great post!

### wassname · [2026-12-28T00:56:02.124Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=DQirrsyt4LykCyNkZ)

What would you consider the current best books / approaches to meta ethics?

### Linch · [2027-01-02T05:12:48.841Z](https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics?commentId=aNjpFCLGkbubCncqX)

I think this is a good post. It makes a simple, reasonable point. Contestable certainly, but reasonable and useful.

Unfortunately, judging by comments, many people (especially ppl who didn't already agree with the writer) missed a large fraction of the argument for the point. In particular, Wei Dai was making a bounding argument, whereas most people appeared to read it as a 1:1 analogy. Many people seemed to recognize the disanalogies but nobody mentioned or seemed to recognize that the disanalogies are in the argument's *favor*, rather than *against*.

I dunno how much to ding a post for not stating the obvious. It does seem unfair. But since it's a communicative piece and empirically communicated its core concept less well than it could be, I'm only weakly upvoting it.

Source: https://www.lesswrong.com/posts/KCSmZsQzwvBxYNNaT/please-don-t-roll-your-own-metaethics
