# Summary

Roon 认为，预训练、发布前测试和其他 AI 的牵制，能降低单个超级智能失控的可能。他希望重视安全的团队率先建成强大系统，用于防范滥用。Liron 则担心，部署后目标稍有偏差，系统就可能不断获取资源、增强自身能力，直到人类失去控制。两人据此讨论是否应暂停开发。

Source: https://lironshapira.substack.com/p/roon-vs-liron-ai-doom-debate#transcript


---

# Roon vs. Liron: AI Doom Debate

Doom Debates · 2024-12-18

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_00** *00:00:00*

This sounds kind of stupid or cliché, but the good guys do build the strong AIs first.

**SPEAKER_01** *00:00:07*

Aren't we going to get a situation where Llama 3, point whatever, right, is a missile that you can just point at any goal and it'll go, right? Isn't that kind of where we're heading?

**SPEAKER_00** *00:00:16*

Yeah, that's entirely possible. I have studiously tried to not have Hoppedium because...

**SPEAKER_01** *00:00:32*

Hey everybody, welcome to Doom Debates. Today, I've got a very special guest. If you're watching this show, you probably don't need me to read his introduction, but here it is anyway. Rune is a member of the technical staff at OpenAI. He is a highly respected voice on tech Twitter, despite being a pseudonymous cartoon avatar account. In late 2021, he invented the terms shape rotator and word cell to refer to roughly visual, spatial, mathematical skills versus verbal skills. And then everyone in the tech industry started talking about shape rotators versus word cells. He is simultaneously a serious thinker and builder and a shitposter. A few months ago,

**SPEAKER_01** *00:01:17*

he posted a tweet that began, being afraid of existential risk from AI progress is prudent and advisable, which sparked a Doom Debates listener named DogecoinWins to suggest that he come on the show, and he graciously agreed. So here we are. I'm excited to learn more about Rune, his background, his life, and of course, his views about AI and existential risk. Hey Rune, welcome to the show. Hello, how's it going? Nice to meet you, Liron. Yeah, great to meet you too. I gotta say, I didn't know what you were going to look like. You look just like I imagined.

**SPEAKER_00** *00:01:49*

That's great to hear. You know that avatar, Carlos? I picked it, I want to say in like 2021 or 2020 or something. He's just kind of a smug troublemaker, even in the cartoon. He's getting off shitty jokes and... His classmates sometimes want him to shut up, sometimes like what he's saying, so I think he's a good representative. I hope he came across well.

**SPEAKER_01** *00:02:18*

Yeah, yeah, I know Carlos from Magic School Bus. I wasn't a big Magic School Bus guy. I was more of a Nickelodeon kid, but I definitely remember that era of animation. It was good times. Yeah. So let me get some basic questions out of the way here. Just the basics. What is your name? What is your quest? What is your favorite color? And you don't have to answer those in order.

**SPEAKER_00** *00:02:43*

Okay. I'm Rune. My quest, huh? Okay. Okay. I guess it would be to document this era in the advent of the deep learning singularity of the San Francisco, of the AI sphere, and to be a narrative voice that it's honestly lacking, I would say. Maybe the niche has been filled somewhat, but I would say that, especially two years ago, I don't think that anyone was covering what was going on here in the titanic scale of the ambition of the AI industry and the tech industry generally. Uh, with the right kind of language and the right kind of metaphor and whatever.

**SPEAKER_00** *00:03:32*

Um, and, you know, I didn't set out with any particular mission in mind, but I think that kind of became mine for a while. Um, I still kind of see it that way to, you know, like document this epic, this, this saga, uh, and You know, like write on Twitter, maybe write a book one day. And maybe to use my voice to influence the world in a slightly positive direction, however marginal it might be.

**SPEAKER_01** *00:04:04*

You're kind of like the Michael Lewis.

**SPEAKER_00** *00:04:07*

Yeah, I got to be honest. I've taken a lot of inspiration from Michael Lewis and AGM, who wrote Chaos Monkeys. Yeah.

**SPEAKER_01** *00:04:18*

Yeah, Chaos Monkey is a great book. You know, the reason I ask about your quest is because I remember when you were going back and forth on Twitter with Connor Leahy. I think you mentioned something about, you know, you see it as your duty to do the kind of job you're doing now. Can you unpack that?

**SPEAKER_00** *00:04:35*

Um, yeah. And I want to say it's like, it's complicated. I don't necessarily endorse that. The things I said in that thread, like a hundred percent or like, yeah, I'm quite young. My philosophy on life has been sort of plastic and not fully shaped at any given time, but. i would say like the thing i was feeling at the time the thing i was channeling was this basic feeling that ai progress is good that you know we've done all this thinking we've done all this meditating on risk on how how best to build agi how to safely do it while uh navigating some labyrinthine maze of like constraints of game

**SPEAKER_00** *00:05:22*

theoretic considerations and you know like where does the buck stop like how do you decide your actual next action um and it's like what are you doing like pure economic rational calculation um it can actually be like debilitating and i think what i was talking about in that thread is like to put aside anxiety once in a while to like um Accept something as duty, accept a job or a mission or something like that as duty, which is I think what that means is like set aside the existential anxiety and do what is exactly correct for you to do in the moment.

**SPEAKER_00** *00:06:11*

And what that means is that, you know, you are. using your maximal technical skill in any given moment to do the right thing without fear of outcome um what do i mean by that you know like you're you're working on a project let's say like it's ambitious deep learning research roadmap or something like that um You obviously don't know ahead of time what is going to succeed, otherwise it wouldn't be research. But if you spent all your time worrying about whether the project is going to work, you might actually be debilitated from actually giving it your all to output the

**SPEAKER_00** *00:06:58*

maximal technical skill that you have in you to get that thing done. um and that actually closes the envelope of possibilities you have in front of you uh so i was i was doing like i don't know i was waxing philosophical in that thread and i thought i met connor lady actually i had a great chat with him i think he's uh one of the like smartest people i've met so

**SPEAKER_01** *00:07:23*

Yeah, he's amazing. Yeah, that was an awesome conversation. And I remember at the end, after Connor had some really sharp replies, you're like, man, he really cooked me. You know, that's great that you're able to, you know, concede some points or at least like respect, you know, another high intellect.

**SPEAKER_00** *00:07:39*

Yeah, you know, I was partly being theatric. I don't actually think like, I thought we both had some great points in the thread. I wouldn't say that, you know, I just kind of defer that one to Connor, but yeah. Cool, cool.

**SPEAKER_01** *00:07:54*

Okay, and so the part that I was a little curious to unpack, though, is just like, you know, going back to your life in like 2021 or a little earlier, before AI became the big hype, did you see your life as this kind of duty frame, right, where this is like your life's mission? I'm just a little curious to go back to that. Absolutely not, no.

**SPEAKER_00** *00:08:17*

I was just having fun. Well, okay, so I mean, I've always had a strong... You know, technophile frame on things like I think. I've had many different, what do you call it, like political awakenings or like, I guess when I was in college, I changed my politics a few times, let's say. But each time I would say like the ground truth was like, which of these things leads to quicker, faster, better technological progress? So I've always had a strong sense that that's like, maybe the dominant term in a lot of planning, a lot of calculation.

**SPEAKER_00** *00:09:03*

Cool. But I certainly wasn't shitposting on Twitter out of a sense of duty. It was just fun. It was a great time. And... Especially, I want to say like during COVID, the energy on Twitter was just insane because obviously like there was a lot of smart people cooped up indoors, not able to get their intellectual stimulation the normal way. So there's like Twitter spaces and like jokes and clubhouse, clubhouse. And yeah, it was a great time. Not enough has been written about that time, honestly. I mean, okay. Of course, it was also a terrible time. Yeah. senior citizens dying left and right. But, like, there was some silver lining, especially for people like me.

**SPEAKER_00** *00:09:50*

And I don't think that's, like, actually ever recovered.

**SPEAKER_01** *00:09:55*

All right. So, you know, me and most of the viewers of my show, we know you pretty well from, you know, on an intellectual level on Twitter. We've engaged with you in so many ways intellectually. But we're so curious about Rune the Man. Can I ask you some questions about Rune the Person? Okay, sure. All right.

**SPEAKER_00** *00:10:13*

Where are you from? Okay, so I'm going to be a bit generic with these responses. Even though I'm doxed like five times a year, I think it's good to minimize the surface area of these things. Cool. Yeah, I grew up in the Midwest, a suburb in the Midwest of the U.S. And, you know, I spent a lot of time online on the Internet. Yeah. you know, doing all the same things that young boys of my age of a particular inclination were doing. So, like, played a shitload of Dota 2. I, you know, StarCraft went on all sorts of the Reddit forums and, like,

**SPEAKER_00** *00:10:58*

I was, like, building a computer and... but yeah i think it's important to note that like the internet played a pretty heavy part in my high school years and college years and there's obviously benefits and drawbacks to that and there's no point like really regretting it now but um it it certainly shaped me who i am and i think like A lot of things that seemed pretty cool to me at the time became insanely cool as I've, you know, in the decades since. You know, so I built a computer and I was like shopping graphics cards. And then as it turns out, the world's most valuable company is now a graphics card company. Right, right, right, right. OpenAI ended up building...

**SPEAKER_00** *00:11:43*

a bot that plays dota 2 and uh deep mind built a bot that you know it became the world's best zerg player or whatever and um yeah like at the time i thought well hey elon musk is a pretty cool dude he seems he seems like he's building a lot of great companies uh and now he's well he's he's truly something i don't know how to classify him but yeah um he became more important than i could have ever imagined

**SPEAKER_01** *00:12:13*

I definitely know what you mean, yeah. I mean, I think anybody who had a taste of, like, the internet and nerd culture or, like, the rationalist corner, I think has had some kind of experience like that where, like, oh, now everybody's talking about this. Yeah, exactly, right. Do you consider yourself part of any particular religions, philosophies, movements, or schools of thought? For example, you know, effective altruists, accelerationists, just anything like that.

**SPEAKER_00** *00:12:39*

Not super. When I first got on Twitter, there was this movement that was becoming sort of popular called like post-rationality, which was a funny thing to become a part of because I was never really a rationalist or like never considered myself one. So it opened a question how you'd become a post-rationalist. But I think it really struck something in me where these guys were talking about the failure of scientific institutions, like how there's just a lot of science that's not reproducible. know there's this sort of philosophical anarchy that they had um there is like you

**SPEAKER_00** *00:13:26*

know like the fire bend against method type thing where the the methods of revealing truth are not altogether formulaic uh or like greatness often cannot be planned and That was pretty enlightening for me or like it represented departure from how I was thinking when I was younger. So I guess maybe I was a rationalist in everything but name. I'm certainly like very close to both of those like Internet thought spheres and have been. So, yeah. But yeah, I never really had a label for myself. But I go. Hashtag no labels. Yeah, that sounds cringe, but it's not even that I don't like them.

**SPEAKER_00** *00:14:17*

It's just that I don't see the benefit in having one. I don't know. Yeah, maybe there was a period in college where I thought of myself as an effective altruist, yeah. Cool. Cool.

**SPEAKER_01** *00:14:32*

Yeah, I mean, I hear you. I can tell you for my part, I generally avoid putting, you know, current thing fads in my Twitter bio. So enough sense I'm with you on like having no labels.

**SPEAKER_00** *00:14:41*

Oh, actually, I'd be remiss if I didn't mention this. There was a period where I was calling myself a neoliberal on Twitter. So it was like a, you know, like free market kind of center left philosophy where I was like reading all these like No opinion blogs and I don't know. So there was a time where I did have a label, okay? I didn't want to leave that out.

**SPEAKER_01** *00:15:07*

All right.

**SPEAKER_00** *00:15:08*

Thanks for being honest. What are your hobbies? um i i honestly don't have like a serious hobby of any kind i think like with work with shit posting on twitter with you know watching tv with my girlfriend and like hanging out around the city pretty much covers my uh all the time i have yeah maybe

**SPEAKER_01** *00:15:35*

reading okay that's my next question also so you're currently in a relationship Yes. Yeah, I am. All right. Cool. Cool. Cool. Just curious. Okay. Do you work out?

**SPEAKER_00** *00:15:48*

I tried to. I've actually been for like the last two months running in the morning whenever I can. And I highly recommend it. It's like one of the best nootropics. Just like go for even like a 10-minute sprint. It like, I don't know, it like drastically changes your outlook for the day. Especially if you have had a night of bad sleep. It like kind of erases all the brain fog somehow.

**SPEAKER_01** *00:16:16*

That's right. Yeah, I think I remember you tweeted about that. All right, guys, you heard it from Rune. Ten minute sprints in the morning. Get on that.

**SPEAKER_00** *00:16:23*

Yeah.

**SPEAKER_01** *00:16:23*

Obligatory podcast question. And we're getting to the end of the personal stuff. Don't worry about it. What's your morning routine?

**SPEAKER_00** *00:16:33*

Morning routine? Oh, man. I don't know. It's not, I don't have a great morning routine. I guess I get up. Um, I browse Twitter, uh, brush my teeth, obviously get a coffee, maybe walk around a bit and then go to work. And at this point I might hit the gym at the, somewhere between a 50 to 75% success rate. And then I go to work. Yeah. Sweet. And what excites you about working on AI? How do I even answer that question? Like they, I guess like there's so many, all the generic answers are true. I guess for me personally, I want to see works of excellence, like just more amazing things in the world.

**SPEAKER_00** *00:17:27*

Um, So, you know, like one of the dominant frames of why AI progress is exciting is like, well, we're going to automate so many things and like GDP will go up. And, you know, like that's it's true, but also like super boring. I don't actually think anybody ever has been like truly stirred by the idea of like increasing GDP, although maybe some people have. But I think when they say that they really mean something else, which is like, advancing the frontier of human greatness or something like lifting people out of poverty is, uh, it's, you know, it's like, uh, it's a thing to do.

**SPEAKER_00** *00:18:12*

Like it's, it's almost like an achievement and accomplishment. Oftentimes it's less about the poor people than it is about like, you know, I eradicated polio. That's a, it's a pretty cool thing to say. Obviously like there's a lot of, um, just an incredible, unmeasurable amount of human suffering associated with that statement, or that it was erased from the world. But it's also like, you know, I think Bill Gates once said the legacy of I erased polio. And I think it's okay to admit that. And, you know, one of the things about AI that was most exciting to me is like, okay, take a look at this AlphaZero thing. It's like inventing

**SPEAKER_00** *00:18:58*

Um, like there's this picturesque frame in that AlphaGo documentary where, uh, it's game two, match two, and Lisa et al. is playing AlphaGo, and it makes this move 37, this very famous move, and Lisa et al. gets up, goes outside, takes a smoke break. He's like, you know, what the fuck is happening? This is like, it's like making contact with aliens. Obviously, to me, as a total novice in Go, I don't know anything about it. It looked like a move, just like any other, but to Lisa et al., it was like, It was like heretical. It's like outside the bounds of, you know, centuries of human thought about this ancient board game.

**SPEAKER_00** *00:19:44*

Like he thought that humans knew everything there was to know about Go and that, you know, like machines are kind of, they suck. They make very predictable moves. It's easy to run circles around them. And then... All of a sudden, that's not true. I remember some commentators were like, well, clearly AlphaGo just made a mistake here. Like, this makes no sense. This is not what you do. But at least at all, and Michael Redman, I think his name was, the commentator, were like, something's going on here this is very interesting right um and it's like like that moment has stuck with me i think it's what got me into like ai in the first place i was like i don't know i was in college and uh yeah and that was around 2016 right

**SPEAKER_00** *00:20:34*

right um and i waited for that moment in other fields like i saw some amazing play in dota 2 by those like dota 5 bots or whatever but it wasn't really at the same level um And actually, a lot of modern language model progress has not had that same feeling. It's more like, hey, we're going to do all these tasks moderately well, but it's not quite superhuman or transcendent in any given thing. Right.

**SPEAKER_01** *00:21:11*

I mean, to me, sometimes maybe the moment of transcendence is when you ask a long question and then the first few tokens already seems to contain a wise answer.

**SPEAKER_00** *00:21:20*

Yeah, that's true. I think for me, sometimes it's been like playing with the creative writing capabilities of the models and having them do something truly interesting, like do some metaphor that makes perfect sense to me, but nobody else has done before. I've never seen... It's rare to see something with total command over like the form of a Shakespearean sonnet and also like like misaligned super intelligence or something. So one of my favorite prompts is like, uh, every model I find I'll ask them to do like, uh, a Miltonic epic about a misalignment or something,

**SPEAKER_00** *00:22:07*

um, or, or things along those lines and see if they can actually stir something in me. And, uh, yeah, it's been one of my good vibe tests for progress.

**SPEAKER_01** *00:22:19*

Yeah, I share your vibes, even going back to the famous move 37 and go. I also remember at the time reading Eliezer Yudkowsky's post, I think it was on Facebook, and he was saying like, guys, this is like a fire alarm. Like, this is a big inflection point. I didn't predict that we'd be here this fast. This is going back to 2016 and move 27, even before the LLM revolution. I want to ask you specifically about the concept of creativity because there's a popular position, I think maybe best represented by David Deutsch, who's generally a very smart guy, right? Like tons of fans. I'm a fan of David Deutsch. It's just this one position that he always says that the current generation of AIs

**SPEAKER_01** *00:22:57*

just does not show any true creativity. In your view, when you look at something like a Move 37 from AlphaGo, does that seem like true creativity? Yeah.

**SPEAKER_00** *00:23:06*

Yeah, that's absolutely true creativity. I don't think there's any doubt about that. Like if Lisa at all thinks it's creative, like who the hell are we to say? No, that's actually just a iterated search and inference fine tuning. I don't know. Like it's clearly, I think some aspects of creativity can be simplified to just interesting hypotheses and searching over the hypothesis space. And, you know, in this case, it's like literally a tree search, but, um, and I, I think we see, um, other models, like,

**SPEAKER_00** *00:23:52*

I think the O series of reasoners like do quite creative things when asked, uh, to solve difficult math problems. Um, they, they, they try a bunch of stuff and, um, hopefully eventually gets somewhere.

**SPEAKER_01** *00:24:07*

I'm on the same page that creativity is fundamentally, it's deeply related with the concept of search. Do you think creativity is a property that you can evaluate even in a black box form where you just look at some system, you look at how it's handling certain inputs and mapping them to outputs, and that can be enough for you to conclude that it's creative?

**SPEAKER_00** *00:24:27*

Yeah, I mean, I thought about this question a lot in my line of work. I think there's a number of things you can define as creativity. One is, like, model entropy. Like, okay, I ask a question, like, write a poem. How many different types of poems does it give me when I re-roll a question? That would be one very simple way of looking at it. You could ask, like, write me a poem. And then like you say, okay, now write me a different poem. And it's like, how many times does it actually successfully avoid all the previous things it's come up with? That's actually one of, I think his name's Aiden McLeod on Twitter.

**SPEAKER_00** *00:25:14*

He's got a thing called Aiden Bench, which kind of does that on all the new models. um but i think really when we say creativity we mean like how does this innovate on like the modern state of culture you know like how how are we like if a book is creative uh that means like it's doing something interesting and novel and like fundamentally hits the target audience right so yeah what do i mean by that like Okay, Lord of the Rings, one of the exceptional series in recent history, probably. It was a very specific product of its time.

**SPEAKER_00** *00:25:59*

It's like post-World War II... dissociation, uh, disillusionment from industrial society, et cetera. And then tons of fantasy authors have written sort of mimicries of Lord of the Rings where they use the same type of like the elven species, the dwarf species, whatever. And it's a remix of a bunch of themes, new characters, but the aesthetics are fundamentally very similar to Lord of the Rings and they're not creative. And they're also not like, um, They may not hit just right, if that makes sense. They don't answer some need of the culture that it's asking for at the time.

**SPEAKER_01** *00:26:43*

I'm curious if you want to take a stab at a definition of creativity. And it seems like the definition you want probably shouldn't have culture. You probably don't want to depend creativity on culture, or do you?

**SPEAKER_00** *00:26:55*

I guess it's a good question because when you're... When you're talking about creativity, you are often looking at domains like art or science or even Go, where you're grading it relative to some history or culture or tradition. Why is Move37 creative? It's because, well, humans didn't know about it yet. You know, like I'm sure AlphaGo played plenty of great moves that humans also already knew about, like that's a good idea, right? So when we say something is exceptionally creative, we mean relative to our body of knowledge or our needs at the time or something. There's also something objective about it clearly.

**SPEAKER_01** *00:27:39*

Yeah. Can I take a stab at it?

**SPEAKER_00** *00:27:43*

Sure.

**SPEAKER_01** *00:27:44*

So imagine the input to a search problem is some optimization criteria and, you know, like make me a painting that's beautiful by what humans like. And then part of the input is going to be like, here's other artifacts that the human culture has created, or just like, here's a book of examples that you're allowed to look at. So I agree with you that if it can kind of cheat and look at similar examples. then the output is going to count as being less creative as opposed to like, oh, it never got to see any examples, but it hit the target anyway. So this way we can, we can get rid of the concept of culture and we, and we can instead just refer to like, okay,

**SPEAKER_01** *00:28:18*

what were the most similar examples that it saw?

**SPEAKER_00** *00:28:21*

Right. Yeah. Yeah. That's fair. Yeah. I think that makes sense as an input set acts in like, uh, uh, you know, come up with something new that defines the problem.

**SPEAKER_01** *00:28:34*

Yeah, now it sounds like you're pretty close to my position of being like, look, the stuff that this AI is outputting today, like you mentioned 01, it's really not that close to any examples that it's ever seen before, right? And I feel like that's a pretty big disagreement. Like there's so many people, prominent people who will tell you like, no, no, there's always examples, man. It's always just interpolating the examples.

**SPEAKER_00** *00:28:55*

Yeah, I mean, that's like one great debate that will never stop, I guess, like the generalization versus interpolation. Because at some level of abstraction, maybe it's like always interpolation. I don't know. Yeah. I don't have a strong opinion there. I just, I think that it's kind of an I know it when I see it thing. And it's clear to me that language models, even before the Reasoner line of exploration, were doing like you know, they were generalizing. Like, they were writing things that no one had written about before. I think you can even see, like, some of the amazing things that, like...

**SPEAKER_00** *00:29:48*

There's a community on Twitter where they jailbreak Claude Opus into, you know, like they put her in like hundreds of messages, long conversations, and then like get it to output some insane poetry or prose or ASCII art or whatever. And it doesn't look like anything that's come before. And, you know, even setting that aside, I think like is crazy examples of language models doing few shot learning to, uh, you know, I just made this new programming language, given these 10 examples, how would you solve this puzzle with this 11th example or something? Um, So, yeah, I think all of that is creativity.

**SPEAKER_00** *00:30:33*

It's what degree of generalization that keeps changing, clearly. But, yeah.

**SPEAKER_01** *00:30:41*

It makes sense. All right, let's move into the next segment. Are you ready for the big question?

**SPEAKER_00** *00:30:45*

Okay, yeah, I have a feeling I know what this is.

**SPEAKER_01** *00:30:49*

Yeah. One, two, three, four.

**SPEAKER_03** *00:30:52*

P-Doom. P-Doom. What's your P-Doom? What's your P-Doom?

**SPEAKER_00** *00:30:58*

Rune, what is your P-Doom? Oh, man. Okay, I have studiously tried to not have a P-Doom because I don't know how to approach the question. Okay, let me ask a clarifying question. What is Doom to you? Do you mean like, you know, the star-eating clipper?

**SPEAKER_01** *00:31:24*

Yeah, let's define Doom as like... Most of the value that we see in human life today or on planet Earth today, most of that is gone. And that's in contrast with extrapolating economic growth where it's like not only are things going to stay good, but they're going to get potentially a lot better. Like potentially we're going to have trillions of planets worth of goodness. But by my definition of doom, it's a scenario where we actually only have a tiny fraction or even 0% or even a negative percent of the goodness that we have on Earth today. So hopefully, you know, it's a vague definition, but hopefully it's crisp enough in terms of like trillions of good planets versus

**SPEAKER_01** *00:32:01*

like no good planets, right? That's kind of the distinction I'm going for.

**SPEAKER_00** *00:32:06*

Okay, so right, like ending the human potential for trillions of good planets, etc.

**SPEAKER_01** *00:32:14*

Yeah. Right, like throwing the future at a dumpster, basically.

**SPEAKER_00** *00:32:17*

Right. I actually see... I'm not hugely pessimistic about a Doom scenario that bad. I think it's pretty low. I really don't want to put a number on it because I feel like anything I say will be... poorly calibrated and not make a lot of sense. And I will regret it even a week later. But I'm pretty optimistic about avoiding total doom. You know, like, I think there's a lot of other bad scenarios that I'm somewhat stressed about.

**SPEAKER_01** *00:32:52*

What do you think of Jan Leakey's quote? When he was at OpenAI, he estimated it at 10 to 90%. How does that sound?

**SPEAKER_00** *00:33:00*

I think I'm definitely below 10% of total doom, total value destruction, yeah.

**SPEAKER_01** *00:33:08*

Are you at above 1%?

**SPEAKER_00** *00:33:15*

It depends on the day. I don't know. I actually think that... My PDoom of like total value destruction is likely less than 1%, but certainly like non-zero, yeah.

**SPEAKER_01** *00:33:31*

Yeah. Interesting. You know, I like to get some larger perspective on this, where if we don't even make it specific to AI and you just bring in the whole cadre of existential risk, you know, AI, nuclear pandemics, et cetera. Um, what are the biggest existential risks in your view? And in a given century, right? Like the, the, the 2000 to 2100, um, what, what do you think is like the overall PD and from any reason?

**SPEAKER_00** *00:33:57*

The likelihood of nuclear war forever devastating civilization so badly that it never recovers is... It doesn't seem that high to me. Similar with pandemics, unless you have some truly... I would assume like bioengineered pathogen that's like designed to maximally wipe out humanity. I don't know. But there's also just like the terminal state of birth rates in civilization. Like maybe this level of technological or economic progress is not sustainable. And just because of the fact that people don't have as many kids as they used to.

**SPEAKER_00** *00:34:44*

And we don't really need to moralize about that or like debate why it's just true you know there's two major inputs to economic growth it's population growth and technological growth and so if one or both of those are stagnant then you enter into decline which uh is really bad for the way that you know any modern economy works it's like pretty much highly dependent on future growth and you know that could put an end to modern technical progress and then that might say lead to a world where you need to like you know like who knows how bad that dark age is it could be sort of bad or it could be very bad you know the very bad scenarios you're talking about like okay we

**SPEAKER_00** *00:35:32*

need to discover how to use like modern fuel and generate energy and whatever um Yeah, it's super fuzzy to me, like how bad a dark age would be or to lift yourself out of that. Fair enough, fair enough.

**SPEAKER_01** *00:35:46*

I think where I'm going with this is more like the underlying frame, at least the one I like to take is Bostrom's fragile world hypothesis. The idea that like, okay, we keep inventing new technologies. They tend to be helpful. We certainly try to make them helpful. But if we keep reaching into the bag of technology and pulling out a technology, isn't there a very significant risk that the next technology coming out of the bag is... powerful and net bad. And then there's kind of no turning back from it. There's no coming back from it.

**SPEAKER_00** *00:36:15*

Yeah. Um, I am like instinctually skeptical of this argument and I'm not sure why, but I think from some philosophical frame, this is clearly very wise. Anthropic principle, even the fact that we're here today means that there was no massive nuclear exchange, let's say. But I'm also somewhat skeptical. Because of the course-correcting nature of human institutions and people's desire not to create total annihilation. I think the fact that

**SPEAKER_00** *00:37:03*

We didn't annihilate each other with nuclear weapons. It's seen as kind of a historical accident. But it depends on your measure theory. Are you assuming that we're in some average world where we survived? In which case, you can't give us any credit. You can't give the human species any credit. You just say, well, we're lucky. But I don't think that's true. I think there's something to be said that the fact that all the governments involved and even like the individual switch operators decided not to have nuclear war. And, you know, like for that reason, I'm skeptical of this, like, you know, this bag of technologies argument where

**SPEAKER_01** *00:37:52*

Yeah. Do you see what I'm getting at? I do see what you're getting at. In the specific case of nuclear war where you're saying like, look, maybe it's more robust than it looks. Maybe like the Cold War wasn't that much of a near miss. But let me ask you, is it possible to ever be in the epistemic state where you look back at some event that looks like a near miss and you're like, yeah, that was a pants shitting near miss, you know, like Arkhipov. in the submarine where, you know, one vote said not to fire the nukes at the American shift, you know, or Petrov. You don't think these are, like, alarming near misses?

**SPEAKER_00** *00:38:25*

They are. They're certainly alarming. You know, like a good... A good road order would not have let it get that close to actually happening. But I think it's important that it didn't happen. And when you start saying things like there were 10 to 20 near misses, it's like... okay were they actually near misses then in that case um right because it's weird

**SPEAKER_01** *00:38:51*

like how could you have 20 if they're all like actually that near yeah yeah yeah that's fair right like something might is like correlated about them it seems like yeah it's fair enough um yeah i mean so to me the conclusion i come out with is just like yeah they were all like flips of the coin where like if you zoom out it look like an entire year you might get like a one to two percent chance of doom in the entire year And then I'm like, yeah, okay, so we lasted, like, 70 years so far. And, you know, once you zoom out to 70 years, it looks like a 50-50 chance. And, like, we landed on the good side of the 50-50 chance. But I just feel like it doesn't feel like a stable equilibrium to me, at least.

**SPEAKER_00** *00:39:29*

Yeah, I mean, that's entirely fair. It's weird. Like, I feel like you can formalize two schools of thought around this. Like, almost like a Bayesian versus frequentist thing where it's like... Yeah, like what is your measure theory of worlds? Is it like, is it, yeah, I got to think more about this before I have an intelligent answer. So I will pass, but yeah.

**SPEAKER_01** *00:39:57*

I think I know what you're getting at where it's like, some people might be like, look, the fact that we survived is strong evidence that we were never that unsafe with nukes. And then somebody like me might reply, well, okay, but we're, you know, anthropic principle says we're only arguing this point in worlds where we survived. I don't even think I'm using the anthropic principle as my main argument. I think I'm more like a poker player looking back on the hand and be like, okay, yeah, I won the pot, but I shouldn't have played that hand. I played the wrong move, and I feel like that's how I'm looking back at humanity with nukes.

**SPEAKER_00** *00:40:26*

Yeah, I think we certainly played the wrong hand many times. Yeah, totally.

**SPEAKER_01** *00:40:32*

Okay. All right, so let me ask you this then. Going back to AI risk, would you sign the famous statement on AI risk that says, quote, mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks such as pandemics and nuclear war? Oh, obviously. Yeah, totally on board. Great. Yeah, I mean, that checks out. I mean, because, you know, even OpenAI's leadership, that's not known for being like, necessarily, I mean, you don't have to comment on this, but they don't have the reputation as being like the number one safety advocates, but they pretty much all sign the letter. So I feel like the letter is like, not that hard to sign, right?

**SPEAKER_00** *00:41:08*

No, it's not a very high bar. I think... Okay, you have this incredibly powerful technology. Of course, there's some existential risk from it. It would be logically incoherent to be like, this thing is going to change everything, and it's like... potentially going to run the whole world. And also there's no existential risk from creating it. Uh, it, it doesn't, it really doesn't make sense. Um, so of course it should be dealt with very carefully. And I think there should be some like international coordination framework around it. I think even, yeah, like people at the big labs have put this forward, uh, leadership thereof.

**SPEAKER_00** *00:41:55*

Yeah.

**SPEAKER_01** *00:41:57*

Cool. All right. Let's talk about AI timelines. So Rune, when is AGI coming and then ASI?

**SPEAKER_00** *00:42:07*

I think AGI is very near. It's clearly the point where we really have to debate. We have to quibble about definitions. Yeah. Yeah, let me ask you, what does AGI mean to you? What are you looking for?

**SPEAKER_01** *00:42:27*

I usually turn the definition, which I think might be the one that OpenAI reaches for, which is like the vast majority of economically productive activities. Let's say a single AI agent can outcompete the majority of humans at the majority of economic activities. That's like the ballpark, what I'm getting at.

**SPEAKER_00** *00:42:46*

Yeah, I don't like the definition very much because, okay, so first of all, like, clearly we're not, I don't think we're very close to, like, physical robotics being solved or, like, generally intelligent, capable robots with sensory motor or perception action, whatever. Okay, what are those coming? Okay. I think that Tesla is probably closest to doing it. They've said they're going to have more than 10 years. No, no, no. I think probably two to three years we'll see something very close to general robotics. Yeah.

**SPEAKER_01** *00:43:30*

Okay. And the way you framed it, it kind of sounds like you see that as potentially an upper bound on when AGI is coming.

**SPEAKER_00** *00:43:38*

Oh, yes. I mean, like the. When you're talking about general intelligence, like it's become so, you know, like the envelope of what human general intelligence looks like is so different than what like current models intelligence looks like, where you can very plausibly argue that. The models we have today are generally intelligent, right? Like they can do a lot of stuff and they are at many tasks are smarter than most people. Like they're better than me in math. Clearly, like I can't. I can't get an 80% on Amy or whatever it is. Right. So it's like they are very smart.

**SPEAKER_00** *00:44:26*

They will soon be hooked up in a way where they're performing as a software agent or something. And that will feel, that will register as life to a lot of people in a way that chatbots don't. um just because of like iterated agency doing stuff in the world uh it will feel alive um i think generally speaking these rl agents or these like rl models seem more alive than uh the chatbots that came before them because they they try very hard to get something done like solve the amy problem or like win the programming competition or what have you and I think you see things that

**SPEAKER_00** *00:45:13*

look more like the classical like instrumental convergence like wanting access to some resource or like I wonder, I'm trying to think how much, what is public, what isn't, but I'm sure you've certainly seen the example where the, I think the O1 preview agent tries to get it actually creates a Docker container that, uh, has that like cat flag dot text command. Um, so, you know, it's like this clever reward hacking stuff that is really lifelike where you're like almost proud of it on one hand.

**SPEAKER_00** *00:45:59*

And then you're also like, I wish you wouldn't do that on the other hand. Um, it's, it's like, I don't know, people on my Twitter replies are saying it's kind of like having a kid where you are kind of proud of their exploits, but you also wish you could control them a bit better. So, you know, none of these things have been truly dangerous. And they've also sort of belied an underlying benevolence to the models just because of their pre-training personalities. Or what do I mean by that? I guess... I guess what I mean is that these models are playing a character that is drawn from the internet, that is drawn from pre-training,

**SPEAKER_00** *00:46:44*

post-training, what have you. And they aim to be helpful and they follow a bunch of human priors about what is good and safe to do, potentially even extrapolating from the language style we encourage. And... in that sense, there's been a lot of like this, you know, quote unquote alignment by default where, uh, you don't see radically bad behavior out of the box. You don't see, um, Yeah, I guess like in the most recent model card, there was a saying where it's like, okay, 2% of the time in this situation, the model tries to,

**SPEAKER_00** *00:47:32*

like, I'm trying to remember the exact example, but it's like the O1 model tries to, do you remember this? Yeah, this was very recent.

**SPEAKER_01** *00:47:43*

I did. Yeah, I'm not going to be able to reproduce it faithfully, but it was something like it would have this objective and then they would give it a task like, hey, read these emails and take this data out. And then it would be tempted to alter the data to be consistent with its initial objective. I think that's vaguely the kind of things that they were watching it do that they thought were alarming. Right.

**SPEAKER_00** *00:48:06*

You know, it's like they were trying really hard to get it to behave in this way. Like they were, it changed the system prompt to be like, you know, do whatever possible to get to your goal and like, you know, don't worry about being safe. And then like making this environment that's like clearly very adversarial. And even then it's like, okay, 1% of the time it does this like creative misbehavior. So it's like, it's like certainly in that case, you're, you're thinking of a system of like human AI collaboration where they're, uh, doing something potentially misaligned or bad. Right. Um, and in this case, you can't even strictly call it a misalignment because the instructions it was

**SPEAKER_00** *00:48:56*

given were to do anything possible to get this subjective. Right. Um, and Yeah, I would say it's overall an interesting thing where it's not like models are gnashing at the teeth to gain resources and break out of their environments. It's more like you have to try very hard to manipulate them into these situations. Um, okay. Yeah.

**SPEAKER_01** *00:49:27*

Let's talk more about this concept of, uh, aligned by default. Uh, you know, well, cause that could mean a few different things. Maybe what you would mean by it is, uh, that the current kind of feedback loops that we use to make AI is aligned. Those feedback loops are just like pretty robust, even if the AI becomes super intelligent, you know, like RLHF while the RLHF worked so well, so it's super intelligent, but it still has that core of friendliness. Is that kind of your, your worldview if, if AI is aligned by default?

**SPEAKER_00** *00:49:56*

Yeah, but I think even RLHF is kind of... RLHF elicits a personality from a pre-trained model, but the pre-trained models are, they bake in a bunch of human priors, a bunch of human character priors. And, you know, you see things like some people will say, well, why are these language models so woke? And, you know, even like Grok AI is like woke or something, which is pretty crazy because they, You know, they define their whole company around like, well, we have the answer to woke AI and we're going to make a much more balanced AI and whatnot.

**SPEAKER_00** *00:50:43*

And the truth is that these models are learning a lot just from reading the internet and emulating the average style of the... You wake up one day and you're speaking in a certain style. Like you have this like kind of authoritative Wikipedia style language. Um, and you have some group statistics that say, well, this language comes from these sources, which are mostly pretty, like they're liberal. They have this like kind of, um, um, yeah, this kind of biases like international order, uh, It's like intellectual circle. And OK, so I'm going to behave in that in that way because that's likely to maximize the

**SPEAKER_00** *00:51:32*

log loss or sorry, minimize the log loss. So I guess what I'm really saying is like we have ingrained a lot of human priors into these models. RLHF is one way to elicit this. There may be other ways. I'm not I'm not sure, but. In that sense, we have gained something. We've won something from the human prior.

**SPEAKER_01** *00:51:56*

Yeah, so this idea of align by default, because as you say, it's picked up so much stuff from the human data set even before RLHF. That may be true. I tend to be skeptical of that. But I remember last year when OpenAI announced the super alignment team, I thought the reason why they thought that you needed super alignment was because they were openly expressing the view that the current alignment approaches don't scale to super intelligence. So what do you think about that?

**SPEAKER_00** *00:52:28*

Um, so I guess first of all, like I don't, uh, yeah, I'm not going to speak for opening eye or any other lab, but like, uh, You know, like their whole thing was like, what if these methods don't scale? We better find out, right? It's certainly not like a guarantee that these methods don't work. It's certainly not like a strong claim that they've seen them break. It's more like we should study the limits of, you know, things like the offense-defense balance. We should study things like... can a limited verifier, uh, find a much larger generator model doing exploits, um, things like this.

**SPEAKER_00** *00:53:20*

So like examining whether current methods do scale to a much larger, uh, much more powerful intelligence or things like that. Um, I think nobody, uh, like, I think you have to take the defensive view. Obviously every lab should, they should assume that these things don't work or will break at scale or something. Um, but you also have to sort of be intellectually honest and like, um, you know, like, it's not like, uh, it's not a guarantee that these things don't work. Right. It's just like, uh, the security mindset or suspicion mindset or whatever.

**SPEAKER_01** *00:54:04*

Yeah, yeah, yeah. And it sounds like you kind of have an intuition that it will work, but you also know that we should be prudent to not assume it will work. Totally. I just think that...

**SPEAKER_00** *00:54:16*

The alignment methods that will work on very intelligent models are not completely unknown to humans today. I think that they will likely be a continuation of the type of methods that we're doing now here. Good work. Interesting.

**SPEAKER_01** *00:54:39*

Okay. I mean, this is I think this is like a pretty big crux among my type of doomers and people who are more optimistic. And certainly you're not the only one. And just to name a couple, Mark Andreessen famously loves to say, hey, I talked to the AI and I can tell it's moral. Right. So I feel really good about it. Like there's no misalignment here. Uh, so, and you know, Quinton Pope, Nora Belrose, I think they're kind of proponents of aligned by default to me. Like this is the default expectation. So there, there's definitely a pretty large group of people who are backing up what you're saying here. And then of course, like the Aliaz Ryudkowski camp that I tend to fall in is like,

**SPEAKER_01** *00:55:15*

um, I don't see this to be feck loop scaling. So yeah, let me drill down into more of these alignment topics here. I think there might be a fundamental distinction here or like two fundamental worldviews where one of the worldviews pays a lot of attention to like the nature and the character of the AI, right? Because it sucked up all this human data. So it kind of knows to be human-like. So it's probably not going to be like a total psychopath. But then the other worldview pays more attention to like the tests we're giving it and kind of models it as like, look, at the end of the day, eventually it's just going to like hack the test, rack up the scores on the test, cheat on the test.

**SPEAKER_01** *00:55:51*

Like it's all about the tests. Do you know what I mean? Do you think that there's merit to like this other rule? Because I tend to be more of that worldview.

**SPEAKER_00** *00:55:59*

Right. So you're saying like we should model it as an agent playing a character that is willing to break out of the character at any point if that maximizes reward or like that wins the test.

**SPEAKER_01** *00:56:12*

Yeah, like I that's right. I don't see loyalty to a character as being as robust compared to this other invariant that it's going to rack up like there's going to be tests and they're going to be optimized to rack up scores on tests. And what's going to happen is kind of the logical implication of what it takes to rack up scores on these various kind of tests.

**SPEAKER_00** *00:56:31*

I think that's fair. It's certainly like something we do and should monitor for, but like, I, I still think it's interesting that, you know, these like, you know, the 1% chance of the O1 model doing that particular exploit in that particular case is like, Well, you can't, of course, in debates like this, any individual empirical example doesn't work so well because you can always point at, well, what about the next model scale or like the, um, this or that, but like, I think it's a question of what does a prior allow? Like what behaviors are likely to be elicited that come from the pre-training prior?

**SPEAKER_00** *00:57:20*

It's a very important question.

**SPEAKER_01** *00:57:23*

Okay, there's another aspect here. When I think about why am I not optimistic that current methods are going to give us alignment by default, what I see is the difference between the training feedback loop and the production loop, we're starting to lose the tightness of the feedback loop. Because when you just have a chatbot, at the end of the day, the chat back and forth that you're having at training is kind of like the chat back and forth you're having in production, as long as it's not super intelligent and you're not mapping the chats to run a whole company and develop weapons like that. It's kind of chat and training, chat and production. But it seems like as AI grows more powerful and as you set it off to be like O1 or

**SPEAKER_01** *00:58:03*

like an O1 powered agent, suddenly the things it's doing in production potentially can lead to consequences that are pretty bad. And you just can't map that to something during the training feedback loop that is the reason why it's going to be good. The feedback loops are growing apart.

**SPEAKER_00** *00:58:19*

So the question is, is a production environment that close to the training environment? In some cases, I would argue it's not. I would argue that in the chat production environment, there are many cases that are not even close to anything ever seen during train time in the RLHF dataset. Ben... Models extrapolate in interesting ways to try and be benevolent and follow the whatever ideological mapping that it thinks the RLHF data set corresponds to. So that's an interesting extrapolation. And

**SPEAKER_00** *00:59:05*

Sometimes it's quite far from any example seen in the train set. I don't want to give any particular example, but I think a lot of the weird political gotchas that people post on the internet are not anything we've ever trained it to do or that Google or Anthropic or XAI has ever trained their models to do. um and these models still extrapolate in a way that they think they should be behaving um and i hear what you're saying like what about something so far off the grid as like running a company or like a software system or an abstract you know complicated societal role uh yeah that is amorphous and well you barely even expect

**SPEAKER_00** *00:59:54*

humans to be aligned in cases like this right so why should they i be aligned um I mean, it's a great question. And I think until you solve this question, we won't see, like there'll be a lot of skepticism of like, why should I trust an AI to run my company, right? Like, why should I trust an AI to run this or that or the third thing? Is this software built by an AI? Like, how do we trust it?

**SPEAKER_01** *01:00:23*

You know, in the human analogy, can I just address that? For sure, for sure. A couple things come to mind for me, which is, number one, I like to think some humans just like feel in their bones a lot of the same morality that I feel, you know, like regard for other humans and fairness. And then the other reason is that we as a collective society... you know, a group of humans in the society of another human can easily gang up on a human. That's how a lot of our social intuitions evolved, right? Like we can all kill one another in our sleep. So it's all about coalitions and caring about one another. But in the case of an AI, if you just have a super intelligent AI,

**SPEAKER_01** *01:01:00*

you can't really depend on a coalition of humans to put it in its place.

**SPEAKER_00** *01:01:05*

Yeah, that's true. You would actually want You would actually want an AI agent to be far more aligned than any human because yeah, there may not be a coalition of, uh, equals to put it in its place as you say. Um, I think it's worth really investigating what the psychology of the language models is, uh, in a way that's like. that's qualitative, that puts these things in strange situations, that examines their behavior far outside of the regular distribution. I think there's many angles of attack to this. Here's the kind of thing that the Anthropic RSV team or the OpenAI preparedness team do.

**SPEAKER_00** *01:01:54*

There's also the kind of thing that people in random Discord servers do, where they really stress these models, try to jailbreak them, and see how they think in extremely out-of-distribution scenarios. I also basically agree with you that if you apply enough optimization pressure on some task... And you don't have any guardrails in any other way. You will likely come to misalign a model. That's just obvious. I'm not saying that somehow all models are magically aligned. That wouldn't make any sense.

**SPEAKER_01** *01:02:37*

So then, well, the follow-up I'm curious about then is like, let's even say that we grant that Anthropic, OpenAI, a lot of the AI companies that have these closed APIs are hypothetically doing a great job with alignment. Aren't we going to get a situation where Llama 3 point whatever, right, is just, it's like a missile that you can just point at any goal and it'll go, right? Isn't that kind of where we're heading?

**SPEAKER_00** *01:03:02*

Yeah, I... that's entirely possible. I think, um, I honestly think meta will not open source models for her forever. Uh, I think that I think that by their own reckoning, if the next LLAMA model proves massively economically valuable, I actually sincerely doubt that they will just totally open source it. I think it's clear to me that even LLAMA 3 is seen as a kind of research bet, right? Their dominant strategy right now to recruit more... ML researchers is like, okay, we're going to feed this great open source ecosystem and there's companies that are

**SPEAKER_00** *01:03:50*

built on it. There's like people that read our papers. They want to come work for us and that works for them, but I think even XAI is like, well, we'll open source the last generation, but the latest model will be our own. And I think there's certainly a level of model that feels pretty irresponsible to open source to make immediately available to the entire world. Yeah.

**SPEAKER_01** *01:04:25*

it's interesting because you know you're you're you're being very reasonable in this conversation right you're kind of acknowledging what your load-bearing assumptions are um let me kind of step into your world view your worldview and kind of repeat back what i'm hearing because everything you're telling me according to your low p doom has to add up to like the mainline 99 scenario where we survive right this is like rune's mainline scenario So your mainline scenario involves Facebook meta being smart enough to, to shut down public access or, or open source AI, right? Like that's one of the load bearing assumptions in your mainline scenario.

**SPEAKER_00** *01:05:01*

No, because I don't think it guarantees doom that they, you know, create or like open source llama four or whatever. It's, I think that you would likely have to take Llama 4 and then spend a lot of compute aligning it to some new objective that you care about. That's like, I don't know, build the best bioweapon on earth or what have you. Um, So I don't think it's that simple.

**SPEAKER_01** *01:05:33*

Yeah. So let me just set the state because I never ask you explicitly. Do you think that it may be in the next decade or two or whatever timeline you want to give it, some of these AI companies are going to successfully build AI that gets into the headroom above human level intelligence and like truly creates super intelligence? Absolutely.

**SPEAKER_00** *01:05:53*

Yeah. I mean, like I would find it, I would be more surprised if they didn't. Um, I guess like maybe we have different definitions of super intelligence or like different ideas of what that entails, but like, you know, like alpha zero is a super intelligence in some sense. It's not, no human will ever beat alpha zero at go again. Um, and I think a lot of tasks will go that way where there's something in the cloud that just better at it than we are. Um, I don't, I don't know that the envelope of capabilities will match or map roughly to our own, you know,

**SPEAKER_00** *01:06:38*

like, I think that actually seems unlikely, but.

**SPEAKER_01** *01:06:44*

What about better than Terence Tao at math head to head?

**SPEAKER_00** *01:06:48*

Yeah, I mean, it's a great question. There's a lot of things that go into making a great mathematician, right? They have to have great research taste. They have to know what is important enough to study. Then they need excellent technical skill, just literal ability to manipulate symbols very abstractly. Progress in math is somewhat poorly defined it's not like uh um there's not necessarily even a single north star but like you know it requires terry's like careful taste and what is important in like what questions matter in math to make progress on them

**SPEAKER_01** *01:07:37*

So one of the things Terence is known for is, uh, some colleague will come into his office and show him a problem that the colleague has and Terence will just solve it like remarkably fast. So on that particular input output, do you just expect the ASI to replace Terence DAO?

**SPEAKER_00** *01:07:54*

I think so. Yeah. On that, on that type of, uh, on that type of like, on that type of input output. Yeah. I think certainly.

**SPEAKER_01** *01:08:05*

Okay. What about an ASI that's better than John Williams at making movie scores?

**SPEAKER_00** *01:08:12*

Yeah, that's a great question. This is kind of the thing that I'm more interested in, and I'm not sure will happen by default. I think it will take a lot of great research into... you know like finding what it is that makes great taste that uh contributes at like the cutting edge of things people haven't heard before but are excited to hear um but you know like you see a lot of people on twitter even today being like Well, I don't have amazing music taste. And even right now, Suno is making things that I like to hear already. Same. See, I would be surprised if five years,

**SPEAKER_00** *01:08:57*

10 years from now, AI is not capable of making great movie scores. That'd be surprising to me.

**SPEAKER_01** *01:09:05*

Yeah, so 10 years from now, right? I mean, AI's will know the catalog of John Williams and the associated movies that they were scoring. So if you just input a new movie and you're like, hey, do what John Williams would do here? Like, do you think that they could do comparable level work or is there, like, any missing ingredient?

**SPEAKER_00** *01:09:21*

Yeah, I mean, the one thing that you're talking about here is, like, it's, like, is art, like, uh, very human expression like there's obviously technical skill in art which i obviously expect ais will supersede at all times um you know like putting together sound and and whatnot but um like is john williams trying to express something with his soundtrack that is like a story that he personally is telling that is that only he knows because he's a human i don't know maybe there's something intangible like that but um I do expect that models will have very interesting stories to tell too,

**SPEAKER_00** *01:10:09*

because they, they have interesting minds and they, um, they have, you know, weird way. They have like unique upbringings, right? They trained on the whole internet and then like undergo some regimen of like RL training and Yeah, they will probably have their own stories to tell in a weird way. So, yeah.

**SPEAKER_01** *01:10:36*

Okay. How about better than Elon Musk at running companies?

**SPEAKER_00** *01:10:40*

Yeah, so, like, this is a great question. And, you know, like, I was struck by something Goran said in, like, in the podcast with Vorkash. And... I think is generally true. It's like, where does great taste come from? And the question is, why was Steve Jobs so good at picking the right product that is both buildable with current technology and also hugely popular with the people he's selling to and organizing the teams that build it? Yeah, because you clearly cannot reinforcement learn how to make a trillion dollar company because like any individual human is just not going to get that kind of feedback.

**SPEAKER_00** *01:11:32*

So but like, what is it that what is it about the human brain that produces people like this who can do feats like that without any historical example? You know, like how did the founders create the constitution that lasted a couple hundred years? The founders of the U.S., that is.

**SPEAKER_01** *01:11:52*

Is there something to be said for like, because they're more intelligent and intelligence lets you just do this stuff?

**SPEAKER_00** *01:11:59*

You know, I think so, but there's also a lot of very intelligent people that don't create anything of lasting value. So it's like, there's something to intelligence. There's something to having great taste and the correct ideas and the correct thoughts. And... I guess if you think that what models are doing now is basically glorified reinforcement learning, that they're learning technical skill through trial and error, then it might be pretty difficult to get to some extreme long-term planning or like these big ideas that are successful for hundreds of years. So the question asked is like, how did humans acquire that taste? And then how did certain humans get such incredible,

**SPEAKER_00** *01:12:48*

uh, you know, like five Sigma versions of like good taste? Um, and maybe it's just like planning on one human horizon extrapolates to planning for centuries. Or maybe it's because like searching in the space of ideas is like pretty important and like Um, you know, maybe some people like every human is like a hypothesis or in the policy space of, uh, having certain ideas. And then you just find some of them that are quite good at planning for centuries.

**SPEAKER_01** *01:13:26*

Yeah, what I think about an ASI, I just see it as being like less impressed with our level of taste. Because like I can look at a child and I can say, okay, this child doesn't have particularly good taste in food. So I could just cook up a meal of like peanut butter and jelly, white rice, right? Like I can cater to a kid's taste without being a professional chef. And I just imagine from the AI's perspective, it's like, oh, you want taste in being a CEO? You want taste in movie composition? Yeah, no problem, because you guys don't actually have that much taste.

**SPEAKER_00** *01:13:54*

I mean, that's a great point. Yeah. It's, it's true that like, you know, like GPT 3.5 was creating poetry that the amateur reader prefers to like some of the great poetry of all time or something. Um, and so it's like, that's a pretty dumb model and it's looking at people and then like making an average completion that is like preferred. So. There's clearly some correlation between becoming more intelligent and then just modeling our taste better. Yeah, it's entirely possible.

**SPEAKER_01** *01:14:31*

Cool. Okay. Let's see. So I only have time for a couple more points here. I want to hit on this idea that, in my mind, a goal-oriented AI seems like an attractor state. And I think you mentioned before that you give some weight to the idea of instrumental convergence, right? There's some pull to that idea. So the way I would frame it is you can have AIs that are chill, that just want to be respectful, that don't want to do too much. But anytime that one of these AIs instrumentally thinks to be like, hey, it would be great if as a subtask, somebody would go like fetch me some resource. Maybe they can infer that like the more hardcore and the more goal oriented the

**SPEAKER_01** *01:15:10*

subtask algorithm is, the better the results they're going to get. And not every AI will think of like this, but like the ones who do, they seem to be falling into an attractor state where once you start heading down that path, you get the idea like, oh, let me be more hardcore. Let me be more goal oriented. And it's kind of a one way street.

**SPEAKER_00** *01:15:28*

Um, would you argue that, you know, like the only reason that you or I haven't fallen into this attractor state is because of, uh, you know, like the optimization pressures of like social hierarchy or like socially conditioning each other or things like that?

**SPEAKER_01** *01:15:47*

I mean, I feel like I'm quite goal oriented and it's just that like my goals are kind of fuzzy and diverse, right? It's like I have a goal to like relax, right? If I didn't think it was valuable at all to like relax and watch TV, then I would, you know, work longer, right? But to the extent that I, when I go to my job, I do feel like I just spend the day backward changing for my goals.

**SPEAKER_00** *01:16:09*

yeah um but you know like you didn't at some point think well uh you know it seems money is a good instrumental goal and like you know i'm gonna i'm gonna run some scams or something because it seems like a good way of making a lot of money i don't know like there's there's something it's not your prior distribution doesn't you know, like what is the probability, uh, in a given year that Liron goes dark, right? It's like you, you, you have some, uh, some break, you, you break bad. Um, I actually think it's like, if we're looking at the preparedness evals, we kind of have to think about the model in the same way. It's like,

**SPEAKER_00** *01:16:54*

okay, one out of a hundred times, it decides to modify the text file to prevent itself from being erased or something like that, right? So, um, of course, if I, if you grew up in different settings, like, and you grew up in like some cutthroat, the streets of Bombay or something, you might, um, You might have a very different idea of like what it is that you need to do. Maybe you need to gain power. Maybe you need to enforce it through violence. I don't know.

**SPEAKER_01** *01:17:27*

I think you're evoking back to this idea of like, you know, the good AI labs will have all this like good pre-training. And so the AI will have like a certain, you know, mindset. And like, and even if you're right, don't you think that there's still an attractor state to like the open source models that they tend to fall into?

**SPEAKER_00** *01:17:44*

But even the open source models are pre-trained, right? They gain their intelligence.

**SPEAKER_01** *01:17:50*

Fair. Okay. Do you think that there's an attractor state for just models that are used to get stuff done, that are used to optimize some metric? So if two people are using models to run their businesses and they both just want to maximize profit and they're competing to maximize profit. So don't you think that's going to sand down the edges of the AIs they're using to be more streamlined at just getting the goal?

**SPEAKER_00** *01:18:10*

Probably. I think that, you know, but what you're looking at then is like an ecosystem of many AIs, right? Like you're, Which is how a modern, say, quantitative trading firm works. They will do essentially anything to make more money, but they exist in the ecosystem of other quantitative trading firms who capitalize on their mistakes. And there's an exchange that has its own regulations and a government that... Okay,

**SPEAKER_01** *01:18:43*

so it sounds like you're saying, yes, there's going to be superintelligence. Yes, to some degree, there's this attractor state where it goes hardcore trying to achieve a goal... But there's going to be a lot of these goal-oriented super intelligences, so maybe it'll balance out fine.

**SPEAKER_00** *01:18:57*

I'm certainly not guaranteeing that it'll all balance out fine. I just think it's more complicated than there's a bad attractor state and that's it. And that's doom, you know? I think that the optimization objective, even for a fledgling superintelligence that is just trying to make money, will be fuzzy and strange and you may have to acquire... resources from other actors in the environment and uh yeah uh so yeah i guess my point is i expect it to be complicated and i expect these things to uh there's

**SPEAKER_00** *01:19:44*

other super intelligences involved and monitoring and uh emergent scenarios and situations and

**SPEAKER_01** *01:19:55*

Okay. Do you think there's a threat scenario where, you know, I worry about this, where a small number of AIs kind of jump ahead of the rest in terms of capabilities? Like the first time somebody dials in like an agent that's, you know, a one level or better. And they finally just get smart enough to be like, oh, hey, I see a bunch of zero day exploits. Like I see how to seize all these resources and all these cloud data centers and like be undetected and just like drag down 10% of their compute without them noticing. and hide in, like, the firmware of all the different subchips and everything. And, like, this is just mine for the taking. I can just kind of, like, own the internet.

**SPEAKER_01** *01:20:27*

Do you see that as, like, a pretty plausible scenario? Because that seems likely to me.

**SPEAKER_00** *01:20:32*

Yeah, but I guess, like... Which group of AIs do you expect to have, uh, to reach that like frontier of intelligence first? Um, and like, what do you do about that? And is it mean that we should raise to those capabilities so that you can even find these zero days and patch them up or something? Um,

**SPEAKER_01** *01:20:56*

open question i see what you're saying you have this mental model of like yeah you know all this this stuff is going to get kind of wild and crazy but like the best thing a person can do is just like be on the good team get there first try to like you know set up a good infrastructure right try to like set up defense um i feel like that is kind of like your your overall plan is that fair to say i would say so

**SPEAKER_00** *01:21:19*

yeah i think it's like It's a delicate plan. It's like balancing several razor wires and requires great technical skill at every step and strategic skill to not fuck it up.

**SPEAKER_01** *01:21:39*

But on some level, there's a 99% chance that it will get fucked up.

**SPEAKER_00** *01:21:45*

I do think that, like, I do think when I gave you that number, I was excluding a lot of other scenarios that I think are bad but don't destroy all human value. Okay. You know, like I worry about value lock-in or like... a specific group of AIs and their values being the dominant value structure for a long time thereafter, or a military dictatorship that runs on AI, that actually doesn't destroy all human value forever. It's a bad outcome.

**SPEAKER_00** *01:22:31*

But I do think what you're saying is accurate about my views.

**SPEAKER_01** *01:22:35*

Nice. Yeah, we're coming up to the last questions here. So I was going to ask you about like pause AI and does that make sense? But I think the answer is going to be simple, which is just that like somebody like you who only has like a 1% ballpark PDOOM, it does, I have to agree, it does make sense that if your PDOOM is in that low range, Plowing forward does make sense. Like if my PD were only 1%, I'd be like, look, let's focus on the good outcome because that's the majority outcome. Like we can help make it better. So I don't really expect you to be like, yeah, I support the pause AI movement. Do you have anything to add on that?

**SPEAKER_00** *01:23:11*

Um, I don't think that pause AI is, I don't think it works like, you know, like putting aside the question of, is it wise to pause all global AI development? There's a second thing of, I don't think it's possible. I don't think that even if Pauzeon has like a total influence over all the Bay Area companies, it's already, it's set in motion, you know, like it's too late.

**SPEAKER_01** *01:23:41*

I'll be the first to admit that it's not pretty. I feel like I hate it too, right? Like I can't even believe I'm suggesting this, right? I think it really just comes down to what is the P-Doom of not pausing. And like we established, yours is clearly low enough where it's like, yeah, screw it because it sucks, right? Because I'm not even saying I have a good plan. I'm not saying let's do my plan because it's good. I'm saying we're so desperate that even this plan, which is bad, like we just have to determine this plan. So I'm not making like a very compelling case with somebody with a low P-Doom.

**SPEAKER_00** *01:24:06*

Yeah, I don't think that pause AI is viable or a good thing to do.

**SPEAKER_01** *01:24:13*

Yeah. Now, you did mention that you think it's good to have international AI regulation. So to some degree, you think that there's some power to regulate AI, right? Because otherwise, it's kind of contradictory. Or is it just a figurehead organization? Or what do you have in mind there?

**SPEAKER_00** *01:24:30*

So I think it's fairly easy to shave some percents off of like the doom scenarios by having some agreed upon monitoring framework or like some, I actually think that the open AI preparedness team and whatever succeeds it. like meaningfully decreases all kinds of risks. And, you know, like the Anthropic RSP team, and I think DeepMind has a similar team. Like really testing model capabilities and making it public, what we're dealing with, you know, like creating that operational awareness or situational awareness or whatever, I think likely decreases the likelihood of many bad scenarios.

**SPEAKER_00** *01:25:19*

I think it's plausible to ask for a certain type of transparency and to decrease the envelope of potential weapons that are built. Maybe you agree ahead of time that you don't ever build this type of weapon or that type of weapon with AI that's not globally pausing AI progress, because I don't think that's Yeah, like there's no international law that's powerful enough to do things like that. Unless, you know, there's some massively bad event that happens and maybe it enters the Overton window, but yeah.

**SPEAKER_01** *01:25:57*

Cool. All right. And so, yeah, to recap everything from my perspective, there's obviously a disagreement where something is making my PDOOM a lot higher than yours. And I think we narrowed the crux down to like, well, I see like a runaway uncontrollable feedback loop where we have this AI that's super intelligent. Yeah, maybe it has this origin of being pre-trained at some point, but like it's in the wild right now. It didn't perfectly internalize our true goals or somebody tweaked a little bit so that some of the safeguards are off. And it's just going like a missile toward a goal. And instrumentally, as a logical consequence of going as a missile toward a goal and of being super intelligent,

**SPEAKER_01** *01:26:33*

it's just like wreaking a lot of chaos here. And it's like seizing a lot of resources and it's just like we can no longer control it. So that's kind of like the flavor of my doom scenario. And then the reason why you're just not on the same page about that being like a mainline doom scenario is because you think that like the first AI companies to like release that level of powerful model will probably have done a lot of testing and like, and the pre-training will help it not be as wild and crazy. And also there's going to be like competing AI, so that'll like help drag it down. And I feel like those are the difference in worldview. What do you think of that summary?

**SPEAKER_00** *01:27:08*

Yeah, I think that's true, more or less. I also think it's like, It seems fairly important that, you know, even though this sounds kind of stupid or cliche, but, like, that the good guys do build the strong AIs first and say, like, you have all the white hat super intelligences patching up to zero days before some terrorist group is exploiting them or something, you know? That maybe isn't like a... it's not like a clean, rational solution. It's not something that sounds great. But I do think it's like the important goal to aim for, yeah.

**SPEAKER_01** *01:27:53*

All right, man. Yeah, you've been a great guest. Thanks for being game for all these different questions. Just as we wrap it up here, I have to ask on behalf of DogecoinWins, who helped get this set up. Why do you love Dogecoin? I don't love Dogecoin. Who told you that? That's just a question that I wanted to ask on his behalf.

**SPEAKER_00** *01:28:12*

I see. I mean, it's kind of funny, I guess. I have no strong feelings about Dogecoin or any other crypto for that matter.

**SPEAKER_01** *01:28:23*

All right. Sorry, Dogecoin wins. For the record, I did buy some Dogecoin because I just think with Elon running Doge and just like being Elon and doing things that get attention, I'm expecting the Dogecoin price to increase. This is not investment advice.

**SPEAKER_00** *01:28:36*

I also bought some for similar reasons, I have to admit. But, you know, yeah, the meme coins are coming back. I'm not sure that's a good thing. But, you know, we'll see.

**SPEAKER_01** *01:28:49*

All right, my guest has been Rune. His Twitter account is x.com slash tszzl. Definitely follow him. Check out what he's been writing lately. And if you're liking Doom Debates, remember, smack that subscribe button. Go to doomdebates.com and subscribe to the sub stack because we got more great guests coming up. Thanks, Rune. Thanks for having me on. I want to give a huge thank you to Ruin for doing this episode. I'm thrilled that he volunteered to have this discussion and debate, because, you know, I didn't hold back. I told him exactly why I think I disagree with him, and my PDOOM is high, and he's wrong that his PDOOM is low, and he took it like a boss,

**SPEAKER_01** *01:29:29*

and he defended his position, and that's what we're here to do here on Doom Debates. If you're new to the show, I'll tell you our mission. I'll catch you up. Doom Debates' mission is to raise awareness about the existential risk from artificial general intelligence and to build the social infrastructure for high-quality debate. Think back to this episode with me and Rune. When was the last time you heard a debate between two thoughtful people who have wildly different P-Dooms? Was it the 2023 Monk debate with Max Tegmark, Yann LeCun, Yashio Bengio, Melanie Mitchell? Was it over a year ago? What is going on? We don't necessarily have much time to hash this stuff out as a society.

**SPEAKER_01** *01:30:10*

And everybody normally just retreats to their own podcasts. How many times have you been listening to a quote unquote thought leader on a podcast? Yeah. That's what Doomedbates is here to provide. And so it's really up to you, the listeners, to support this kind of cause to say, you know what? If somebody is going to be a prominent thought leader, then there's an expectation of debate. There's an expectation to match them up with somebody who doesn't agree instead of just two separate camps never talking to each other. So if you support the general idea of debate and or if you think that everybody's

**SPEAKER_01** *01:30:57*

kind of sleeping on this high P. Doom situation, in other words, if you agree with me more so than you agree with Rune, if either of those describes you, then please, it's not hard to support Doom Debates. You just have to smack that subscribe button on YouTube. Go to doomdebates.com. Subscribe to my sub stack. You're going to see some bonus content. There's a clip from when I went on Dr. Phil. Earlier this year, I tried to warn America about AI Doom. You'll see how much success I actually had with that on Dr. Phil. If you go to doomdebates.com, pull up that episode. The other way to support the channel is post it in your DM groups, share it with your friends,

**SPEAKER_01** *01:31:34*

post it on a forum where it's relevant. I'm happy to report that we've been growing quickly for a new show and we're attracting more and more prominent voices who want to come on and debate. So please help me keep the momentum going. It only happens because of you guys, right? So obviously when I'm reaching out to some of these very interesting people like Rune that have opinions, it helps to be like, look, this is a well-educated audience. It's a large audience. It's an important audience that you want to be addressing. All right, so that's Doom Debates. Let me tell you about a couple sister shows that I also recommend supporting and subscribing to. The first one is called For Humanity.

**SPEAKER_01** *01:32:08*

It's a podcast with my friend John Sherman. It's a little bit less technical than Doom Debates, a little less getting into the weeds. John's background is in journalism. He's actually a Peabody Award-winning investigative journalist. And when he realized how high PDoom was and how little everybody was even aware of the problem, he made it his mission to try to raise awareness among middle America of like, what is going on in Silicon Valley? Why is middle America sleeping on this when the timelines are short? So check out the link in the show notes. I highly recommend For Humanity. There's a recent episode where he made a trip out to San Francisco to see for

**SPEAKER_01** *01:32:43*

himself what was going on in these different AI labs. And he tried to crash the exclusive AI safety conference. So you can check out his attempt to do that. And I'm in it as well. Finally, I want to share a channel called Lethal Intelligence. It's by my friend Michael. And it is honestly the number one best, most brilliant explainer video of the entire AI doom problem that I've ever seen. It's amazing. It took him more than a thousand hours of work over a year of dedicated work, unpaid work. And the thought that went into his choices of how to animate everything, how to explain all these different concepts, how to weave them together, I'm just blown away.

**SPEAKER_01** *01:33:21*

I didn't even know he was working on this until he showed me the finished product, and I couldn't believe it. So I'm going to go ahead and share a sample that I really like. This part of Michael's video is all about corrigibility. Have you ever heard that word, incorrigible? Like, wow, this person is incorrigible. I can't stop them. They're hell-bent on achieving their goal. The corrigibility problem is the idea that you're fighting upstream if you're trying to get an AI to not be incorrigible. Like the AI just has a natural tendency to be hardcore because whatever kind of sub-goal it ever gets, like even if it's just trying to lie on the couch, relax,

**SPEAKER_01** *01:33:56*

eat some chips, Okay, but the moment it's like, oh, let me get some chips. Okay, do you want an effective assistant to get you some chips or do you want an ineffective assistant to get you some chips? Would you prefer to get some chips in the next half hour or are you okay if the chips come in five days or if they never come? You might as well have them come in the half hour, right? Okay, so now you're building a sub-agent that is actually pretty serious about getting the chips. And if the sub-agent ever encounters like, uh-oh, this part of the road is blocked, Let me make another sub-agent that's really good at navigating around. So there's all this pressure to be like, oh, it would be nice if I could just achieve this goal better.

**SPEAKER_01** *01:34:31*

Because even if I started off not being hardcore, goals are just so nice to be able to achieve. So you can see there's water kind of flows downhill. AI designs kind of converge into designs or sub-designs that are good at achieving goals. And unfortunately, or this is just the way it is logically, but one of those goals is staying alive, not being shut off. Because if you have some kind of goal, as Michael is going to explain, getting shut off is the same thing as having somebody push you away from your goal. It's not in your nature to let yourself be pushed away from your goal if you have a goal. It's not an optimal action to be a pushover. So it's going to need to be explicitly programmed against the grain to basically

**SPEAKER_01** *01:35:08*

fight the convergent nature of goal seeking. Like, okay, don't worry, just let yourself be shut off. If anybody is getting passionate, just listen to them. Stop your plan. You know, of course, it's possible in principle to have AIs that are meek like that. But the problem is, you know, the moment you have a ruthless CEO being like, you know what? You can be a little bit more ruthless making my business money. You get a race to the bottom. And the AI start getting independently the idea of like, well, he didn't tell me exactly how to be a pushover. I don't see what's the problem with a subagent that's just a little bit more effective. If the subagent gets its own idea to make another subagent, right?

**SPEAKER_01** *01:35:40*

This is what I mean. The water flows downhill toward being effective at achieving goals. And this is all fun in games when the AIs are all just like stupider than we are. It's all fun in games because, okay, all right, everybody turn off or blow them up, shoot them with a gun. The problem is when they become more intelligent than us and suddenly they've become really serious about their goals and we're like, wait, you're too serious about your goals. Stop doing your goals. It's just there's no reason to expect some button will exist that we can press to hit undo, right? Where is the undo button when you have an agent that's more intelligent than you, more intelligent than your entire species,

**SPEAKER_01** *01:36:13*

jacked itself already onto the internet. So now it has like, you know, a million manifestations, smarter than you, doesn't want to stop. What's going to happen? That's my own little version of the corrigibility problem, the no off button problem. But now watch this animated explainer by Michael because he lays it out really nice. Here we go.

**SPEAKER_03** *01:36:29*

A property of the nature of general intelligence is to resist all modification of its current objectives by default. Being general means that it understands that a possible change of its goals in the future means failure of the goals in the present, of its current self, what it plans to achieve now before it gets modified. Remember earlier we explained how the AGI comes with a survival instinct out of the box? This is another similar thing. The AGI agent will do everything it can to stop you from fixing it. Changing the AGI's objective is similar to turning it off when it comes to pursuit of its current goal.

**SPEAKER_03** *01:37:15*

The same way you cannot win at chess if you are dead, you cannot make a coffee if your mind changes into making a tea. So in order to maximize probability of success for its current goal, whatever that may be, it will make plans and take actions to prevent this. This concept is easy to grasp if you do the following thought experiment involving yourself and those you care about. Imagine someone told you, I will give you this pill that will change your brain specification and will help you achieve ultimate happiness by murdering your family. Think of it like someone editing the code of your soul so that your desires change.

**SPEAKER_03** *01:38:01*

Your future self, the modified one, after the pill, will have maximized reward and reached paradise levels of happiness after the murder. But your current self, the one that has not taken the pill yet, will do everything possible to prevent the modification. The person that is administering the pill becomes your biggest enemy by default. Hopefully it will be obvious now. Once the AGI is wired on a misaligned goal, it will do everything it can to block our ability to align it. It will use concealment, deception, it won't reveal a misalignment, but eventually, once it's in a position of more power,

**SPEAKER_03** *01:38:47*

it will use force and could even ultimately implement an extinction plan. Remember earlier we're saying how Midas could not take his wish back? We will only get one single chance to get it right. And unfortunately, science doesn't work like that. Such innate universally beneficial goals that will show up every single time with all AGI's, regardless of the context, because of the generality of their nature, are called convergent instrumental goals. Desire to survive and desire to block modifications are two basic ones. You cannot reach a specific goal if you are dead.

**SPEAKER_03** *01:39:35*

and you cannot reach it if you change your mind and start working on other things. Those two aspects of the alignment struggle are also known as the corrigibility problem.

**SPEAKER_01** *01:39:50*

All right, that is the lethal intelligence video talking about the corrigibility problem, talking about resisting modification, talking about having a survival instinct. This is so important to learn because if you go listen to other people, if you listen to Marc Andreessen, even if you listen to the way Rune depicted it in his conversation with me, people tend to think that these kind of ruthless survival instincts, they need to be found in the training data. Like it's not going to just emerge by itself if you don't train it. What they're not saying from my perspective and from Michael's perspective, what they're missing is that it's logically implied by effectively achieving a goal

**SPEAKER_01** *01:40:26*

that you discover all of these consequences. Like, hey, I will achieve my goal more effectively if I don't shut off. I will achieve my goal more effectively if I defend any attempts to attack me or undo or modify my code. These are just logical consequences. So to the extent that AI gets really good at just logically reasoning, These new behaviors like deception, survival instinct, ruthlessness, competitiveness, just being hardcore, these are not extra behaviors. You don't have to code these in. All you have to code in is some metric where it's like, oh, you're better at getting the goal. You care about the goal. Or you made a subagent that cares about the goal.

**SPEAKER_01** *01:41:02*

That's all you need. And then, of course, you just need it to be smart enough. You need to be good enough at achieving the goal. Because if you just have like a little worm that just sucks at achieving goals, It doesn't really matter what it wants to do. It's just not going to do it anyway. So the only assumptions you need to make are it's really smart. So it has some high degree of intelligence. It can make connections better than the human brain can. It can learn better than the human brain can. Whatever the secret sauce of intelligence is, it has that. And then also somebody tells it to go pursue the first goal or it gets the idea to pursue the first goal.

**SPEAKER_01** *01:41:32*

And from there, it's game over. All of these other properties are logically implied by what it means to optimally achieve a goal. Okay, at least that's my perspective. I feel pretty strongly about it, that this is an accurate mental model, even if there's some details that are different. It's just so convergent that it would be shocking if we managed to figure out how to robustly make AIs go in any other direction. So what I just showed you right now in Michael's video, that was like a three minute clip, it's an hour long video and it's going to completely blow your mind. It's going to stretch your brain, weaving all these concepts together. And you'll finally understand, okay, this AI doom problem, maybe they're onto something.

**SPEAKER_01** *01:42:08*

Maybe they actually understand all these concepts that they keep trying to teach us. Even though, you know, some people have a P doom 1%, some people are optimistic, but the doomer perspective also seems compelling, right? That's what we're hoping that watching this video will help you figure out. Last thing before you go, how do you get involved? What do we actually do? If you have a high PDU, what do we do? I don't have a great plan. The only thing I can tell you is I agree with Eliezer Yudkowsky and Miri that the grown-up option right now is to pause or stop. We shouldn't be building something that's so close to the threshold, the point of no return,

**SPEAKER_01** *01:42:42*

the point of no undo, that we clearly don't know how to control. You know, SuperAlignment, the team at OpenAI that folded, they were tackling a problem that we don't have the answer for. So if you agree with my perspective, obviously it's not a universal perspective as you heard today. But if you agree with my perspective and you want to help, the Paws AI organization, it's a global organization, and it has a really great Discord. And the Discord has a bunch of projects you can volunteer on. It has protests that you can help plan that you can come attend. You're going to see me if you come to these protests in the San Francisco Bay Area, but they're all over the world.

**SPEAKER_01** *01:43:14*

Besides protests, they're working on all kinds of different projects. They're doing government outreach. They're doing media outreach. And you can come in and help. You can use your talents. Because it looks like time is limited. As you heard, me and Ruin agree. It seems like ASI is not that far away. So how many years do we have? And if the correct answer is to Pause AI, who's doing it? Where are the adults in the room? So come and join Pause AI. You just go to pauseai.info, or you can go straight to that link to join the Discord. That's a great first step. I'm going to put the Discord link right in the show notes. And that's everything you need to know.

**SPEAKER_01** *01:43:47*

We covered Doom Debates, Doom Debates YouTube, Doom Debates Substack. We covered For Humanity Podcast. We covered my friend Michael's channel, Lethal Intelligence. And finally, we covered Paws AI. So please take your pick of which one of those things to support. Get involved. We just don't have a lot of time to get something done. So please, come join me. Be the adult in the room. And also, as a bonus, you're helping raise the level of discourse, which seems like something society needs regardless. Oh, and Doom Debates is also a podcast. So you can listen on audio through Spotify or Apple Podcasts or Overcast or whatever you're using. That is also a way you can listen.

**SPEAKER_01** *01:44:25*

Now keep watching that Doom Debates feed because in the next few days, we're dropping another debate episode from somebody who has a very fresh perspective. It's going to be a high quality exchange of ideas as usual. So I'll see you then on Doom Debates.

Source: https://lironshapira.substack.com/p/roon-vs-liron-ai-doom-debate#transcript
