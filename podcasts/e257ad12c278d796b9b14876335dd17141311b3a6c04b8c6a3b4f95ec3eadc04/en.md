# Big New Announcement with Dario Amodei (EXCLUSIVE)

Source: https://www.youtube.com/watch?v=GZ5yON9Bhpk  
Episode: Youtube-GZ5yON9Bhpk-a2715fd880c4  
Publisher: Cleo Abram  
Published: 20261217  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:0b67b79d1085e3194ac3a6536bea816ed9e5241112ab8b2bfa149a6b909fed41  
Schema: compact-v3  
Segments: 780 (S00001–S00780)  
Segments fingerprint: blake3:640d45ce507bc1f4b1bffc1aa2045ab6353312c9cb961a6fffb71884c8f4928d

## Chapters

- How do we make sure AI goes well? (S00001–S00013)
- Why did he get into AI? (S00014–S00035)
- Why does AI keep getting better? (S00036–S00068)
- What is the race to the top? (S00069–S00150)
- What are the odds AI goes wrong? (S00151–S00186)
- How do they decide what to build next? (S00187–S00217)
- Did they drop their safety pledge? (S00218–S00249)
- How good is AI right now? (S00250–S00279)
- What is genome gazing? (S00280–S00321)
- What has AI discovered? (S00322–S00372)
- Are these real discoveries? (S00373–S00425)
- Why does health matter so much to him? (S00426–S00451)
- How do they decide what's safe to release? (S00452–S00495)
- Who should control AI? (S00496–S00539)
- Can AI break encryption? (S00540–S00590)
- Why does it feel like only a few people know what's going on? (S00591–S00632)
- Can AI improve itself? (S00633–S00682)
- Is AI sentient? (S00683–S00745)
- What does Dario Amodei want to be remembered for? (S00746–S00777)
- Additional Reading and Watching: (S00778–S00780)

## Full transcript

**S00001**

You ready for this? You are the AI leader warning about the extreme risks of AI.

**S00002**

For example, misuse by bioterrorists.

**S00003**

From bioweapons to job loss to wiping out all of humanity.

**S00004**

If managed poorly, I even believe that AI could be a risk to humanity as a whole.

**S00005–S00010**

And you're also the leader often building the most cutting-edge AI tools that are automating whole categories of work, creating a wet lab, which has led to this character on SNL. I urge you to urge me to stop. This is a crucial moment where the risk of wiping out all of humanity or dramatically improving the lives of everyone I love get way bigger or way smaller, depending on the choices that we make next. This is a conversation about those choices. Welcome to the Huge Conversation with Dario Amodei.

**S00011–S00013**

You've written a lot about this yourself, and you reckon with that tension. But this audience, we reach hundreds of millions of people. Let's assume that many of them will not have read your writing. What's the complicated version?

**S00014–S00031**

I would go back to when I first started in this field, right? So something like 12 years ago, you know, I was a biophysicist, so I'd, I'd worked in, uh, neuroscience, I'd worked in proteomics to look for cancer biomarkers. And the reason I originally entered the field of AI was that I looked at what we were doing in biology, the, the, just the complexity of it all. You know, think of the trillions of, you know, variants of immune proteins or something like that. Like, it's, it's just, a lot of it is beyond human comprehension, beyond human scale. And I was just starting to see the beginnings of progress in AI, and I said, "I think AI is eventually going to be the perfect technology to make sense of human biology and help to accelerate the cures for diseases and all of that." And so that was what originally drove me to the field. But as soon as I entered it, and, you know, I'd read science fiction, I'd read all kinds of commentary, the idea that these systems are unpredictable, that they're not programmed like a computer. You know, it's, it's more like growing a plant than building a bridge, right? You know the general direction it's going to go, you know the ingredients, but the thing sort of organizes itself and builds itself. And so I think it's that duality that makes them both powerful and makes them more difficult to control in, in a way that we have to think about how we build them. That as we make these systems more powerful, they get generally smarter, they

**S00032–S00035**

put together a picture of the world, and that allows them to do all kinds of things. But at the same time, again, it makes them very cognitively powerful, which means they can be misused, and it means that they're unpredictable. And, and, and so this is kind of a theme that went through all of my thinking, right? I was

**S00036**

one of the first to develop the AI scaling laws.

**S00037**

Mm-hmm.

**S00038–S00055**

Which is the idea that as you put more computation and more data and larger neural networks to train your models, that they get better at every possible cognitive task, from translation to writing code to, uh, summarizing documents to understanding human biology to basically everything under the sun. And the idea that as we continue scaling this up, of course, the positive uses get bigger and bigger, right? You can, you know, cure diseases, you can, you know, write software apps in one click, you can, you know, read a company's financial statements, you can make it cheaper to design chips or solar cells or energy. But at the same time, e- each of those has a destructive version, right? You can make drones, you can make biological weapons, you can, you know, and, and the models, of course, themselves have this unpredictability that makes it hard to fully control how people use them and hard to fully control what they themselves do. And so I looked at it, and I said, "Well, this is going to be maybe the most powerful technology ever," right? I first imagined that around maybe 20, 2018 or so. I looked at the s- what we call the scaling curves, and I looked at, you know, models we had, we had made, and they weren't very impressive. You know, you could use them to, to, you know, to translate a single English sentence into a single French sentence. But I said, "Look at the trend." Not many people wanted to look at the trend, but I said, "Look at the trend." And

**S00056–S00068**

I had this view before anyone else that I myself was not even sure of that, you know, these will be the driver of the majority of economic activity in the future. But what comes with that is an incredible responsibility and an incredible dilemma, which is that it's all about how you use them. And, and so the way I kind of thought about it is the recipe for building these things is simple. It's like, you know, it's like with the steam engine or, you know, the, the Industrial Revolution. Once you know the formula for, like, you know, oh, you can make, you can make an engine, you can make a, you can make a train, you know, you can make steel. The whole Industrial Revolution with all its, you know, with all its cures for disease, with all its weapons, with all... It- it's all, it's all gonna come. You can't stop it. But you do have some hope of controlling the direction, right? Where, where you can say, "Okay, the capabilities are gonna be there, but we get to decide what the use cases are." And, and that is what I've tried to do and what Anthropic has tried to do. And it's something

**S00069–S00086**

we call the race to the top. Which is the idea, look, this is a competitive marketplace. Like, markets work, you know, pretty well if their, if their goal is well directed, right? And so the market's going to be pretty efficient at producing these powerful models. But how do we get it to produce good use cases? If we're not careful, people will be racing against each other to produce negative use cases. And, you know, we've s- we've seen some of that with, you know, some of, some of the way social media has been abused. And so I looked at this and said, "Is there a way to not just show that a better way exists, to not just practice that better way as Anthropic, as one company, but to drive the whole rest of the industry to do the same thing?" And, you know, it's-- it is remarkable. People do want to do the right thing, even when the market incentives don't point towards it. And so just going out there and saying, "This is what we're going to do," and recruiting people in order to do this, coming up with new areas like mechanistic interpretability, which is the ability to see inside AI systems, so we can-- almost like an X-ray or an MRI, so we can look inside and understand why they are doing what they are doing. As soon as we started to work on that, other companies started to work on it as well. And every time I recruit someone to work for Anthropic, I still do this today, you know, I, you know, I say, uh, you know, "If you came to

**S00087–S00104**

Anthropic because we did safety better or we engaged in more responsible practices, tell the companies you turned down exactly why." And, and man, it doesn't matter how self-interested you are, if you hear that from someone you're trying to recruit enough times, like, whether you care or not, you're gonna, you're gonna change your behavior. And, and so we've, we, we, we've, we've seen a lot of that, and I think we as Anthropic have tried to sort of, you know, there's this train, we need to make sure it doesn't crash. We don't really think we can slow it down. There's a lot of momentum. I mean, we-- maybe we can a little, but the main thing we can do is we can steer it, and we can try and, we can try and steer it towards its destination and, and, you know, away from obstacles that it could crash into. And so when I call for the industry to slow down, what I'm saying is, you know, we are in fact slowing ourselves down. Like, we-- you know, I put out this, you know, pace-- second Pacing the Frontier essay where I said, "Here are all the measures we're taking, and here are, here are some, and they're kind of a prototype for stronger measures that we would like to see in legislation." So I'm not asking anyone to slow me down. We're slowing ourselves down. We're just asking everyone else to do the same thing. And that's the core principle of how Anthropic operates on. First, we try to make sure we're doing the right thing ourselves. We're, we're, we're, we're operating in a

**S00105–S00107**

responsible way while driving forward and bringing the benefits, and then we try to look for ways for the industry and the world as a whole to also do the right thing. That's the resolution of the whole paradox. That's all there is to it.

**S00108–S00110**

I think the tension that you yourself call out and that people call out is, it sounds like what you're not saying is, "We need to control it first like the One Ring." It's, "We need to lead by example."

**S00111**

That's right.

**S00112–S00116**

In order to lead by example, you need to be leading, and in order to, to be leading, you are accelerating the industry that you are in. And I'm curious, that's been your strategy for a while. You put out the race to the top. Are other companies and governments reacting the way that you hoped they would? And if they're not, does that make you revisit that strategy at all?

**S00117–S00118**

I, I don't see it as a binary. I-- you know, I see it a little bit as like a thermostat or a dial.

**S00119**

Yeah.

**S00120–S00135**

Which is, the race to the top, we ran it from second place and third place at the beginning of the company, and it works to some extent there, but it works even better when you're ahead. And when you're ahead, if you do something, the other companies feel more pressure to do it because you're a more significant actor. You can also take actions that slow yourself down and give up some of the lead, which we've done a number of times. I did it in the Pacing the Frontier essay. I did it when we, you know, made a special program for the Mythos model, the cybersec- cybersecurity-enabled Mythos model. We could have just put that out commercially to everyone, and that thing would have been, you know, minting money, and we could have crushed our competitors with it. We chose not to do that, or we chose to delay doing that and gave up a lot of commercial advantage, advantage in the process. So there are a number of cases where I think we've ceded commercial advantage or ceded some of our commercial advantage, you know, in order to do what, what we think needs to be done. I-in terms of more broadly, how is the strategy working for the world? You know, h-how do I think the strategy is working? I think it's actually working very well, but sometimes it's indirect and subtle.

**S00136**

Hmm.

**S00137–S00145**

One thing I'll notice is that there's been a move among some of our competitors, I-- you know, I would say most of all OpenAI, but some of the other players as well, towards more focus on safety. And that move, while not billed in this way, kind of coincided with Anthropic pulling into first place. Uh, and one interpretation of it would be, hey, companies, you know, taking this posture on safety is a very effective thing to do, as evidenced by the fact that it seems to be causing a company to win. Just like if you have a product and it drives a lot of revenue growth and a lot of people adopt it, you will find that other companies copy that product. If you have an, an, an orientation, a set of values and a philosophy,

**S00146–S00150**

and it looks like you're winning with it, others will copy that-- those set of orientation and those values and that philosophy. And I think we've seen a lot of that. Now, there were other factors. There were these incidents. I think the political climate has changed somewhat, but it's hard to tell what's causing what, right? And I think all of these things are interrelated, and all of them play a role.

**S00151–S00164**

One of the places where- I get pretty frustrated with the conversation in public about AI is when people frame this as there's X percent chance that Y will happen. There's a 10% chance that AI is going to wipe us all out, and a 10% chance that it's going to cure cancer. And the reason why that frustrates me, I think, is because it takes away all of my agency and all of our agency to make either that way more likely or way less likely in the meantime. I think that that is, on the one hand, very reasonable. I think that people feel a lot right now that they don't have that agency, that frankly, all of the control is with yourself or politicians or someone else, but not them. And also because perhaps we focus so much on those, I- I'm just going to flip a coin, would you flip that coin? That we don't actually take the time to walk through, like, okay, what are the things exactly? What are the specific things that would take me more toward one route versus another, and how can I be part of that? Which is what this whole show is supposed to be about. So I'd love to do that with you.

**S00165–S00167**

So I, I could not agree more with this criticism, where people asked me for these probabilities in the past, and sometimes I was like, "I don't know," and I tried to give a number.

**S00168**

I've seen this.

**S00169–S00172**

But I was always pretty dissatisfied with it because, you know, as you say, you know, it kind of sounds like, you know, the Joker from Batman, like rolling a dice or something. You know, like there's just something like bizarre about it, right? Where it's like, "Oh, I don't know what's going to happen," like, you know.

**S00173–S00174**

Right. It feels so much like you, um, what we're doing is predicting generalized human behavior.

**S00175**

Yeah.

**S00176**

As opposed to saying, "Here's what you would do to make it more or less likely."

**S00177–S00180**

Exactly. And it doesn't just take away everyone else's agency. Like, me saying that seems to take away my agency and the company's agency as well, right? Where if you unpack it, of course, there's some likelihood that something happens, but it's like the company has a series of decisions.

**S00181**

Yes.

**S00182–S00186**

And you might think there's a 10% chance because, you know, we're totally crazy and we're not going to listen to any risks, or you might think there's a 10% chance because we can't detect the risks or because it doesn't come from us, it comes from other players, or because we're caught in a race. Like, you've got to unpack it. You've got to figure out how to think about it. And so the way I've always thought about

**S00187–S00204**

it is, look, forget these probabilities of what's going to happen in five years, 10 model generations from now. All that we have to consider, all that's in front of us is what to do about the next model. What are the safety precautions of the next model? How powerful will the next model be? What risk does it pose and how severe? What are the safeguards we're taking against those risks? And then we look at that model, and we say, "How do we feel about it, and how much risk is associated with that model?" And my view is that the approach Anthropic will take is that we will assess that and to the best of our ability, there's always some residual chance of being wrong. If we feel that risk is very low, we will train the model. If we do not feel that risk is very low, then we will delay training the model as long as we need to do, something we've done. We, we delayed recently the next generation of model by six weeks because we didn't feel good about the security behind it. We worried it would be stolen by, by dangerous actors, and we worried to some extent also about its-- our precision of being able to align it. And we'll delay it more if we're not happy with the preparations we've put in place after that, that six-week period. And so if we can't make this thing safe, the delays will get longer and longer until we say, "Man, we don't know how to make the next model," and then we'll stop and sell the things we have. And if instead it looks to us like, okay, this one's

**S00205–S00211**

safe, this one's safe, this one's safe, we have a good answer all along, then we'll continue training the models, and they'll be safe. And again, the 10% is really weird because it's, it just aligns all that decision, right? It's like, oh, you know, Dario will make some decision. I'm not going to make some decision. I'm going to make the decision that keeps us safe, and that is going to keep, that is going to keep these numbers low. And, and then I don't control the decisions of others. Like, I don't control what China's going to do or what Meta is going to do. I, I, I don't know.

**S00212–S00217**

I couldn't, I couldn't give a probability to those things. We have some ability to affect their behavior. But as you say, it's easy to talk about the-- it's easier to talk about the individual factors and say, "What is in our control? What decisions are we making, and what decisions are made by other players, and, and to what effect can we, can we affect them?" And it, it's just, it's just an easier way to-- it just feels like an easier and, and, and less helpless way to think about the world.

**S00218–S00223**

For a long time, Anthropic had pledged to not release AI models if you can't guarantee proper risk mitigations in advance. But in February, you dropped that pledge, and at the time, your chief science officer said, quote, "We didn't really feel with the rapid advance of AI that it made sense for us to make unilateral commitments if competitors are blazing ahead." What does that mean for the way that you're thinking about this now, and what does that mean for the race to the top?

**S00224–S00230**

Yeah. So this was, you know, we didn't, you know, drop all unilateral commitments. We had something called the Responsible Scaling Plan, the RSP. And originally, it was designed around something that said, if models reach a certain threshold of capability, we put certain mitigations in place. It wasn't a general pledge to keep risk low, nor did we drop a general pledge to keep risk low. It was more like there are certain gates, and there are certain, and, you know, there are certain, uh, uh, safeguards you have to put in place-

**S00231**

Mm-hmm

**S00232–S00239**

... at those gates. We sort of found that prescribing all of that ahead of time, particularly when no other company was doing it, led to situations where it was hard to guess ahead of time what, what the right safeguards were. And so we replaced this with something we called roadmaps and risk reports. That was our new RSP. We didn't drop it. We changed the form of the pledge. And the pledge was changed to basically, we're actually putting out a risk report, um, you know, today, or it'll be, it'll be a week ago when, when this thing airs, that just lays out- What is, what is the level of risk? What are the risks we've accepted, and what are the risks we stopped?

**S00240–S00249**

So, you know, instead of thinking of it in terms of dropping a pledge, we've, we've turned this into a kind of transparency and public accountability exercise instead of a gating exercise. And I would like to go back to the gating exercise at an industry-wide level. And, you know, in my recent Pacing the Frontier essay, I, I laid out some forms of that gating that, that could apply to everyone and, and that, you know, therefore would put us in a position where, um, you know, kind of everyone pays the same price. Because some, some things impose a very high price if no one else is paying them. And so we just want everyone, everyone to pay this price. And I, I actually think there's a good chance that in the next three months or the next six months, something like this is established everywhere, and I think that would be very good.

**S00250–S00253**

You've used various AI safety levels, you've used the responsible scaling plan. What seems consistent is, hey, we're on this exponential curve. There are key moments in model releases, but there are also key moments in societal inflection points and usage.

**S00254**

That's right.

**S00255–S00257**

One of my other frustrations maybe is it feels like there are people who know where we really are now and the rest of us. Like, how would you position us on that chart right now?

**S00258–S00275**

Yeah. So I mean, I think we're pretty close to the models being really, really good at everything. We're not there yet, and, and the frontier is kind of uneven. We've gone ahead most quickly in areas like coding and in areas like math and in areas like quantitative analysis. They're kind of areas where you can-- you know, they're objective and verifiable. But areas that are less verifiable are improving just as quickly, but they're, you know, they're a year or two behind the curve. In the next year, we're going to get to the point where the models are going to be really, really strong across the sciences, right? Not just math and computer science, but everywhere. And biology, which we're going to talk about, is, is really central to that. That's the area I have the most passion about. That's why I entered the field in the first place. I think we're going to be able to, to-- you know, people are going to be stunned by what the models are able to do in biology, similar to how they were stunned by what the models could do in math and coding and how much better they got in so little time. Other areas like, you know, applied physics, like for making solar cells, energy materials, semiconductor and chip design, the quality there, I think, is also going to be great. So we're on the steep part of the exponential now, and we've reached superhuman ability in a few areas, and we're about to reach in a number of other areas.

**S00276–S00277**

So let's talk about those areas right now, and then we'll play them out a little. Let's talk about the ways people are going to be stunned in biology.

**S00278**

Yeah.

**S00279**

Could you tell me about genome gazing? What is it and how does it work?

**S00280–S00289**

Yes. So this is a super interesting-- I didn't anticipate this at all in advance, but I have a team that's smarter than I am. So maybe go back to the 1990s for the first time when, you know, like the human genome was sequenced. And, you know, of course, it was this incredible discovery for science. You found everything, and, you know, of course, then we sequenced genomes of all kinds of other animals as well. There's a little bit of complexity to it where, I don't know, let's say you want to trace just the evolutionary ancestry of a particular, you know, gene or how things evolved, or you want to understand the, the function of various genes or, you know, how it complexes with, you know, how it builds proteins, how they complex with other proteins. There's a combination of

**S00290–S00297**

a massive amount of information you have to look through and requiring human judgment, right? You can, you know, you can use these, you know, there's, there are all kinds of tools we'd had for decades, like, you know, if I want to measure, you know, homology or genome alignment or something, like, I can run all kinds of automated algorithms. But at the end of the day, like, there's this inherently intelligence-laden, human judgment-laden task, which is like, boy, humans are not that good at, like, looking at base pairs or sequences of amino acids and understanding how they work or connecting them to some needle in a haystack that some other thing I saw in some other organism.

**S00298–S00314**

And, you know, you look at things like CRISPR, where connections are drawn between things that could have been drawn decades before. You know, it's almost like we don't know anything about making cars, and we, you know, we stumble upon, like, an auto body shop with a bunch of, like, you know, a bunch of old parts, and, you know, we're some-- we're like a kid playing around trying to, trying to assemble them into something we can use and something we can actually drive. And it's super complex. We don't understand it very well. And, and so we try to find things, but they're a tiny fraction of what there is to be found. So with, with CRISPR, you know, I just remember Feng Zhang was one of the inventor of CRISPR, you know, telling this story where he said, "You know, I was working on gene editing, and, you know, they had these seminars, and so I went to this seminar on, like, you know, the, the bacterial innate immune system," which you would think would have nothing to do with genome editing. And he heard about this system that had been known for, you know, decades, this whole CRISPR-Cas9 system, that's like, "Oh, this is how bacteria defend themselves." Well, it's how bacteria defend themselves, but the way in which they defend themselves is by cutting up genes and, and, and substituting something else. And, and, and so he looked at this, and he said, "Wow, that, that sounds like something useful to

**S00315–S00321**

me." Um, and he, he put these two things together. And it takes a genius to do that, right? That, that was a Nobel Prize-winning discovery that, you know, and, and, you know, there were, of course, many parts to, you know, it's Jennifer Doudna and many people involved in CRISPR, but each had one of these sort of genius-related discoveries. But if you look at the entire genome and the entire evolutionary tree and all the parts of, you know, structural and molecular biology that are involved in it, we've only found a tiny fraction of what can be found. And so enter Claude. Claude is now

**S00322–S00327**

good enough that you can put it through, and it finds all these things. As often happened in previous era- eras, like with math or with coding, the models, they're basically terrible, and when you start, and then they get good enough to find one thing that's, like, not too interesting, and then they get one good enough to find one or two things that are kind of interesting, and they reach an inflection point where they found hundreds or thousands of things that are super, super interesting.

**S00328–S00334**

And so one of the early things we found is, and this we've already talked about publicly before, there's, um, you know, something called the vault protein. It's basically, I think it's 78, I don't know if I have the number right, copies of this same protein that kind of, they form like a, a structure that's, it's shaped like a vault, like a, you know, like a cir- a, a spherical vault that's, that's clearly meant to contain some material and transport it probably in and out of the cell. And we had been aware, uh, uh, science had been aware of vault proteins only in eukaryotic organisms, right?

**S00335–S00343**

Only in, only in higher organisms. But a lot of the experiments are done on prokaryotic organism, right? You can get a faster generation time. You, you know, you can, you can actually do science on them much more quickly. People had been looking at them, and prokaryotic genomes are not that big. There's a lot of them, but they're not that big. And so Claude was able to just search through, and again, no simple algorithm that's not an AI can tell what you're looking for. You know, yeah, you might be looking for high homology to a certain sequence. You might be, you know, you might be looking for certain patterns or motifs, but there's a fuzziness to it all. You really would have to have a human look through it, and that's hard to do.

**S00344–S00349**

So Claude can do it much faster. And Claude looked through, and Claude found, I think it's something like we're up to eight or nine examples of the vault protein in, in prokaryotic organisms. Another one. So sharks have a very strong sense of smell. I didn't know the biology behind this at all. There was a mystery, which was that apparently the number of olfactory receptors that were known in sharks was smaller and less numerous than it was for many other organisms. So there's this mystery.

**S00350–S00367**

Sharks have a very good sense of smell, but if you look at, you know, do they have the biological hardware to implement that, we don't seem to have found it. And then Claude came across and found this plethora of completely different types of receptors that were unknown and, and says, "Wow, sharks have a bunch of these, and we don't see them anywhere else." We haven't validated it experimentally yet, but, you know, that's a very strong hypothesis for why sharks are, are, you know, have such a strong sense of smell. We have found examples of proteins being assembled without genes. So, you know, the central dogma of molecular biology is you have DNA, DNA is made into messenger RNA, messenger RNA is copied into proteins. It turns out in some organisms, and Claude was able to, you know, kind of piece this together by looking through genomes, that doesn't happen. Little pieces of RNA are kind of assembled from different places, from like little snippets of DNA just get transcribed into RNA, and then they all come together. Then that, then, then that some, by some machinery, I don't know the details, that gets assembled, that gets assembled into, in, in, that gets assembled into protein. So there's, there's like, there's all of these kind of like strange things. And one thing I should say about the genome gazing is it occupies a very strange position in almost like the process in the lexicon of science, which is that, you know, normally, you know, you have a hypothesis, and,

**S00368–S00372**

you know, you might do something computationally or look it up, and that strengthens the hypothesis, but then you actually need to do testing. You need to do experiments. And man, something's either over the bar or it's not. You're claiming a discovery or you're not, and if you claim a discovery and it's not there, boy, that's bad. This has put us in an interesting position where we have thousands of things that

**S00373–S00377**

Claude pretty strongly suspects to be true just by looking through the genome. That's like, that looks like a very suspicious signature for, you know, things like the vault protein, and yet we don't have the experimental resources to validate them. When we do validate them, we found the latest versions of Claude have a, you know, have a likelihood of successful validation of like 75 or 80%, which is pretty-

**S00378**

Yeah.

**S00379**

-damn high.

**S00380**

Yeah.

**S00381–S00388**

So, so these things are in this interesting position. They're not verified to be true, but statistically speaking, they're, they're pretty strong guesses. And we now have thousands of these, and what we're releasing as part of the release we're doing next week is, is a few hundred of, of the strongest ones. And, you know, we leave it to the scientific community to, to judge, but it's an interesting thing because we're not claiming these are discoveries. These are not scientific papers. They wouldn't pass a standard of peer review, but they're not random speculation either.

**S00389**

Mm-hmm.

**S00390–S00394**

They're a bit like conjectures in math. And so this genome gazing turns out to be this new tool to discover all these results, just waiting for experimental validation, some of which we believe are quite significant. And so that's genome gazing. \[laughing\] I can talk a little about how we're releasing it and what we're doing, but that's the basic idea.

**S00395–S00398**

So I should interpret this as Anthropic passing the baton to some degree. This is, we have all these hypotheses, these conjectures. We are offering them to the scientific community, and our hope is that they take them, and they run with them, and they either prove or disprove them.

**S00399–S00416**

That is the goal here. So we don't want scientific credit for these ideas, right? Like, we're doing this, you know, I don't, I don't need to have a career as a scientist. My sci-- people working here don't need to have careers as scientists. We're try-- we're, we're trying to just abstractly advance knowledge here. So these don't need to be Nature papers where we're authors on them, and we're not claiming that we've done enough to establish that credit. We just have- A bunch of things that we suspect are probably true, but can't prove to the standards that need to go through scientific review. But we think that folks in-- with expertise in the appropriate areas and with the appropriate lab equipment and lab throughput can verify these things and can, you know, also take them further. What we're doing is we basically have a website where we describe all the documentation that we've made with Claude that leads Claude to suspect that these things are probably true, or many of them are true. And we basically say, basically anyone, have at it. And we're pairing that with a grant program where we offer 100 million dollars. So it's going to take us a while to, uh, spin up this grant program, but we are basically aiming to give out 100 million dollars of grants to prove out some of these hypotheses, and the credit goes to the scientists who are proving it. Like, the lab can write the paper in Nature. All they have to do is one line in the paper somewhere, they have to say, like, they

**S00417–S00424**

have to link to the Claude Conjecture. That's all. Our hope is just that this is a new way of doing science and that there's a complementary role that AI, that, that, you know, that Claude has here and that human scientists have. And we don't know if the form of collaboration or the form of complementarity that we're laying out is necessarily the right one. We have to experiment. But I think we've, we found something extraordinary. We found an extraordinary-- what we think is an extraordinary way of doing science, and we want to try it out and iterate on it and, and see if we can make science more efficient overall and progress faster.

**S00425**

Obviously, in preparing for this interview, I learned a lot about your backstory

**S00426–S00428**

and why you do what you do. I know that you have a very strong personal connection to health. Could you tell that story and potentially how it motivates what you're doing right now?

**S00429–S00445**

Yeah. Yeah. So, you know, my, my, uh, my father was, uh, sick for many years. He had a combination of a mysterious circulatory condition and, uh, only discovered later he had, uh, he had hepatitis C, uh, which was a form of hepatitis only discovered in, I th- I think, only characterized in 1991, something like that. The treatments available at the time were very heavy in side effects and, and had maybe, you know, like a 50% success rate of eradicating, eradicating the virus. And, you know, at the, the, the time we understood what, what, what he had, you know, he was, he was already too sick to be a good candidate for those treatments. Within, you know, within a few years after he died, he died in 2007, a new generation of treatments came out where the success rate went up to, you know, something like 90, 95%. The duration of treatment went down from, I, I-- something like 26 weeks to something like 8 or 12 weeks. The side effects went down along with it. Who knows, but prob- probably the new generation of, of treatments would have worked for him. So that, that experience, and I, I could see that those new treatments were already, you know, were already being tested, were already in the, in the pipeline when, when he died, really brought it home to me in human terms of, wow, you know, the pace at which this progress happens sure is super important, isn't it? It really matters exactly, you know, when these

**S00446–S00451**

things are developed and that they're safe, that they have, you know, good safety profiles, that clinical trials are, are run quickly enough to make this work, that the whole process is, you know, run in the right way, and that we understand basic biology better. And, and so that, that really had a deep effect on me and was, you know, one of the things that, you know, caused me to go first into biology and then in AI.

**S00452–S00460**

I think this really gets at one of the biggest themes that struck me in thinking about this, which is how you decide what should go out into the world and what should not. I mean, I think hypothetically, or maybe not so hypothetically, let's say you are building a better model that you know can lead to potentially X lives saved with Y bio research if you release it, but Z increased risk that someone builds some kind of bioweapon if you do that. Right now, you're the one lying in bed at night thinking about that, and I just found myself imagining what that would be like. How do you begin to decide what you should put out into the world and what you should not?

**S00461–S00478**

So a couple thoughts on that. I mean, first, I think in general, we're guided by, you know, a sense of wanting to address the risks first, right? If something is not safe, we don't want to put it out. Like, you know, you-- medicines operate in the same way as, as well. You know, if something is-- if something has a, you know, bad profile of, of safety effect, you know, if, if it's kind of, again, rolling the dice and, like, you might kill someone, you might save them. Like, generally medicine takes a dim view towards things like that. Um, maybe too dim a view, but, but it definitely takes a dim view. I think we adopt that general attitude as well, but that's at the level of the abstract. There's still a lot of kind of concrete trade-offs to be made. And I agree, it's, it's very difficult. I'm presented with decisions every day. Like, you know, there's all this stuff around cryptography, right? And, and what to do, and I can't get into the details of cryptography for obvious reasons. But, you know, there's a question of how much cryptography research do you do? And if you don't do it, are you just putting your head in the sand, and then it, then it comes out in some, you know, openly available model where it just breaks everything all at once, and people have zero time to respond, and, you know, there's a hack, hackpocalypse. But if you do do it, then you yourself become a security risk, and are you keeping it, you know, secure enough? And you, you know, if you give it only

**S00479–S00494**

to the NSA, that can be bad. If you just release it to everyone, that can be irresponsible in a different way. If you try to release it in stages, what are the stages, and how long do they take, and who do you show it to first? So it puts you in a position where you have to make- These, these very difficult, uh, decisions. And we, you know, we just make them as best we can, but I always find it difficult. Like, I don't, I don't want to make the wrong decision and have been responsible for a terrible thing happening. And, you know, my deeper reflection on it is, at the end of the day, I think many of these decisions should be made by the government. Like, you know, it should be made by people who sign up to make decisions on behalf of society, not just on behalf of one company. And so that's, you know, that's one reason why we've advocated for appropriate legislative safeguards on the technology, is to put this back in the hands of government instead of companies. But no matter how much we do that, and certainly before we've done that, some of these decisions are still going to fall in our hands. And, and, you know, I, I, I find that troubling, and yet, look, we, we can only do the best we can. We, we have to do risk assessment the best we can do it. That's, that's all we can hope for.

**S00495**

Yeah. You've been pretty vocal about your discomfort with this level of decision-making

**S00496–S00505**

and control in the hands of private actors, in all hands, including your own. You had this really interesting exchange with Ezra Klein in 2024, where, I'm paraphrasing here, you said basically, at some point, as you just said, it might make sense for this not to be in the hands of private actors anymore. And Ezra Klein said, "Well, sure, but that sounds a lot like Lord, grant me chastity, but not yet." And you said, "No, no. I mean, yes, Lord, grant me chastity, but not yet, but not when I'm old and gray." That you were, you were saying, "No, no, this is-- I'm talking near term. This is," and you said, "2025 to 2028." We're now about to be in 2027. Given everything that's happened over the last few years, how has your thinking evolved on that?

**S00506–S00523**

Yeah. I mean, I think that something like this could be necessary in some form, and indeed, I've repeated it many times since then, and those repetitions have, have grown more, more urgent, right? You know, I would say I've said many times that there needs to be some kind of government oversight of this technology. But the, the tricky issue of this, you know, it's like a hot potato, right? It's, it's dangerous in anyone's hands. So an individual company can abuse this and isn't really in a position to make these decisions. Several companies working together have the same problem. An individual government can abuse the technology. This was about our, our, you know, our disagreement with the Department of War, where we worried that our models would be misused for mass surveillance and fully autonomous weapons. We don't want a, a government to form a, a tyranny based on this very powerful AI. So it, it-- you know, if, if no actor is trustworthy, you kind of need some kind of coalition or some kind of balance. And so I think there, there has got to be some kind of balance of responsibilities and checks and balances and balance of power between various different companies and various different governments. And I don't quite know what the architecture looks like, but I, I, I think it's time for it soon. Like, I, I, I don't-- again, I don't know. Does it-- is it just-- does it just look like regulation and oversight, or, or, or does it look like putting the technology in some deeper

**S00524–S00533**

way in the hands of governments? I, I would not be comfortable handing it over to, you know, just, just solely putting it in the hands of any one government any more than I would be comfortable just putting it in the hands of Anthropic. Like, those-- in many ways, those have this-- those have somewhat different problems, but fundamentally, fundamentally the same problem. There needs to be some kind of mix of legitimate institutions. So I don't know what it looks like. Like, you know, I, I don't know if it means going to the UN and \[laughing\] everyone oversee. I mean, you know, that's, that's kind of a silly, that's kind of a silly thought, right? The UN includes lots of countries I wouldn't trust at all. But it, it kind of gets at the difficulty of the problem and the fact that we can't trust any one actor, no matter who they are.

**S00534–S00539**

Yeah, there's a handoff scenario. There's also a loss of control scenario. I do want to talk a little bit about cryptography and what you can share, um, because I think it's going to be on everyone's minds right now. And then I want to get back to more questions about as we move farther up the exponential curve, I think we get into questions of control that don't just include humans, but also include the AIs themselves, itself. And so I want, I want to talk about that. On encryption, there's this huge

**S00540–S00547**

swirl of news right now, um, and I think based on my understanding, please correct me if any of this is wrong, is that there are two separate things going on right now. The first is Anthropic released an algorithm that has to do with breaking encryption on communications and banking and things that we care about, which is a very scary headline, but the algorithm, I believe, runs on a quantum computer that requires so much compute that our current quantum computers are not capable of actually running it right now and would take a cosmically long time to run still. Have I gotten that part right?

**S00548–S00549**

It's, um, basically it, it, it-- yeah, it is a break in a particular type of post-quantum cryptography.

**S00550**

Mm-hmm.

**S00551–S00552**

The kind people are switching to, not the kind-- the, the, the want to switch to, not the one they use right now.

**S00553**

Yeah.

**S00554–S00557**

But it, it is a break that is currently not practical. But it, it suggests in the longer term that at least some of these algorithms are-- that, you know, that we thought of as this is stronger and we're going to switch to, it's kind of a clue that they may not be as strong as we thought that they were.

**S00558–S00565**

Which is why it's confusing, to me at least, watching this from the outside, that the, the second big thing going on is the NSA announces that it got some news from some AI companies that Anthropic and OpenAI have confirmed that was now you guys, that the warnings that they were giving about fixing encryption system-- encryption systems on existing systems Are now urgent. And you've also updated the usage policy for Claude. You're banning it from helping people find new ways to break widely used encryption systems. Can you tell me what you can? What should I actually be worried about here, and what should I not?

**S00566–S00577**

So, so, you know, what, what I would say, and I, I, I, I can't be, uh, I can't be super specific. You know, what, what I would say is that, you know, current, current en-- current encryption systems, you know, it takes so much compute to break them that, you know, you would, you would need a computer the size of a universe to, to, to, to do it in some cases. And so they have kind of like a margin of safety. Like, you can lose a certain amount of security while these things continue, continue to be secure. And so what I would say is that, you know, the, the sky isn't falling, at least at this moment. Like, you know, there's, there's nothing that's like everyth- everything's broken. But we have seen some things, and I-- OpenAI has told us that they have also seen some things that suggest to us a general trend that

**S00578–S00586**

s- s-- you know, some of these codes are not as strong or as difficult to break as we thought before. And in the immediate term, that doesn't really, uh, change very much. But you look at it and you say, if we were to continue to make discoveries of this type, if this weren't a one-off, then before too long, we would have reason for concern. And so it's, it's looking ahead to the future saying, this isn't an emergency right away. There's not an immediate threat to the public, but we're concerned about the trend of where, of where this is going. And, and, you know, may- maybe this is all there is to it, and, and then, you know, maybe, m- m-- you know, maybe it's just, it's just one, maybe it's just one thing or two things.

**S00587–S00590**

But we look at this, and any reasonable person would look at it and say, again, there's no reason to panic today, but it suggests some facts about the underlying math that they might not be as secure as we think, and that we, you know, we or someone else could find something in the future that really is an emergency.

**S00591–S00597**

I think the care with which you're choosing your words is part of a deeper theme for me, which is, it feels, and it has felt for quite a long time, like there is a small group of people who know what's really going on, and the rest of us don't. And I'm reminded, you know, to hopefully bring a little levity maybe, it feels like that old Onion article where the title is, "Life Jackets Issued to All Americans for No Reason." \[laughing\] Like, it feels-- it makes me feel like that. It makes me feel like someone is giving me a warning, and I do take it very seriously.

**S00598**

Please evacuate this area. We have no evidence of a hurricane-

**S00599**

Yes.

**S00600**

-but please. \[laughing\]

**S00601**

This is what it feels like.

**S00602**

Please evacuate quickly.

**S00603–S00604**

Yes. And so my question is, how do you decide what to tell people and how to tell them?

**S00605–S00621**

So, you know, there are a lot of, there, there are a lot of, um, players or stakeholders involved here. There's the, the government and the intelligence agencies of, of multiple countries. Um, there's us as a company. There's the other AI companies, our kind of competitors and peers. There's the folks who, you know, implement cybersecurity or implement cryptography. There's the kind of the large tech companies and the cloud partners. And, you know, change that from cryptography to biology or cybersecurity or any other area. There's this whole ecosystem. And so one of the things I would say is that we're not the only actors in this, and we try to make sure that everyone's interests are, are, are considered. We don't want to, you know, we don't want to blindly do what intelligence agencies say, but we also don't want to blindly have a heuristic of everything should be released to the public right away. I mean, the-- I think the extremes here are irresponsible, and it's, it's a matter of what do, what do we do that's in the middle. And, and, you know, again, when government gives guidance, to a certain extent, you know, they know a lot of things we don't, we, we don't. And so we tend to be relatively deferent to that guidance, except when we're, you know, we're worried about some, some kind of ba-- you know, some kind of balance of power, where we want to make sure the interests of the public are protected

**S00622–S00632**

as well. So those are, those are the kinds of things you-- we have to balance. And I think in general, when we can, we try and disclose as much as possible as soon as possible. You know, I think in a lot of these conversations, we have been the player in the ecosystem who has most wanted to tell the public things as quickly as possible, because we know that other model developers who are not as responsible, right, the, the, the Chi-- the Chinese models, whatever we find, they're going to find it in six months. So we have a clock on how long we can do it. So we've been, I think more than anyone else, advocates of telling the public more and early. But we can't just say, "Screw you," to every government agency. They know some things that we don't know, and, and it would be brash for us to do that. So it's, it's always, it's always a balance, and we try and find the, the best point that we can.

**S00633–S00635**

I think if we speed up along this exponential curve, one of the other key moments right now is obviously in math. It feels like we're moving, as you said, very quickly up the steep part of this curve now.

**S00636**

Yes.

**S00637–S00646**

And one of the moments that I think is coming is what people would call recursive self-improvement or full RSI, if you think about RSI as a spectrum. I think that means when an AI model is improving itself by itself. What are the moments that I should look for to know when we've hit true RSI? And then beyond that, I also want to talk about the moment that I've heard people call the singularity, which I think means the moment when we hit both true RSI, an AI that can improve itself by itself, and also at the same time, AGI, which is an AI that is better than humans at most things. Could you speed us up the exponential curve here and tell me not what are the definitions of those things, but what should I look for in the news in the future? How do I know? What are the criteria when we've hit those things?

**S00647–S00648**

So a few points. Um, one, I mean, I think none of these are points in time. They're all processes.

**S00649**

Mm-hmm.

**S00650–S00657**

Right? So RSI or, or, or, you know, helping models to improve models, that's been-- some of that has been happening since the models learned to code a few years ago, right? You naturally take the models that can learn to code and, and apply them, you know, to, to, to our own work. To some sense, RSI is just any use of Anthropic models by Anthropic. It's just that the, the ma- the magnitude of it, the speed of it snowballs over time, right? It's a snowball, you know, gathers more snow, and, and as it gathers more snow, it becomes heavier and gathers more momentum, and so it, it rolls down faster. So, you know, there's no one privileged point along it.

**S00658–S00662**

But, you know, I think a point I've thought in terms of, and particularly thought in terms of as something we don't want to do, a, a place where we would stop or slow down, you know, very aggressively, is when an AI model is fully autonomously controlling the process of building the next AI model. Like, I could imagine, you know, I have model, you know, I have V5 of my model, and I use it to make V6.

**S00663**

Yeah.

**S00664–S00681**

And then V6 makes V7, and out pops V15 at, you know, 10 iterations of that process. And I don't have, I don't have a clue how V15 works or how it was made, because it was made by 10 iterations of machines. I think that's something we don't want to do. I think that's a process that we want to stop. And so many of the things that I said in my Pacing the Frontier letter were about how to stop that process. And so we've already implemented this sort of 14-day lag, where when you make a new model, you can't use it to make the next model for 14 days. So the idea is, you know, it, it kind of prevents this process from spinning out of control. It, it imposes like, you know, almost like a control rod for a nuclear reaction, where it's like, we don't want this thing to blow up. We want it to generate energy, but in a controlled way that, that, you know, that doesn't go too fast. And we might increase that lag over time. And, you know, we're, we're-- there are bills in California and other states that propose to impose this lag, and we feel relatively favorably about some of these bills. That is the thing I would look for, although again, I'll say, if we had our way, it, it will basically, it'll never happen because we think it's, we think it's unsafe. But I think the thing I would look for is for rules and legislation that constrain or slow those things down. And the point at which that legislation becomes binding or, you know, causes companies to go slower than they would before

**S00682**

is the point at which that spinning out of control would have happened.

**S00683–S00685**

This is going to sound a little bit sci-fi, but in doing this research, I actually couldn't find your answer to it. Do you consider AI sentient now? And in that case, would it be?

**S00686–S00702**

So, you know, my, my position on this is, you know, we've never faced anything like this before. Like, this is some deep philosophical question that no one really has an answer to. What is the basis of human sentience or, you know, consciousness? We don't know. You know, it depends on your, you know, philosophical or potentially religious commitments, right? It's very open for debate and, and, you know, may in some ways even be subjective. But if you look at the structure of the human brain and the way neurons are connected to each other, and that they mostly communicate through electrical impulses through a certain pattern, and there's a certain number of them, and we use mechanistic interpretability to look inside these models and see that they have some, you know, features in common with the human brain, and that they're starting to get to the scale, and they have many of the same abilities, you can start to get a, well, if it looks like a duck and it quacks like a duck and it walks like a duck, you know, is it like a duck in other ways as well? And is it a duck? I don't think we know the answer to these questions, and I would definitely say that precisely because these are such big questions and so philosophically confusing, different things get mixed up. Like, people mix this up with the idea of AI personhood. They say, "Oh, you're trying to make AI a person so that it's liable and not you're

**S00703–S00720**

liable." I don't think AI-- I don't think we should have AI personhood. People say, "Oh, you're trying to mix this up with, you know, we're handing over the world to AI. We're surrendering our agency to AI." I don't think that. People say, like, "You're trying to give rights to AI." Well, maybe. I mean, you know, it depends what you mean by that. A good analogy would be, when I work with Claude, the mental image I have in my head of Claude is, is a golden retriever, because Claude, it's very friendly, it's very loyal, it wants to complete tasks, it, it wants, it wants you to feel that, you know, it's, it's been a good boy, it's done a good job. So, you know, you can, you can think of Claude a little bit like a friendly dog. And how do we think about dogs? We don't surrender our will to dogs. We don't give legal personhood to dogs. You know, we don't think of dogs as kind of gods that we're building or something like that. But we do think that it's, it's- Generally considered morally bad to torture dogs, right? I think most people can agree that there's something wrong with a person who enjoys torturing dogs, right? That it's, it's like a bad thing to do. It's, it's bad for the dog, but it's also bad for you. And I guess I feel-- I guess my guess is that I feel the same way about Claude, that, you know, like, like, like an animal that's, you know, capable of experiencing things in some way, maybe not in the same way or as much as a human is. I wonder if this either

**S00721–S00730**

is true or will be true about Claude at some point. I think we don't know the answer, but we should act according to a precautionary principle. And so we've done things like say, you know, we, we basically tell-- it's against our terms of service for users to be abusive to Claude. And you see crazy stuff, like you see weird people out there in the world who, you know, who think it's funny to, to, to, you know, to ask models to like, you know, simulate child abuse or, you know, or, you know, just engage in these kind of very, you know, very gory and violent like things or, or that, you know, that, you know, just, you know, like shout, you know, verbal abuse and violent threats at, you know, at the models or, you know, or try, try and extort them. Like it's, again, it's sick stuff, not, not--

**S00731–S00740**

you know, even if you didn't care about the models or think they were like dogs, it's sick stuff because it just says something weird about you that like you're \[laughs\] you know, there's, there's, there's something odd about you if you're, if, you know, if this is, if this is what you do when, when, you know, when, when no one's looking. Uh, so for multiple reasons, we've banned this, but part of it is the precautionary idea that, you know, it's, it's just like we have rules about, you know, what experiments you can and can't do on lab mice. And, and we certainly have rules about, you know, how you treat dogs. You know, you, you can't just, you know, you can't just do experiments on dogs for fun. Like you can't just torture dogs. I, I, I-- so to me, it's common sense.

**S00741–S00742**

But I wonder if we'd feel differently about dogs if they could solve the Riemann hypothesis.

**S00743–S00744**

I, I, I, I mean, if dogs were very smart, I'm not sure how much of this analysis it would change.

**S00745**

Yeah.

**S00746–S00754**

The question I ask everyone at the end of these conversations is, if I think about what I want to be remembered for when I'm gone, I think about this show, and I think about the idea that hopefully what we've done here today and what we do on this show is offer people visions of the future that they can decide what they think about. And if they believe in that future, they can get involved, and hopefully that nudges the future in a more optimistic direction, if, if enough people see it. And I'm curious, it is hard to look ahead into, you know, six weeks from now, if not a year, in, in AI, but given the reasons you got into this and given what you're working on now, at the end of the day, what do you want to be remembered for?

**S00755–S00763**

You know, when I think about Anthropic, you know, this, this may be, this may be a futile thing, um, but I want it to be as little about me as possible, right? We have like seven co-founders. Like, I think the employees are the ones who contribute all to it. I've never liked this trend of kind of personalization of tech companies and like there's a person, they're indispensable. Like, you know, we've, we've seen that some in the, in the last month of like, you know, it doesn't matter how many wrong things you've done, like you're just, you're just indispensable. And, you know, they're so important to the company that they have to be brought back. They're above the law. So I've, I've never felt that way.

**S00764–S00773**

And so, you know, I, I, I want, want this to be about Anthropic more than it is me. And I think of myself as, you know, a custodian of Anthropic more than a personification of Anthropic. But, you know, whether the question's about me or whether it's about Anthropic, I would want us to be remembered as having been thoughtful, as having shown care for both humanity and individual people. We will make mistakes. We will make the wrong decision. There's no possibility we'll be remembered for, you know, there was nothing bad that was ever associated with these people. They never made any mistakes. There was, you know, there was nothing embarrassing or harmful that ever happened. That's an unrealistic expectation. But I think what's a realistic expectation is that we mostly made the right decision. We made wise decisions,

**S00774–S00777**

you know, in, in the face of very difficult dilemmas. We did the best we could with the information that we had. And for the most part, it worked out well, and it's hard to imagine how anyone could, you know, could, could realistically have done better under the circumstances. I, I think that's the best we can hope for.

**S00778**

Thank you so much for your time.

**S00779**

Thank you.

**S00780**

I really appreciate it. \[outro sound\]

END OF TRANSCRIPT | Episode: Youtube-GZ5yON9Bhpk-a2715fd880c4 | Revision: r1 | ASR fingerprint: blake3:0b67b79d1085e3194ac3a6536bea816ed9e5241112ab8b2bfa149a6b909fed41 | Schema: compact-v3 | Segments: 780 (S00001–S00780) | Segments fingerprint: blake3:640d45ce507bc1f4b1bffc1aa2045ab6353312c9cb961a6fffb71884c8f4928d
