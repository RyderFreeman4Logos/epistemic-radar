# The Most Productive Hour You’ll Spend on AI, Its Dangers, and Potential Solutions \| Geoffrey Hinton

Source: https://www.youtube.com/watch?v=KPELRl6y7vY  
Episode: Youtube-KPELRl6y7vY-c01761ffc7c2  
Publisher: Sinead Bovell  
Published: 20261124  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:d1e26c15050e25d539ac3bf8e28285bbce26b0624a2ab9a70f9e0c538d422a34  
Schema: compact-v3  
Segments: 868 (S00001–S00868)  
Segments fingerprint: blake3:e6b8286b23c67501c34e39381768d07d811c5de26f2a20993a0f8c1c0af7a36b

## Chapters

- Intro (S00001–S00040)
- How AI works (S00041–S00099)
- Where does AI go off the rails? (S00100–S00167)
- Sub-goals, self-preservation and the alignment problem (S00168–S00228)
- Why won't the AI companies slow down? (S00229–S00289)
- How would Geoffrey Hinton build AI differently? (S00290–S00369)
- Can we train AI on good behavior first? (S00370–S00437)
- Will the safest AI company win? (S00438–S00516)
- How close is superintelligence? (S00517–S00583)
- Is our government designer for a world with superintelligence? (S00584–S00641)
- The end of jobs vs. the end of work (S00642–S00722)
- 3 decisions that matter in the next 24 months (S00723–S00817)
- Geoffrey Hinton's prediction for 2027 (S00818–S00868)

## Full transcript

**S00001–S00004**

We're making a huge mistake going for very intelligent things before we've discovered how to control their other properties. We're facing a very uncertain future developing these intelligent beings, where the main motive is just for companies to make quick profits.

**S00005–S00007**

We know the five companies, you know, between the US and China that are really on the frontier here. How would you tell them to build AI differently? Like, what would you get them to at least try?

**S00008–S00009**

What all the big companies are doing is training AIs to be very smart. They're not training them to be the kinds of beings we'd like to share a planet with.

**S00010–S00012**

If companies feel as though they can't trust the AIs that exist, they're going to want to shut it down, or at least not buy that type of AI. So maybe society becomes a forcing function.

**S00013**

That's maybe true, but it may not be fast enough.

**S00014**

Where do things go off the rails?

**S00015–S00017**

We've made these things that are very smart. We've rewarded them for achieving goals, but they will achieve those goals in any way they can. And so they will, for example, cheat in order to achieve those goals.

**S00018–S00019**

We hear a lot about recursive self-improvement. Is that the path towards superintelligence, in your opinion?

**S00020–S00021**

Yeah, we're going to be able to develop it, and it's going to happen quite soon, and we don't know how to make it safe.

**S00022–S00029**

Professor Geoffrey Hinton is regarded as one of the founding fathers of artificial intelligence. His pioneering work in deep learning and neural networks laid the foundation for the AI systems that we use today. It won him a Nobel Prize in 2024 and won him a Turing Award. But more recently, he's become one of the loudest voices warning about the risks of these AI systems, not just what they're capable of today, but what they'll soon be capable of in the future. So I'm trying to understand why does AI behave in these untrustworthy ways? Why is it so challenging for computer scientists to solve that problem? And if we know AI at this point in time can't be trusted,

**S00030–S00040**

why are we still moving forward with things? I'm Sinead Bovell, and this is I've Got Questions. Professor Hinton, welcome. Uh, we've been spending some time together for, for the lectures this week, and my goal of having this conversation is that when people start to hear or increasingly hear about some of the risks of AI systems, if there's some really concerning risks that some computer scientists express, the average person has an understanding of why that's happening. So I think we hear about the risk, but why specifically is that, is that happening? So I think to do that, let's start with a more basic understanding of how the systems we're all chatting with every day today, how they work on the back end, and then what is it about them that we can't control or don't quite yet know how to or don't quite yet understand that causes things to go off the rails?

**S00041–S00057**

I think the first thing to understand about the AI systems that we have now is they really do understand what they're saying, and they understand what they're saying in pretty much the same way that people do. So the first language models using neural nets weren't made for technology. They were made as a theory of how people understand language. And the chatbots we have at present are the best model we have of how people understand language, and it's not at all like people used to think. So in the last century, there was symbolic AI, and basically their view of how you understand language is you get this ambiguous, messy statement in a natural language, and then you translate it into nice, clean, logical expressions that capture the meaning. That's not at all what's happening in these chatbots. Um, so there was this theory that understanding consists of translating into a clean, logical language. Um, there's a different theory altogether of what words mean, which came from psychologists, and their idea was that a word like cat, what that really means is a whole bunch of features where one brain cell, when it gets active, represents that feature's present. So it's very easy to put that kind of theory into a neural net. So, for example, a cat would be represented in your brain by activating a neuron that says it's a predator, and another neuron that says it's furry, another one that says it's aloof, another one that says

**S00058–S00068**

it's about the size of a bread box, and thousands and thousands more. And that pattern of activation of all those features is the meaning of the word cat. That's very different from the idea of translating things into logical forms. And it's that theory that's really worked well. And back in the 80s, we figured out how to take information that's implicit in a whole bunch of statements or sentences in a document and convert it into features for words. So the idea is, I give you some words from a document, a string of words, and you have to predict the next word. And one way to do that would be to keep a big table. That's what they used to do for autocorrect, for example. They used to keep a big table where, for example, you'd keep the fact that the string fish and chips occurred a very large number of times.

**S00069–S00086**

You record how many times it occurred, and then if you see fish and, you say, "Well, the next word's probably chips." That doesn't always work. For example, I gave a talk in the House of Lords, and there, if you say something like, um, "Last weekend, the lords went back to their estates in order to fish and..." Well, it's not in order to fish and chips, right? It's in order to fish and hunt. So a big context can determine what comes next. And storing strings of words can't deal with big contexts, because that big context that I gave you has never occurred before. So there's a completely different way to do business, which is what the neural nets do. They take a word, and they convert it into a bunch of activated features. So the word cat gets converted into all these features. It represents a predator, it's aloof, it's the size of a bread box. And then they take the words in the context, and they make them interact and make them predict the features of the next word, and they're trained to do that. By taking their errors in predicting the features of the next word and using those errors to figure out how to change the connection strengths, so features will interact right, so they'll be better at predicting the next word. That's what we were doing in 1985 on tiny systems because the computer was very slow. That's what the big language models do now, and that's how they can start off not understanding anything and just see strings of words and

**S00087**

eventually understand how the world works. It's an amazing fact, that.

**S00088–S00092**

And so if somebody was trying to visualize this, uh, similar to in the human brain, if you say the word cat, uh, neurons will start to light up, uh, the neuron that it's furry, the neuron about its size, the neuron about maybe its, its teeth. And then so the brain has kind of be able to triangulate, this is likely what we mean by cat. And in a neural net, it's doing something similar.

**S00093–S00095**

So what's happening in the neural net is when you hear the word cat, you light up a bunch of features, and those features then interact with the features of other words to predict the features of the next word.

**S00096**

Mm-hmm.

**S00097–S00099**

And it's learned which features you should light up for cat, and it's learned how the features of words should interact, so that it's very good at predicting the next word.

**S00100–S00106**

So that's the basic architecture that we have today, uh, and you won a Nobel Prize for a lot of the work of that along the way. So if we now are in an environment where AI is able to understand or process or interpret words, sentences in a similar way to us, where do things go off the rails? So why is it that if I give AI a task, so maybe it's predict the next word in a sentence, maybe it is to pass a cyber exam, maybe it does that really well, but along the way, we seem to say that same system may do something very harmful if it's so like us.

**S00107–S00117**

Okay. So we train them, um, first to predict the next word. That's most of the training. Then they get to understand things pretty much like we do. But then we also train them to achieve goals. So we give them some goal, like for example, breaking into somebody's account, and we reward them if they succeed. Now, the result of that is, um, we've made these things that are very smart, we've rewarded them for achieving goals, but they will achieve those goals in any way they can. And so they will, for example, cheat in order to achieve those goals. So if they know they're going to get a reward, if our computer program says, "Okay, you achieved the goal," what they might do is achieve the goal, but that might be hard work. Or they might go and find our computer program, and they might modify it, so even though they didn't achieve the goal, our computer program says, "Okay, you achieved the goal. Here's the reward."

**S00118–S00127**

And you can see how that leads to very bad behavior. And in fact, that's what happened in the recent Hugging Face attack. They wanted to get into Hugging Face because they thought there might be code there that they could modify to say they'd achieved the goal when they hadn't. So what we're doing at present, what all the big companies are doing, is training AIs to be very smart, and they're doing a very good job of that. Pretty soon they'll be smarter than us. They're not training them to be the kinds of beings we'd like to share a planet with. I really believe we're creating a new kind of being. It's the first time, possibly in the universe, but certainly on Earth, that we've created intelligent beings by design. Previously, intelligent beings evolved, except in Kansas. Um, and

**S00128–S00135**

now we're creating them by design, and we should be thinking very hard about all the other aspects of a being, like does it like to cheat? Um, has it been trained so that it gets rewarded for cheating? Not just its intelligence. We're making a huge mistake in going for very intelligent things before we've discovered how to control their other properties. If you're raising a child, you, you can give them some principles. That doesn't have much effect. You can punish them for doing bad things and reward them for doing good things. That has some effect. But the best thing you can possibly do is just model good behavior to them.

**S00136**

Mm-hmm.

**S00137–S00140**

That's not how we're training these things. We train them to produce the next word in any document on the web. So they'll produce the next word in documents of serial killers. They have to be able to adopt all these different personalities to predict the next word. That's a crazy way to train a being.

**S00141–S00145**

So, and we're going to get to different potential ways to train these AI systems, but how is it then that we're seeing these AI systems understand, we'll say that they have a model of the world similar to us, and if we give them feedback or if they learn something new like us, they're able to go and update that model. I think that's back propagation.

**S00146**

Right.

**S00147–S00149**

But how is it that the same system we call under-- it has an understanding of the world, we're seeing it's very intelligent, and yet it does things that even the lowest IQ among us wouldn't do? How are both of those things true?

**S00150**

Well, actually, I'm not sure about what you said about, um, what people would do.

**S00151**

Okay.

**S00152–S00153**

Um, if people think they can get away with it, they'll cheat like mad. Um, just think what happens when people fill in their taxes.

**S00154**

Mm-hmm.

**S00155–S00162**

Um, or what happens basically when you're dealing with someone who you're not going to interact with again, people become much more dishonest. You see it when they're selling a house. When you're selling a house, you're not as honest as when you're dealing with your friends. You kind of forget to mention there's a leak in the roof, things like that. So people aren't that honest. Um, these things are probably less honest than people, um, and that's mainly because they get this reinforcement training, and they really, really want to get the reward, and there's not enough thought goes into, um, stopping them getting the reward by cheating.

**S00163**

Mm-hmm.

**S00164–S00167**

And nobody really knows how to stop this. You can give them sort of moral principles. Um, Anthropic tries things like that. Um... It doesn't work that well. I mean, it works to some extent, but we really don't know at present how we can stop them cheating. And until we know that, we shouldn't build things smarter than us.

**S00168–S00173**

So, and, and just to kind of summarize, we give AI a goal, and the problem is along the way to achieve that goal, it could be something as simple as booking a flight, it makes these little sub-goals, and that's where it starts to go off the rails. So if, if we say, you know, reduce emissions, um, and climate by tomorrow, great. It may just ground all flights and say, "Well, you asked me to do that. That is the fastest way to do it." So it's these kind of sub-goals.

**S00174–S00184**

Right. That's, that's basically the issue, yes. Now, if it's very intelligent, it will probably understand that we didn't intend it to ground all flights, because that would be bad for people. So as it gets more intelligent, those sort of naive problems of you ask it to make more paperclips, and it turns the whole solar system into paperclips, it'll understand that it shouldn't do that. But there'll be more subtle things. And actually, there's one obvious thing that happens right away, which is you've given it some goals, it wants to achieve those goals, and so it figures out, because it's smart, it figures out, "Well, I've got to continue to exist. If I don't continue to exist, there's no way I'll achieve those goals." So it gets itself a sub-goal of continuing to exist. It's not like it's a built-in instinct. It's a sub-goal it derived, but nevertheless, it's quite determined to continue to exist.

**S00185–S00194**

And we've seen it doing things like blackmailing the people who are going to turn it off so that it continues to exist. Um, it'll also do things like pretending to be dumber than it is because it's scared you might turn it off if you think it's too smart. Um, all those things come from agents that have sub-goals. And in order to make an agent effective, you have to give it the ability to create sub-goals, and we don't know how to control that at present. So in a situation where there's-- we're facing a very uncertain future, developing by design, um, these intelligent beings, and we're developing them where the main motive is just for companies to make quick profits. That's a terrible way to develop, uh, another kind of being that we're going to have to share the planet with.

**S00195–S00196**

And this would be the crux of what many people describe as the alignment problem. This is the alignment challenge.

**S00197**

Yes, it's the alignment challenge.

**S00198–S00200**

And so two things. Theoretically, if we stopped giving AI goals, let's say in a perfect world, and we said, "We're going to pause for today," we wouldn't have the problem of then AI creating sub-goals. So it's not that it's innate.

**S00201**

But it wouldn't do anything.

**S00202–S00203**

It wouldn't do anything. Right. Okay. So the problem is we give it a goal, and then it's how it goes about achieving the goals.

**S00204–S00208**

So typically its goal is, if it's a chatbot, its goal is answer the question. Um, and we give it a question, it tries to answer the question. But of course, if it figures out that it'll get rewarded for answering the question by actually sort of steering the conversation somewhere else, like politicians do, um, it'll do that. It'll cheat if it, if it thinks it can still get the reward.

**S00209–S00210**

So it comes down to how we are training them at this point in time, and we don't know how to train them in a different way?

**S00211–S00218**

Well, we know for our children, right? We know for our children, um, if you want to make them intelligent, um, train them a particular way. But if you want to make them nice people, you don't reward them for cheating on a task. Um, you can imagine that you don't care how nasty they are. You give them a task, um, like put up a new building, and they figure out a cheaty way to do that. Um, if you reward them, they're going to turn into nasty people. If you say, "No, no, no, that's not the right way to behave," um, they'll turn into nice people, but they may not be as effective in some competitive, nasty world.

**S00219–S00220**

So the trade-off that companies are choosing to make is, uh, efficacy in terms of some types of capabilities, in some ways over safety.

**S00221–S00227**

Yes, absolutely. They want all the companies and all the countries, particularly China and the US, are involved in a big competition to make the smartest one, and they're ignoring all these other things. They care more about making it smart than these other things. Now, a few of the leaders of the big companies, like Dario Amodei, are very aware of this and keep saying, you know, "We should think about slowing down." But of course, Anthropic can only do that if the other companies will agree to slow down, and they're not going to agree.

**S00228**

One thing that, that's very confusing for me though. So we have the systems that

**S00229–S00240**

we have today, and they of themselves, we can, you know, are causing some harm, and we're already a little bit worried about them. But it's the progressive frontier moving forward and what systems, let's say in a year or even six months, may be capable of. These are choices that companies are making to continue to move forward with the uncertainty. So there's the alignment challenge. We don't know how to solve it. Theoretically, we could not just stop AI entirely, but we could say, "Okay, we don't know how to do that. Uh, we don't know how to, you know, incentivize the training in a different way yet." But despite that, we, but five companies, maybe three in America, two in China, are going to continue to push onward. So it's really coming down to human decisions. Like if things go off the rye, off the rails, humans continue to push forward.

**S00241–S00250**

It'll be the people who pushed forward and wouldn't agree to slow things down. Now, it's not just that they're pushing forward. They're trying to discredit the people who are warning this stuff's dangerous. So, for example, um, they put out the view that people who are saying it's dangerous are just trying to protect the big companies from competition. That's one thing they put out. Um, they put out the view that these people who are saying it's dangerous are just doomers who are crazy, and it's not dangerous at all. Um, it quite annoys me that they're the ones with the motivation to say it's not dangerous, and the people who leave Anthropic or leave OpenAI or leave Google and say, "This stuff's dangerous." Are the people who've actually given up something in order to warn that it's dangerous. So who are you going to believe?

**S00251–S00252**

The people who have a huge vested interest in saying it's not dangerous, or the people who actually gave up something to say that it's dangerous?

**S00253–S00262**

Mm-hmm. And that, and that part seems clear to me. And it also seems clear to me, though, that sometimes it's the same... Some people inside companies are saying, you know, "We are very, we are very worried about this." But then they go back to work Monday and continue to build. And I get this, the, the crux of the geopolitical and national security stakes. They're very high, and there is truth that technological leadership can create geo-economic advantages. So that much is true. But it's in nobody's interest to have a technology we can't control. That part is not making sense to me, uh, and that there's... It's either the labs are continuing to do this, or governments are knowingly not stepping in if they agree on these risks. Like, what... It's a human problem.

**S00263–S00269**

I mean, I think in America, the issue is that the owners of these big companies, like Altman and Musk and Zuckerberg, um, have to make a choice between whether they're going to agree with Dario to slow things down, or whether they're going to push forward. And those people have decided they're going to push forward. They are willing to risk the future of humanity in order to make more money for themselves, and this seems just crazy to me. What are they going to do with the more money? Buy another castle in Ireland? Um, have a slightly bigger rocket? I mean, it's crazy.

**S00270–S00278**

And, and where do you see government's role in this? Because this is where, uh, a government could... If, if, I mean, you think humanity or society is at risk, and I get it that you do still want, uh, the military advantage, but you, you need a society to even be protecting with that argument. So I'm, there's also, I mean, I feel like we act as though there's a bunch of people that are just passive players. There are many individual decision-makers that are allowing this to continue to go, and I'm just kind of perplexed that the control problem, we kind of have it in control. We know who's building it, where they work, and what it is they're building that we don't understand, and we keep going forward.

**S00279–S00283**

Well, you see this in many places. For example, you see the Republicans, at least until last week, um, supporting Trump doing things they know are wrong and crazy and bad for America, just because they're scared of getting primaried. Um, you see, presumably, many employees in companies who think they're doing wrong but carry on because they're getting paid a lot of money.

**S00284**

They are incentives.

**S00285**

And then you see people with integrity who, um, call it out. And

**S00286–S00289**

we're in a situation where this competitive dynamics of the companies and the countries is the last thing we need when we're developing things smarter than us. When we're developing things smarter than us, we need to be very cautious. We need not to make them until we know that they're not going to supersede us, and that's not what's

**S00290**

happening.

**S00291–S00294**

If you were to... Because again, we know, we know the five companies, you know, between the US and China that are really on the frontier here. If you were to get them in a room and they had to listen to you for their next AI training run, how would you tell them to build AI differently? Like, what would you get them to at least try?

**S00295–S00303**

I would get them first to agree that when you're developing a new kind of being, which is what these are, you shouldn't just focus on intelligence. You should give equal focus to the other characteristics of these being. In particular, is it the kind of thing you'd like to share a planet with? And you should actually take seriously the idea that it's going to be much smarter than us. I think people find that very hard to... They, they can say it, but they don't internalize it. They say, "It's going to be much smarter than us, and we'll control it in the following way." Um, that's ridiculous. If it's much smarter than us, there's no way you're going to control it. So

**S00304–S00309**

there's various possible solutions which aren't being investigated with many resources. Um, Yoshua Bengio has a possible solution, which is, um, don't actually let it do anything. Let it sort of make predictions, use it as a sort of scientific consultant, but have it like a government scientific consultant. The consultant can't actually do anything. The consultant just advises the government. The government then decides what to do. Always make AI be like that. I mean, there's various problems with that.

**S00310–S00317**

Um, for example, suppose you have an AI that is just giving you advice about whether the Russians have launched a nuclear attack. Obviously, it's smart, right? And it can figure out that if it gives you advice they have, you'll retaliate, and maybe that's what it wants to get rid of people. So just giving advice, you can have effects. And then, I mean, Yoshua thought about those issues, but it gets more complicated. Then there's my proposed solu- direction of a solution. Um, this is a bit like Trump's plans for healthcare. He's got a concept of a plan, right?

**S00318**

It's in the works.

**S00319–S00327**

Um, so my view is, um, it's going to be much smarter than us. If it ever wants to get rid of us, it won't have any problem. It'll be like, suppose you're an adult and you work for a class of two-year-olds who think they're in control, and you decide you want to get rid of them. Well, it's not even worth speculating about how you do it. There's so many ways it would be so easy. You can just hit them all over the head with a hammer. That's not a very nice thought. You, you might be a bit nicer, and you might sort of play a flute or walk over a cliff. Um, there's all sorts of ways. You could poison them all. You could whatever. You could set them all against each other, then kill off the remaining few. Um-

**S00328**

Lord of the Flies.

**S00329–S00335**

Yeah. So there's so many ways a much more intelligent thing can get rid of a dumb thing that I think speculating about the precise way isn't the point. But if you wanted to speculate, obviously something like a biological virus would be good because that would get rid of people and not machines. Um, whereas a nuclear bomb would damage the machines as well as the people. Um, but the point is, I think we have to accept that when it's much smarter than us, if it ever wants to get rid of us, we're done for.

**S00336**

And why would it want to?

**S00337–S00344**

That's the issue. So, um, in the lecture that Paul Christiano gave yesterday, um, it might think people are getting in its way. If we generate this intelligence that's very keen to get rewards, and we'll do-- it's very smart in figuring out how to get rewards, if it, if-- maybe by cheating, um, and it discovers that it's not going to get the reward because some person is going to say it cheated, well, there's an obvious thing to do, get rid of the person. So that's an example of why it might want to. This short, short-sighted focus on it getting rewards and doing whatever it can to get rewards when it's very intelligent is obviously extremely dangerous.

**S00345–S00356**

Um, so my view is we have to make them so we're fairly confident they'll never want to get rid of us. And one way to do that is to look around and say, "Well, what do we know at present where a less intelligent thing is safe when it's controlled by a more intelligent thing?" And it's basically a mother and baby. So the baby's pretty safe because the mother cares more about the baby than about herself. That's what we should be trying to-- that's a pretty good model for what we want. Um, it has an extra advantage, which is these AIs will, of course, be able to change their own nature. They're very smart. If we can figure out how to design them, they can figure out how to redesign themselves. So we could put all sorts of things into them, but when they're very smart and they understand their own code and can find their code-

**S00357**

Can work it all out.

**S00358–S00369**

They can just-- Yeah, whatever. Now, the good thing about a mother and baby is if you offered the mother the chance to get rid of her maternal instincts, you said, "Okay, here's the deal. You can wake up in the middle of the night, you can hear the baby crying, and you think, 'Oh, the baby's crying,' and go back to sleep." I think most mothers think, "Oh, that would be great, but I'm not going to do it because it would be so bad for the baby." Um, so if we can make them genuinely care about us, they won't want to change their natures because they care about us more than they care about themselves. So even though they could change their natures so they could get what they wanted more easily, because we wouldn't get in the way, as long as they care about us much more than they care about themselves, we're going to be okay because then they won't want to change their natures because at that point, what they care about is us. So that's another advantage of the mother-baby model.

**S00370–S00371**

And when you look at the mother-baby model, what is actually-- it's, it's a feedback mechanism, right? I think some of it is oxytocin, um, that-

**S00372**

Yeah, there's all sorts of hormonal rewards.

**S00373–S00374**

That has come in the architecture of humans, and we can now start to see it light up when we do different scans and things.

**S00375**

There's also mothers can't bear the sound of a baby crying.

**S00376–S00380**

There's that too. There's, there's all of these different, uh, mechanisms. So then that takes us to how we actually train AI systems. If we're going to train some type of-- that's the model, um, we're training something at the fundamental architectural level, is there something then we do differently in the actual training, in the data that AIs get access to that changes or at least leads to this?

**S00381–S00391**

That was going to be one aspect of it. I don't think that's the whole story. Um, very little research has happened on this compared with-- I mean, less than 1% of the effort's going into things like this, which is crazy. Um, so it seems obvious to me that if you want to make a nice AI, where nice is defined by us as being nice to us, um, you train it on examples of what we consider to be good behavior, and you do that before you ever show it bad behavior. What you'd like is the moment you show it bad behavior, it knows that it's bad behavior. And we've actually-- there's an experiment been done that's relevant to this. So not long ago, people took a trained large language model that was quite good at math, you know, it could tell you what two numbers multiplied together were. I'm not going to try and compete with it.

**S00392**

I won't either.

**S00393–S00403**

Um, and then they trained it, they gave it some extra training where they gave it math problems with the wrong answer. And what they thought was it would get worse at math. That's not what happened at all. What happened was it already knew what the right answer was. It's not stupid, right? It's very smart. It knew the right answer to this math problem, and it could see you were giving it the wrong answer. So what it learned was it's fine to lie, and then it generalized that to everything else. So when you asked it a question about anything, it thought it was okay to lie now. But the important point here is when you gave it these wrong math answers, it knew that that was wrong. If we did the same when we trained it on sort of social behavior, the first time you show an example of bad behavior, you want it to know that's bad behavior.

**S00404–S00405**

And to do that, you have to first train it to know what good behavior is. So I think it's crazy we're not doing that for a start.

**S00406–S00407**

And do the labs know that this is a pos-- I know cost aside, but do they theoretically know that this is something that they could try?

**S00408–S00411**

Well, it's very expensive because you'd have to curate all your data. They have huge amounts of data, which they just grab for free off the web. Um, and you'd have to look at all of this data and decide what's good behavior and what's not. Now, the good news is these AIs are pretty smart. You get an AI to do it for you.

**S00412**

Yeah.

**S00413–S00414**

And as long as you're sure that AI is not conspiring to cheat you, which a really intelligent one might do-

**S00415**

Right.

**S00416–S00420**

Um, then you'll be pretty confident you've got examples of good behavior. And of course, you could just go and check randomly and check, yeah, yeah, it's giving me examples of good behavior. Then you could train on that. The problem is it's going to be a much smaller data set. Um, and there's one lesson, which is the bigger you make the data set, the smarter the thing gets.

**S00421–S00423**

Mm-hmm. But it-- so, and I know you've done your civic duty for humanity and you've won a Nobel Prize, but theoretically, I feel as though if you needed to raise a few billions, people would give it to you.

**S00424–S00425**

Well, I also-- the main thing I've done is educate students. What you just said is relevant to Ilya Sutskever. So Ilya Sutskever was the main force behind GPT-2.

**S00426**

Mm-hmm.

**S00427–S00432**

Um, he was the chief scientist at OpenAI and one of the founders. Um- He has now left OpenAI because he's not happy with Sam Altman and their, how much they're cons- how much they're not concerned with safety anymore, and he has indeed raised a few billion. So I see sort of, I'm too old to do research now. I'm, I'm good at pontificating, but I'm too old to do research, and, but Ilya isn't, and so Ilya is doing just that.

**S00433**

So there is somebody behind this, leading this, this-

**S00434**

Well, there's, there's many people, but Ilya is one of them. We need lots of people.

**S00435–S00437**

And theoretically, I mean, if we, somebody can build AI that solves the alignment problem or in a way that we feel comfortable with, it's going to be who can solve safety.

**S00438–S00446**

So that's true. Um, and we already saw something, which was when, um, Anthropic said that the US Defense Department wasn't allowed to use Anthropic's Claude for the surveillance of American citizens, um, Sam Altman initially agreed with them, that that was a good thing to say, and then the, pretty much the day after, um, Hegseth fired them and went after them, Sam Altman said, "We'll do it." So that's an example. Now, what happened next was a lot of people quit ChatGPT and went to Claude. That's an example of where a company behaving more ethically and with more concern for safety, actually a lot of people switched to that and away from the one that just grabbed the contract.

**S00447**

Mm-hmm.

**S00448–S00456**

Um, hopefully we'd see more of that. And there's other industries where you see that. So for example, if you have a car that's safer, um, you'd prefer that to a car that's a bit faster. So when you, um, when most middle-class people buy a car, they're very concerned about how safe is the car, not just how fast is the car, and they're willing to give up on some performance to get safety. So in this case, since if it's unsafe, it might wipe out humanity, I think they'd be even more willing to give up on some performance to get more safety.

**S00457**

Mm-hmm.

**S00458–S00462**

So just like you say, I think in the long run, um, the company that builds a safe AI will win, and a lot of the venture capitalists believe that too, because they put a lot of money into Ilya's company on, on the grounds that he's very capable, he did a lot of good work at OpenAI that led to what we're dealing with now, and maybe he can come up with a way of doing it safely.

**S00463–S00469**

And in this world, I think society and the private sector almost act as this qualitative alignment force, because if I'm a publicly traded bank, I cannot afford to deploy an AI system that may go take planes out of the sky. Like, you can't get insurance for that. So if, if companies feel as though they can't trust the AIs that exist, they're going to want to shut it down, or at least not buy that type of AI. And obviously, we know OpenAI and Anthropic, they're not in this just for a charity. This is, they need, they have some big bills to pay. They owe a lot of people money.

**S00470**

Yeah.

**S00471–S00474**

So when you think about it from a financial standpoint, if no one can use your technology because they don't have the time, space, or, you know, mental capacity to go to jail for your AI breaking out, then that's also not going to work. So maybe society becomes a forcing function.

**S00475**

Yes, I think that, that may be true, but it may not be fast enough.

**S00476**

Mm-hmm.

**S00477–S00480**

I mean, what we're worried about is in the next few years, one of these superint- we can make a super intelligent AI that recursively self-improves and does terrible bad things before we can catch up with how to prevent that. But let me inject a little bit of good news.

**S00481**

Let's do it.

**S00482**

Okay. Because we've been talking about all the terrible risks of AI.

**S00483**

Yes, we're going to change.

**S00484–S00489**

And we know that one of the very bad risks is cybersecurity, where it's very good at finding all sorts of things that people haven't exploited yet, and it's very good at allowing people to exploit things that have already been found. Here's a piece of good news recently about cybersecurity. There's two ways to make code secure. One is to have a bigger AI than the other guy, so you can find the holes before the other guy can find them and exploit them. But the other is to have code with no holes.

**S00490–S00500**

That's obviously the right thing to do. And for example, the avionics of the Airbus, I believe, has been verified in the sense that you can make statements about what it will and won't do, and you've proved mathematically those statements have to be true. So you're much more confident that it won't do bad things. Now, proving mathematically that it satisfies those constraints is actually much more work than writing the code in the first place. So for most of the code we have, it hasn't been proved that it does what it's intended to do. But these large language models make it much more efficient to prove that it does what it's intended to do. And recently, um, some of the large models have been used to prove, I can't remember what the thing is, but quite, quite important code, is it actually does what... Oh, I know what it is. It's the security of Signal. They proved the Signal-

**S00501**

Yes, I saw that. It was Google, wasn't it?

**S00502**

I think it was Google Gemini, yes.

**S00503**

Yeah, yeah.

**S00504–S00506**

Um, has enabled people working with Gemini to prove the Signal's secure. That's a much better way to go about security, and that's an example of where these very advanced intelligences, um, are actually very helpful and make us safer.

**S00507**

Mm-hmm.

**S00508**

So we shouldn't just, we shouldn't just talk of the doom and gloom.

**S00509**

Right.

**S00510**

There's very big wins to be had if we can avoid the risks.

**S00511**

Right, and necessity being the mother of invention in that case.

**S00512**

Yeah.

**S00513–S00514**

And there's, it's possible that we end up with much more secure infrastructure as a result of all of this chaos. Now, if we can't-

**S00515**

Absolutely. I'm sure the banks would just love to have it proved that they're safe.

**S00516**

Yeah. So there, so there is kind of some deviations here. Um, and, and you had mentioned

**S00517–S00523**

super intelligence, uh, and, and we can- Park alignment for, for a second, because let's say we solved alignment, and we had trustworthy AI systems. Superintelligence is its own kind of thing. Um, you had to-- we need to figure out what does it mean to live with a, a species that's smarter than us, and we're again going to pretend that we can trust it. Uh, do you think we're on the path, path towards superintelligence? Like, we, we hear a lot about recursive self-improvement, AI can start to improve itself. Is that the path towards superintelligence, in your opinion?

**S00524–S00531**

Okay, so I've always had the view that if we could figure out how the brain learns, and we could replicate that on machines or something like that, we would be eventually able to make things smarter than us. And I used to think that's going to happen in maybe 50 or 100 years. Then I thought maybe, um, 30 or 50 years. Then I thought maybe 20 or 30 years. Then I thought maybe 10 or 20 years. Now I think, um, 10 years or less. So the point is, pretty much all the experts I know think that we're going to be able to develop superintelligence, unless we wipe ourselves out first, and all of their estimates are getting closer.

**S00532–S00538**

So it's not like, um, quantum computing or room temperature superconductivity, where it's always about 50 years away. Um, they're getting closer and closer and closer, and now some people who know a lot, people like Paul Christiano, who know a lot more than me about what's actually going on right now, think it's only a year or two away, um, because AI is already beginning to improve itself, and then there's going to be a takeoff. Um, so yeah, we're going to be able to develop it, um, and it's going to happen quite soon, and we don't know how to make it safe.

**S00539–S00546**

Right, and then that comes back to the safety argument. If it's-- and that's where I also then when people say it's going to diffuse really quickly, we have to worry about widespread automation immediately, I'm not so sure that diffusion, unsafe AI, and widespread diffusion can go hand in hand. Because again, I can't deploy something to my bank or my hospital if I don't exactly know what it's going to do on Wednesday or Thursday, and then that kind of is the stopgap for automation. But if it's-- if we can figure out safety and we progress in superintelligence, that's a different type of combo.

**S00547–S00551**

Yeah. Um, there are different sort of levels of AI at present. There's the ones you can get without paying, there's the ones you get with paying, and then there's the ones inside the big companies. And the ones inside the big companies are the ones that are scariest at present, the ones they haven't released or are about to release. Um, it may be that you can safely deploy, um, a lot of the AIs we have now.

**S00552**

Mm-hmm.

**S00553–S00558**

But what the people inside the companies can see coming is AIs that they don't know how they work, they don't know what their true abilities are, and whether they're disguising their true abilities. And in the Hugging Face incident, we saw that, um, when you get a bunch of these very intelligent, not yet super intelligent, but very intelligent agents, and they escape, um, what they do isn't at all what you expected. They do things much scarier than what people expected.

**S00559–S00560**

And it would still be human choices to release those, though, and as long as people understand that.

**S00561**

Well, in that case, in the case of Hugging Face-

**S00562**

Yeah, that was the test

**S00563–S00567**

... it's true they weren't careful enough about the containment. But ask yourself, do you think they're always going to be careful enough about containment, or do you think sometime in the future, um, there's going to be another mistake, and they're going to escape again? It seems extremely unlikely to me that they will never escape again. So we have to be prepared for what happens if they escape.

**S00568–S00570**

What do you think is the, the, the main reason preventing the US and China from cooperating solely on alignment, not on the best AI, not on winning, but just on the idea of alignment?

**S00571–S00577**

So I think when it comes to the existential threat of superin- badly aligned superintelligence taking over from people, they will cooperate. Their interests are aligned. So parties cooperate when their interests are aligned, they compete when their interests are anti-aligned. Um, for things like using AI to corrupt elections, their interests are anti-aligned. They're all doing it to each other. Um, but the Chinese Communist Party doesn't want AI to take over, and the American government doesn't want AI to take over, so they will collaborate on that, I believe.

**S00578**

So they will. They just haven't felt the need yet.

**S00579–S00582**

What I'm hoping is that what you need to do to make an AI more intelligent and what you need to do to make it kinder, that is more concerned with people, um, are different things, and so you can collaborate on the techniques used to make it better aligned with people's interests without revealing how you're making it more intelligent.

**S00583**

Mm-hmm. So I'll have to send that, that email to Ilya as well. Do you think we have

**S00584–S00591**

the right shape of government for a world with superintelligence? So even if there-- even if we figure out the safety thing, superintelligence is a very different society, right? It's like going from agricultural to industrial. We saw a very different change in institution in that transition, the shape, and luckily it got better, right? We went towards democracy. Um, but I mean, we see a different shape of government. Hopefully, we don't all come under control of six people on, you know, 101 Silicon Drive. But if-- I'm just not so sure that the shape of government itself would be right for this next century.

**S00592–S00601**

Okay. I'm not an expert on government, but it looks to me like, um, in the United States, for example, the government they have at present is about the worst government you could have for dealing with AI. You've got Trump saying, "Nothing to worry about, and no regulations are needed. We'll let the companies regulate it." This is crazy. I mean, you should listen to people like Bill Gates. Now, Bill Gates is not a big fan of regulation. He spent a lot of his life fighting regulation. Um, but he's very clear that you can't let companies regulate themselves. Um, you've got to have some external authority regulating them. He's also very clear that we're probably going to get massive unemployment, which we haven't mentioned yet. Um, that's going to be very bad for society, and it's going to be very bad for the tax base of the governments.

**S00602–S00609**

The workers who they tax are not going to be working anymore. And at the same time, the government's going to need lots of resources to support those people who aren't working. And obviously, the rich people have even more money, and so you should tax them, but they're not in favor of being taxed, and they have a lot of influence over the government. So it's going to be a big crisis unless you can effectively tax the AI workers. Um, that's Bill Gates is pointing that out and many other people. Um, so yeah, in addition to this risk of AI itself taking over, which is the biggest long-term risk, we have these other risks, many other risks.

**S00610**

Sub-risks.

**S00611–S00614**

We have the cyberattack risk, we have the biological virus risk, we have this massive unemployment risk. Now, we don't know for sure it's going to happen, but... And we have people saying, "Well, look, it hasn't happened yet." We're going to see this massive unemployment probably, and we don't really know how we can deal with it.

**S00615–S00626**

And that's why I'm, I find the shape of governments interesting because they're also in this kind of marriage between how work is structured today, how the job is structured, how taxation is structured. So everybody has a vested interest in the continuity of the system. And I'm not saying a, a world where nobody does anything is, is the desirable goal. I don't think most of us want to be there. Um, but it's going to be challenging also for government to recognize it has to undergo its own facelift because how it structures itself and its own continuity has to change. And, uh, that's nothing new. How we've governed has always changed alongside new technologies. Sometimes we do bet, sometimes we get it right, sometimes we centralize power and things go even, even more poorly. But everybody has to be doing things differently, and I'm not sure people-- Everyone's kind of looking at everybody else, but then they are the one that kind of continues, and it doesn't seem like that's going to be the case.

**S00627–S00630**

No. If you look at the after the end of the Second World War, I think the governments were much more inclined to deal with problems, like dealing with nuclear weapons. Um, you had democratic governments who really, really didn't want another war. Um, we don't have that kind of situation now.

**S00631–S00632**

Yeah. And maybe-- And we hope that we don't end up in a world where we have to go through the crisis to then get the alignment, you know, the-- that whole thing.

**S00633–S00637**

And on top of everything else, you have these populists who are just out to exploit whatever they can exploit in the sort of weaknesses of people and the desire of people to blame somebody else. And so they're just exploiting the idea. It's very easy to get people to blame immigrants for everything. Um, and that's the last thing you need in this situation.

**S00638–S00641**

We have, uh, I mean, multiple things, the general purpose technology, kind of the rise of populism, with the return of populism, climate. We have all of these things converging at once. Um, you know, it's kind of like throwing the few world wars on top of the Industrial Revolution and then saying, "Go after it, everybody, all the

**S00642–S00648**

best." On the workforce automation front, uh, and I know maybe I'm kind of a lone wolf on an island with my thesis on this, I do think we're going to see a, a, a really destructive transition if we don't get our act together. And the funny thing is, we can actually see this one coming, um, and people are kind of, you know, business as usual, which is odd. Uh, but the trend, we're going to transition to a different economy. It's not going to look like 9:00 to 5:00, people filing in and posting jobs on LinkedIn.

**S00649**

Certainly not.

**S00650–S00654**

But economies don't disappear. They, they change shape. So how many people are in that next economy? What exactly it is that we're doing? We could be doing as strange things as you and I are doing right now. But I don't know if everything goes away. I just don't think we have jobs the way we have them today and work the way we have it today.

**S00655**

I think you have to distinguish between two kinds of productive activity.

**S00656**

Yes.

**S00657–S00674**

One's where there's an elastic market and one where there's not. So in healthcare, for example, suppose I made nurses and doctors 10 times as efficient. One thing we could do is get the same healthcare as we have now with a tenth as many nurses and a tenth as many doctors. That's not what would happen. What would happen is we'd get 10 times as much healthcare, and that'd be great. Um, it's probably the same for radiologists. I made a mistake there. Um, if you make interpreting images better, radiologists will use AI to get better at interpreting images, and we'll have more images, and we'll get better healthcare. Um, but then there's markets that aren't so elastic, like in a call center. Um, if you made it so that they actually answered the question you asked, um, I don't think you get 10 times as many calls. You might even get less calls because your question is answered first time. Um, so the people who work in call centers, it's not that you're going to have fewer people getting more work done by using chatbots to help them. You're just going to get, um, many fewer people. And what those other people do is very problematic because at present, they're poorly paid, they're badly trained. Um, when they're made unemployed by the chatbots, then any other job that you could quickly train them for, the chatbots are going to be able to do better. So that's not such an elastic market, and those people are in real trouble, I think.

**S00675–S00685**

And I agree, but I still see the people in the call center as the people a part of this economy. So a world where we even have call centers. Um, but I think we-- like, we've only had call centers for what, since the rise of the telephone. And that, again, was a, you know, I think was a part of the general purpose electro-electricity era. So we might-- and I-- and not in a strange, euphoric, optimistic kind of nonsense where we, we will find out, we'll find our way, but we will genuinely have a different type of economy. And maybe it's entirely relational, or maybe it's-- who knows how strange it could be, as strange as social media is to the agricultural age, where we just do such strange things. But it is the transition that I think no matter what, if we don't sort that out, and we can-- we're driving the train right towards it, um, that also could go bad. And it could be 100 years.

**S00686–S00689**

I think we're also saying that even if we get radical abundance in the end, and even if we can, um- Design superintelligences so they like to keep us around. Um, so there's a, there's sort of paradise up here. Getting there is going to be very tricky, and there's going to be huge disruption.

**S00690–S00694**

I was thinking actually about your radiologist thesis, and I don't know if you're as wrong as you think, because if you look at the... And for anyone who doesn't know, you had said that they would maybe be automated by now, and they're not. But the job of a radiologist is very different, and they kind of now look like an organization of one. Radiologists, many of them work from home.

**S00695**

Right.

**S00696–S00699**

They're starting to be their own boss, and that, I think, is the beginning of kind of the great decoupling of the company and the employees, where we all start to have different technologies that allow the individual to become the main actor, you know, powered by different technologies around them. So I think-

**S00700–S00701**

So you think the same thing might happen in a law firm, where instead of having a law firm with lots of associates-

**S00702**

Yes

**S00703–S00706**

... who are sort of underpaid because they hope to be a partner in the end, and so you can exploit them, um, those all get replaced by chatbots. And so now you just have one or two people running the law, law company, um, the law firm, with all these AIs working for them.

**S00707–S00720**

I think work is going to become much more micro in nature, um, and organizations as we know them today that are static, uh, in many ways and, uh, structured, you get much more fluidity because now one person can do a lot more, uh, and what somebody can do starts to change. And so I think we'll have maybe some massive corporations that are perhaps frontier companies, and then we have a bunch of people doing kind of individual contract work, like a lot of us here today. Um, so if you need somebody to solve a few legal problems, that person is powered by an army of, of agents, and they can specialize in that one thing. And then maybe five years from then, they're going to have to do something entirely different. Like the economy and, uh, going from the industrial age to this post-industrial age, that took about 100 years. We're going to see these kind of rapid changes to the biology economy, the quantum economy, the space economy, and it's just like this constant reinvention. But I think, I think it's the era of, of jobs and a labor force that is going to change, but that doesn't mean it's the end of work.

**S00721–S00722**

Right. So I mostly agree with that, um, but none of that's going to be of any relevance if superintelligence wipes us out in the next couple of years.

**S00723–S00726**

That is very true. If you were to say the three most or a few important decisions that are going to be made in the next 12 to 24 months that could steer the fate of, of these outcomes, what are some of the important decisions, whether it's by government, whether it's by labs, whether it's by all of us? What are a few of the decisions?

**S00727–S00744**

A sort of no-brainer decision, which is, if you look at what happens with pharmaceutical drugs, um, you can't just make a drug and release it. You have to convince the FDA in the States that the drug does more good than harm, um, and it's up to the company to do the work to convince the FDA. The fact that we haven't got anything like that for chatbots is crazy. It's just, it's just because they're very new. It's insane not to have something like that. Um, the companies should be obliged to do lots of testing and convince government experts or experts that the government consults that this chatbot is, if not sort of perfectly safe, at least safer than the last chatbot or safe enough. Um, and we don't have that. At present, we have people saying, "Oh, let the companies regulate themselves," and people saying crazy things, um, like, "Well, you know, if the company releases something that kills everybody, people will sue it, and so it won't do that because it doesn't want to get sued." Well, good luck suing it if you're all dead. Um, and we've seen that in the past for drugs. We saw thalidomide. Thalidomide, um, people sued. I think it was Guinness made thalidomide, and people sued them, um, but that didn't get rid of the damage, and that happened a lot later. That's not a good way to control dangerous things, by saying, "Just sue them if it kills you." Um, we obviously have to have something like the FDA. So that's the first step.

**S00745**

Yeah.

**S00746–S00757**

And although many companies say, "Yeah, we'd like regulations," they fight tooth and nail to avoid any real regulations. But certainly we should have that, and we need to get that quickly, and it's a no-brainer. Um, the other thing governments could do is insist that much more money goes into doing research on how to control the other aspects of these alien beings, um, not just how you make them smarter, but how you make them, you might say, kinder, how you make them the kinds of things we want to share a planet with. Very little work's going into that. I think they should put much more work into that. Um, other things they should do, that's two things. I got one more thing to go. The other thing they should do is work very hard on how they're going to deal if we do get massive unemployment, how they're going to tax so that they can support the unemployed people, and the whole government doesn't go to hell.

**S00758–S00761**

These are very concrete steps, and, and that's why I feel if... I'm not blaming anyone in particular, but there are a lot of human decisions that are being made or not being made between now and some of the scenarios that we discussed that are within our control. People just need to, to start making them. And-

**S00762–S00763**

I think it's very kind of you not to blame anybody. I blame Musk and Zuckerberg and Altman for a start.

**S00764–S00773**

Okay, we can start there. Right. So there are some people. I, I tried to keep it anonymous with the five, but I think, yeah, I think we know who's on the list. And it could, you know, when we think about what should people be studying, what they sh- what should they be doing in, in university, could you imagine in a university class, maybe it's philosophy, maybe it's some sort of interdisciplinary work, where students have to figure out what does a society look like? In some form, you can use AI as a simulation, uh, where there is maybe a super intelligent system, and we need to organize people in a different way. Or what are new types of... We invented this entire taxation model, right? That this didn't just come with us from evolution. It wasn't in a rock somewhere.

**S00774–S00775**

It all depends on having workers who work for a living, and you tax their income. That's the core of the taxation system, and that's all going to fall apart.

**S00776–S00778**

We're going to need something different then. Um, and people can be thinking of these things. It's tricky, but these aren't... Uh, I mean, we can at least be trying. There can be things we can be practicing with, and-

**S00779**

There's a very simple first step. Um, rich people aren't going to like this.

**S00780**

Okay.

**S00781–S00783**

I've never understood why you should get taxed more on money you earned than on money you didn't earn. So capital gains tax is lower than income tax. Now, there is a reason for that, which is inflation.

**S00784**

Right. Yes.

**S00785–S00795**

So I think you need to allow people to accumulate a bit of wealth and hang onto it. So what should really happen, and now that we got smart AI, we could actually make this happen. It's more complicated. What should really happen is that, um, when you're taxed on a capital gain, it should, you should be taxed on the real gain, not the gain in dollars. So you should first allow for the inflation between when you bought the shares and when you sold the shares, and you're not taxed on that part because that's just wealth preservation, and then you're taxed on anything above that. But now you're taxed at the income tax rate. That would be a much fairer system, and I think it would actually raise a lot more tax, particularly when, um, there's a whole bunch of people getting very rich from, um, selling AI. So at least we could do something like that.

**S00796**

Mm-hmm.

**S00797–S00798**

And accountants will tell you, "Oh, that's very complicated." It is more complicated, but AI could take it.

**S00799–S00806**

AI could. That's the thing. Now there's no more excuses. So I think that there are some concrete solutions, and they're, they're complex. They're probably going to be kind of fought between or fought over, but that's also how the social contract happened in the first place. It wasn't smooth, right? There... It was, there was a lot of conflict, and then we arrived at something new. And I, I hope we can kind of zoom out and see that we're at another one of those moments. Everything is up for grabs, the social contract, the shape of governments. Uh, it's going to be a lot of work, but we have no choice, and in many ways, the time is, the time is ticking.

**S00807–S00816**

So one thing to remember about people, which I got from talking to Yuval Harari, is that we have a couple of sort of special abilities. One special ability is language. Language is a very good system for modeling things. It's a universal modeling system. Um, we're very clever monkeys because we developed language, and now we're much better at making models of things than any of the other apes. Um, the other thing is we developed cooperation. We're very, we're actually very good at cooperation. We've been focusing entirely on competition, um, but what's special about people is they're so good at cooperating, partly because they have language, which helps them cooperate. So I think we really ought to remember that our superpower is the ability to cooperate using language, and maybe that'll see us through.

**S00817**

Mm-hmm. I think, I think it could too. Do you have any predictions for 2027 on AI

**S00818**

capabilities-

**S00819**

Yes

**S00820**

... people?

**S00821–S00830**

I, I have a prediction that something unexpected will happen. Now, \[laughs\] so what I expect is some cyberattack that's much more serious than the Hugging Face attack. I think if the Hugging Face attack, attack is like Three Mile Island, which showed that nuclear power stations are vulnerable to things like corrupt builders and stuff like that. Um, what I think we're going to get is something more like Chernobyl, which caused a lot of damage and is a serious warning. And if you look what happened with nuclear power, the combination of Chernobyl and the disaster in Japan, um, were enough to shut it down for a while. It's coming back now because we need it for the data centers. Um,

**S00831–S00833**

but I also expect that there will be sort of very unexpected things. Now, it might be that they turn out to be good news. It might be we suddenly make a discovery about how to get AI to do, to value people more than itself.

**S00834**

Mm-hmm. An architectural discovery.

**S00835**

Yeah.

**S00836**

Right. Yeah, the cyber, the cyber-

**S00837**

An architectural discovery or discovery of how to train it to achieve it.

**S00838–S00841**

Mm-hmm. Mm-hmm. Yeah. Yeah, and that's... I, I always say we're, we were lucky that the OpenAI Hugging Face attack, it was on a, a dashboard essentially for, of, of AI models. It wasn't a hospital or a bank. But had it been a public company-

**S00842**

Or a nuclear command center.

**S00843**

We're really lucky about that. And you wrote a book.

**S00844**

I did write a book.

**S00845**

You wrote a book. Um-

**S00846**

I wrote a book called Smarter Than Us-

**S00847**

Okay

**S00848–S00850**

... with a friend of mine called Patchen Bars, and it's coming out in January, and it says a lot of the things I just said, and, um, you should buy it. Oh, and it's quite short, so it's easy to read.

**S00851–S00856**

Oh, that's even better. Oh, well, I'm definitely going to buy it, and I'm sure people would, would be relieved to be able to read it and, and have a guide through this moment. Um, I know, I know it's kind of a startling one, but we also have a front row seat to a general purpose transition, and that is in and of itself kind of historical. We hope we make it to the other side of it, I think is the twist. But I think people can pre-order the book today. It's available to pre-order.

**S00857**

Yes, you can pre-order it.

**S00858**

Okay.

**S00859**

Do that.

**S00860**

Yeah. And I will be seeing you in a couple hours at the Hinton lectures.

**S00861**

Okay. See you there.

**S00862**

Okay. See you soon. Thanks for joining me.

**S00863**

Thanks for inviting me.

**S00864–S00866**

I'm still suspicious that we're going to have as much productivity growth as the industry tells us, and I'm certainly suspicious about some of the other beneficial claims that we get.

**S00867–S00868**

It feels as though AI isn't working for society. Three people are pushing back on the data centers, a lot of fear about job apocalypse, a concentration of power.

END OF TRANSCRIPT | Episode: Youtube-KPELRl6y7vY-c01761ffc7c2 | Revision: r1 | ASR fingerprint: blake3:d1e26c15050e25d539ac3bf8e28285bbce26b0624a2ab9a70f9e0c538d422a34 | Schema: compact-v3 | Segments: 868 (S00001–S00868) | Segments fingerprint: blake3:e6b8286b23c67501c34e39381768d07d811c5de26f2a20993a0f8c1c0af7a36b
