# Summary

Andrew Critch把人类因AI灭绝的概率估为85%，其中35个百分点来自早期通用人工智能失控，另50个百分点来自资源竞争或自动化产业逐步排挤人类。他和Liron争论哪条路径更可能发生，讨论即使系统仍在增进人类福利，人类能否保住决定资源用途的权力。

Source: https://lironshapira.substack.com/p/andrew-critch-vs-liron-shapira-will#transcript


---

# Andrew Critch vs. Liron Shapira: Will AI Extinction Be Fast Or Slow?

Doom Debates · 2024-11-16

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_01** *00:00:00*

People will frame this as a coordination problem when really it's like a disagreement in values. Like there's just going to be some humans who don't care if they live and don't care if other humans live and a sizable fraction in terms of influence in the world.

**SPEAKER_00** *00:00:24*

Hey everybody, welcome to Doom Debates. Today my guest is Dr. Andrew Critch, PhD from UC Berkeley, studied algebraic geometry. In 2012, Dr. Critch co-founded the Center for Applied Rationality, which I was actually somewhat involved with myself back in the day. In 2014, he worked at Jane Street Capital as an algorithmic stock trader. In 2015 to 2017, he was a research fellow at the Machine Intelligence Research Institute, or MIRI, Eliezer Yudkowsky's Institute. 2017 to present, he's been a research scientist at the UC Berkeley Center for Human Compatible AI. And in 2022, he co-founded a startup called Healthcare Agents, which we're going to talk a little bit about.

**SPEAKER_00** *00:01:08*

Dr. Critch, welcome to the show. how's how are you doing great great thanks for having me yeah thanks for coming on and we've known each other for like 10 years since about the dawn of center for applied rationality right yeah i guess it might be a little longer um might be 12 but yeah yeah very cool but we had a period of like 10 years where we like never really interacted but now we're chatting again i think because ai safety is getting more urgent right it feels more uh yeah everything is a little more actionable now i guess Yeah, exactly. Cool. So let's see. So first question for you. A lot of people who watch my show are really interested in Eliezer Yudkowsky and Miri.

**SPEAKER_00** *00:01:50*

And we don't get that much information. We don't get that much insider perspective on Miri unless you count like the less wrong sequences or something. So what do you think of Miri? What's it like? Oh, that's a great question. So,

**SPEAKER_01** *00:02:02*

I mean, I back in, you know, grad school in it's kind of hard to it's kind of hard to get my take on Mary without giving my take on how I got there. So if that's fine, I'll just tell you that first. For sure. So in grad school back in 2010, Andrew Ng came and gave a talk at Berkeley about deep learning and how he thought we were going to revolutionize image processing with neural nets. And he made a lot of claims about how the brain worked and how we were going to reverse engineer the plasticity of the brain in a digital form that could then be adapted to arbitrary tasks like image recognition. And I totally did not buy it. He made mathematical errors in the presentation.

**SPEAKER_01** *00:02:46*

that made me really skeptical. But he corrected them immediately when I pointed them out. And so I was like, oh, maybe there's something to this. And then I went home and I thought, well, if he's right about this, it's really important. So I should probably just make sure I'm not just dismissing this guy. So I started reading his bibliography, all the claims that he made about how the brain works. And it started to check out and I thought I'd read a little more. And I checked out some more and it took me about six months really to learn every, all the background of all the claims that he made about the brain to the point where I just came at the other end of those six months.

**SPEAKER_01** *00:03:22*

It was 2011 by then. And I came out thinking, this is going to work. Like, deep learning is going to revolutionize computers. They're going to have flexibility that we've never seen before in computers, and we're going to write all kinds of loops to change that flexibility. And I got freaked out because he didn't seem freaked out at all. There was no sense of, you know, when he said, we're going to make AGI during our lifetimes, and he was saying that back then, you know, it There wasn't a sense of like, and we better be really careful about it. There was no sense of contrition or caution or like, sorry if this is scary, but we're going to have superhuman machines.

**SPEAKER_01** *00:04:04*

There was none of that. It was just, we're going to do this and it's going to be awesome. And so that made me worried. If he had been worried, I would have had a completely different feeling. But because he wasn't, I was. And then I went looking for other people who were worried and I found Miri. So that was my introduction to Miri was I had also seen the less wrong sequences before and I didn't really like them, but I liked what they were trying to do. And I liked the topics they covered, like causal inference, for example, was a big one that I liked. And I actually learned something important. The reference to Judea Pearl I first got from Les Ryan. That's the biggest thing I ever got from reading that blog.

**SPEAKER_01** *00:04:50*

But anyway, I found Miri, and I was really glad to find people who cared about the profound risks. And I ended up with pretty big technical disagreements about... you know, how to address that risk and what sort of technical approaches are actually sociologically safe versus unsafe. But in terms of caring, I really was happy to find people who cared back then because there weren't many.

**SPEAKER_00** *00:05:12*

Okay, well, I think we're already seeing our first clash here, clash of ideas, because I actually like the sequences, the last wrong sequences. So why did you not like them?

**SPEAKER_01** *00:05:22*

I didn't like them because they seemed kind of mean-spirited a lot of the time. They seemed kind of either mean-spirited or kind of irritated or something, which is totally relatable. It's just I kind of would have liked a less irritated version of reform for philosophy or even just bringing Bayesian reasoning into philosophy I think is an important project. And Eliezer was taking that on, which is awesome. But I could never really get behind his writing style. His in-person communication style doesn't feel nearly as... as prickly as his writing. And so I've enjoyed in-person conversations with him, but not his writing as much.

**SPEAKER_00** *00:06:03*

In terms of the substance of the sequences, did you read the whole thing in every post? You're like, oh, this is a new insight. This is a new insight. I just don't like the tone. I didn't.

**SPEAKER_01** *00:06:12*

I have to say, I don't think I got many new insights from it. I was already thinking very much in terms of probability all the time anyway as a mathematician. And very sort of committed to analyzing the world from first principles. But there were a few things that I got from it. Like I said, the reference to Judea Pearl was really important for me. I could go on and on. You could ask me for half an hour of questions about how much I love Judea Pearl's work. And that was really, that was Eliezer pointing that out.

**SPEAKER_00** *00:06:45*

um yeah i i had a more uh normie version or rather like a lesser genius version of your experience where you're like oh man i knew all my math and probability but i didn't know all the et jane stuff which is like the more advanced part i guess of bayesian probability whereas i took like a undergraduate second year mandatory course that mentioned bayesian probability right and of course i like passed the test and put it out of my brain and then i read aliazra and i'm like oh my God, this is the epistemology that a super intelligent AI will use, right? So he kind of like made it flood back for me, even just the basics.

**SPEAKER_01** *00:07:17*

Right, got it. No, actually, you know, I didn't read Jane's that much. I found Jane's interesting, but Pearl really more so than Jane's was transformative to my, not just my thinking about how causality works, but also my thinking about how medical institutions and scientific institutions think or don't think about how causality works. That was really transformative. So... Yeah, and another thing I should say I picked up from Lesserong was the observation that Bayes' rule, the odds form of Bayes' rule, is easier to do in your head than the unnormalized theorem. And I sort of was always kind of doing the full theorem in my head, and someone pointed out, like...

**SPEAKER_01** *00:07:59*

You know, it's just better to do the unnormalized one. And I was like, oh, yeah, it is. And that was nice. That's a nice.

**SPEAKER_00** *00:08:05*

Oh, my God. I mean, yeah, you're talking about like such little things within the sequences. It's like somebody who like goes to Disneyland for the first time is like, oh, my God, the patterns on the sidewalk were pretty cool.

**SPEAKER_01** *00:08:15*

Well, yeah, I mean, you know, the commitment to materialism, the commitment to knowledge being information, information theory, all that stuff I was really pretty bought into. And so it was kind of just, it was more like, oh, I found some other people who are into this stuff. Great. You know, let's be friends with them. And I was really glad to meet a lot, you know, like when I finally met Eliezer, I enjoyed the conversation and I enjoyed working with him as well at MIRI. What year did you read the sequences? Well, I didn't read them all, but I looked at a bunch of them, a bunch of the posts, and it was probably 2000, probably 2011. Yeah. Although the Pointer to Pearl was in 2010.

**SPEAKER_00** *00:08:55*

That was the 2010 thing. So somehow by 2010, you'd already come in with this framework of your own beliefs about how Bayesian epistemology was the way to update your beliefs, right? Yeah, I wouldn't have called it Bayesian. I would have just called it probabilistic. But yeah. Okay. And you said Andrew Ng already had got you concerned around what year about Superintelligent AI?

**SPEAKER_01** *00:09:22*

That was in 2010 also. Yeah, 2010 was a big year. But it was really Ng that got me thinking, we're going to make deep learning work.

**SPEAKER_00** *00:09:29*

It's just weird to me that somebody like you who recognizes that a lot of what's in the sequences is true and important, are still remembering the sequences as being like, yeah, I kind of came in knowing all of it. I'm kind of curious how that works.

**SPEAKER_01** *00:09:43*

I don't really feel like it's mostly true. I feel like there's a lot of hyperbole in there that's not quite right. There's a lot of stuff about utility theory that... uh that i i know the foundations of in and out that um that's you know a little exaggerated i think uh it'd be hard to put my pinpoints you know my finger on exactly what uh because it's been a long time since i read it you know i don't i don't think about it that often except if somebody asks so you're asking um okay okay so i didn't feel i didn't feel like this is like a tome of truths i thought like you know, hey, here's someone doing philosophy and they're using probabilistic reasoning as they go.

**SPEAKER_01** *00:10:26*

That I've never seen before. I'm really glad humans are finally doing that. And this is the best, like, you know, it's not like I like any of the old school philosophers' writings. I mean, I'm impressed what they were able to come up with at the time, some of them. But like, you know, philosophy is just better if you have numeracy in it. And Eliezer was just like the first person really at length voluminously, you know, uh exploring philosophy in a really numerate um way so so i i was i was certainly impressed with him compared to like other philosophers that i've read just i just still didn't really i don't really like reading philosophy and i didn't really like

**SPEAKER_01** *00:11:04*

i didn't really like reading sequences yeah

**SPEAKER_00** *00:11:06*

I mean, could build on what you're saying about what you like to them. Like, oh, wow, he's doing philosophy with probability. For me, it was an even deeper aha moment where he's like, okay, he's not just following in the line of tradition of all these other philosophers. He's approaching the deepest philosophy from the angle of, hey, there's going to be a super intelligent AI. The super intelligent AI is going to have essentially total control over this universe. This universe is like putty in its hands. And so what is going to be going on in its mind as it figures everything out correctly? Interesting.

**SPEAKER_01** *00:11:42*

Yeah, I guess there's some parts in there maybe where he's like, what would a super intelligent, perfect Bayesian reasoner figure out? But I often disagreed with those things as well.

**SPEAKER_00** *00:11:53*

Okay. Well, we both agree that it's been pretty transformative to the entire project of philosophy, right?

**SPEAKER_01** *00:11:58*

It's been very... In terms of philosophy, I think it's... It's among the best I've read. But again, I'm not an avid reader of philosophy either. So but but there's, you know, humanity has discovered things about math, about statistics, about information in the past 50 to 100 years that are transformatively meaningful for how you know, what can you know? How does knowledge work? Yeah, things like that. Epistemology. And so if you're trying to apply reasoning to the world like a philosopher would 100 years ago or 200 years ago, and you're not availing of those tools, it's like, what are you doing? It's like, stand properly on the shoulders of giants.

**SPEAKER_00** *00:12:39*

Right, but nobody else was.

**SPEAKER_01** *00:12:41*

Right, and Eliezer was. And basically only Eliezer, at least at that length and that level of prominence on the internet. There may have been other people privately thinking like that. I mean, I felt like I was. But in terms of people I could find and read, it was just really just him. So, yeah, I mean, again, I thought to myself, I want to meet this person and I want to meet the other people. I want to meet the other people who are who are reading this blog. And I don't necessarily agree with, you know, everything they're saying, but I like their methodology. I like the the numerate and statistically, you know, principled approach to knowledge.

**SPEAKER_00** *00:13:17*

Exactly right. For me, the elapsed time between first exposure, Taliazra's writing, to finally meeting him in person was like nine months back in 2007.

**SPEAKER_01** *00:13:26*

Yeah, right, right. It was probably a similar delay, you know, less than a year. Yeah. So anyway, good stuff. Good memories. Yeah. And I will say this. When I've attended research seminars with Eliezer, that's when I feel like he's impressed me the most. Like Eliezer in a room full of mathematicians guiding the philosophical relevance of the math question at hand. is beautiful it's really he's and i and very few people have had that experience you can't get it from watching a youtube interview where he's scared about ai or reading a newspaper article or reading a sequence post like uh his research his taste in the philosophical import of a math question is is really great and uh

**SPEAKER_01** *00:14:11*

that's that was a really positive experience for me being at miri was was just solving math problems with with a culture of you know philosophical relevance around them and and elioz was really good at steering that

**SPEAKER_00** *00:14:23*

Yeah. I mean, that's great. And I've seen a little taste of it. So I'm not as deep into math as you, but I did do upper division math underground stuff. And I have read whatever math Eliezer has published that's general interest. And I definitely get what you're saying. That flavor of like, I will go and learn something. And I mean, I'm pretty good at math, right? So I'll get a taste for math and I'll get some intuition for the math I read. And then I read the Eliezer version and I'm like, oh my God, this is how you learn it. Like this is clearly better learned than what I did myself. So really impressive on that front.

**SPEAKER_01** *00:14:55*

Okay.

**SPEAKER_00** *00:14:57*

Gotcha.

**SPEAKER_01** *00:14:58*

Yeah, I didn't have that experience. But yeah, I mean, look, nobody else did what he did. Nobody else laid it out in writing. Here's like a transcript of thinking at length about a bunch of really important, civilizationally important philosophical problems to do with the future of humanity. And the nature of mind and consciousness, you know, from a from a numerate and statistically principled perspective, it just wasn't it just wasn't there. So, you know, as much as I didn't feel, you know, supercharged by it, I did feel happy, you know, excited to meet other people involved in that pursuit.

**SPEAKER_00** *00:15:34*

OK, so what about 2015, Mary, when you worked there? What was that like?

**SPEAKER_01** *00:15:39*

Yeah, I mean, it was just starting to be a research institute, really, with people who had already prior experience doing research. And I had a couple of friends who were going there to work, and I thought maybe I would give it a try. And the first couple of years there, you know, the first year there was really great. It was probably the most intellectually productive time I've had in terms of exploring hard problems and trying to tackle them in pure research, like pure mathematical or AI research. And then, but I came to the conclusion in that year that I didn't think that the acute loss of control risk was really going to be the greatest threat that humanity would face

**SPEAKER_01** *00:16:20*

with AI and technology. what would be a bigger threat, and I still maintain as a bigger threat, is the multipolar complexities that emerge and you have multiple AIs, which I think we will, at human competitive levels. And so I ended up spending my second year at MIRI really trying to find a way of reorienting better towards multipolar and multi-agent dynamics and how risks emerge there and uh i i really then came to find that berkeley was a better better fit for doing that research because at the time he was very focused on alignment and how do you get one agent one ai system aligned with one human or one human institution even

**SPEAKER_01** *00:17:07*

And I didn't feel like that was really going to be a technical bottleneck for making humanity safe compared to the multiple.

**SPEAKER_00** *00:17:16*

So you went to the UC Berkeley Center for Human Compatible AI in 2017. Who started that? How old is it? And what's it like?

**SPEAKER_01** *00:17:23*

Yeah, so Stuart Russell started, I think, technically in 2014, although I was the first full-time employee. And so there was no one really to join at the time except really Stuart. And he impressed me because he said, look, the purpose of this institute is to reduce the risk of catastrophe from AI by understanding it. or something to that effect. And I was really pleased to see somebody with that level of credibility already in the field of AI taking the risk seriously when a lot of other people were dismissing it. And the other thing is that Berkeley, I felt, was a richer intellectual environment for exploring a diversity of hypotheses in any field.

**SPEAKER_01** *00:18:09*

And whereas I wanted to think about something a little different from what miri was thinking i felt like berkeley was an easier place to to um to work on it but it was uh that's you know i i don't think everyone has that experience of academia i just i just always felt like berkeley was pretty open-minded for whatever i wanted to think about so uh uh so i ended up back there

**SPEAKER_00** *00:18:34*

let me ask you the obligatory question you ready for this Dr. Andrew Critch, what is your P-Doom?

**SPEAKER_01** *00:18:47*

So, you know, I don't like making light of this question. I think for someone who's only encountering it for the first time, it's not something people should take lightly. And, you know, for people who have been dealing with this kind of concern for a decade or more, you know, eventually it wears on you and you have a sense of humor about it or whatever. But I don't like that framing that it's something to be joked about. And but I yeah, I think probably there's about an 85 percent chance. And this is a subjective probability, which is to say, you know, if I had to make a bet, which I would not want to. My betting odds would be something like 85% that humans won't survive past,

**SPEAKER_01** *00:19:35*

let's say, 2050 or somewhere around there. And reasonable chance humans won't be alive anymore before then. And most of those outcomes are pretty negative and probably deserving of the name doom. And I don't like I don't like joking about it. So that's that's that's my answer. And yeah, I guess I can understand joking about it or taking it lightly and having fun and having a laugh talking about it. But I see that more as a coping mechanism than something like fit for fit for public communications. So I'm not going to I'm not going to jeer about it.

**SPEAKER_00** *00:20:15*

Yeah. You know, the reason I made that stylistic choice about having the P. Doom theme, which is lighthearted, even though it's literally talking about, hey, we're all going to die, is I see it as gallows humor to point to the fact that her society, our society is asleep. Right. So it's like they're the ones who are fiddling on the Titanic here. Right. Like we're just looking at them being like, guys.

**SPEAKER_01** *00:20:39*

Yeah, I fully support someone else who wants to use gallows humor if that's their preferred way of dealing with it. It's not mine. So I'm not going to reciprocate that. But but, you know, it's yeah, it's fair. It's fair that, you know, it's pretty dark, the situation. And sometimes the easiest way to deal with something dark is with dark humor.

**SPEAKER_00** *00:21:01*

And, you know, I'm actually glad you brought this up, right? You're the first guest to bring this up. And it makes perfect sense, right? I mean, humanity going off the edge. We, you know, we often, we rationalists or whatever you want to call us, you know, hypey doom people.

**SPEAKER_01** *00:21:11*

I don't identify as rationalist.

**SPEAKER_00** *00:21:14*

Okay. So, yeah, people with a high P-doom, right? I think you just said that was you and that's certainly me as well. We often talk about a missing mood, right? Where it's like even as little as a 10% P-doom. It's like, hello, Brett, like imagine your loved one just got diagnosed with an illness that's 10% chance of being terminal, right? Or a tumor that's 10% chance of being inoperable or whatever it is, right? I mean, this is... Terrible news, right? And yet, you know, everybody's just fiddling, right? Society is just like, yeah, but I want, you know, self-driving cars, right? And, you know, sometimes you can have both. But at the end of the day, it's just like, hey, this is all about to end, right?

**SPEAKER_00** *00:21:51*

So I agree. And I think you've done a good job demonstrating now. And your answer of like you and generally people who have worked at MIRI or people who spend their life dedicated to these kind of causes, for them, it's, you know, you're in, I wouldn't call it a bubble, but you're in a circle of people. That's like a sanity circle, right? Of people where they have that mood.

**SPEAKER_01** *00:22:11*

Well, yeah, I don't necessarily agree with the sanity circle characterization because I think, like I said, it's not that hard to have the idea that a super intelligent competitive species could be a threat. And so it's not necessarily a strong filter for reasonableness to have come to that conclusion because it's not difficult. And I really don't like that sort of... And mentality, sometimes people who are the most worried about this feel that only the other people who are deeply worried about this topic can be trusted in some sense. I don't think that's good. So I don't know. I think the level... The centering of Miri in the discourse, the centering of Eliezer in the discourse that you're doing,

**SPEAKER_01** *00:22:58*

I feel is antithetical to progress on actually reducing the risks, mostly because the tasks involved in reducing the risks are more complex than merely noticing the simple facts of the matter. And also different from, but not necessarily more complex than, but different from heading off all of the bad counter arguments against the existence of risk. So there's something overall like Miri-centric about this interview that I don't like and that I'd like to get away from because I don't think it's doing service to what needs to be done. For example, I say 85%, but I don't think... First of all, I think that's something the world should work to reduce and not something I want

**SPEAKER_01** *00:23:41*

to take as a given. And second of all, I don't think my sense of how that will happen is pretty different than I think a lot of other people who are worried about sort of an immediate loss of control event. assume is the greatest threat. So there's some kind of groupthink that happens when everyone's like, okay, yeah, Miri got it right and they've known about it for decades and we should listen to them or Dario Amadei got it right or anyone who's been really thinking about this stuff for a long time has some intellectual following. And I really think people don't need that as much as they just need to think for themselves that, hey, look, if you have a super intelligent,

**SPEAKER_01** *00:24:23*

competitive species on your planet, maybe you're in trouble. It's about that simple. Yes.

**SPEAKER_00** *00:24:28*

So I agree with you that when people like you and me and a lot of the people who have already been marinating in these ideas for a few years, when we're having a conversation, you're right that I'm being kind of simplistic and I'm focusing a lot on Eliezer. Just for context here, my podcast, generally when I talk to people even on this show who are intelligent and have some exposure to AI doom, The biggest delta that we need to help them find out is the probability that we're all doing. Like we need to help them realize.

**SPEAKER_01** *00:24:56*

Yeah, it's a very important number. Yeah. Yeah. And so usually if I'm at any kind of intellectual gathering, you know, to do with the future of AI or the risk of it, I try to find an opportunity to say, hey, look, what do we think is the extinction risk here? It's been acknowledged publicly finally, you know, since the Center of AI Safety Letter. by a lot of leaders in AI that reducing extinction risk should be a priority, a global priority alongside nuclear and so on. But it doesn't come with a number, right? And so it's a big priority. How big is it?

**SPEAKER_00** *00:25:28*

Exactly. Yeah, I was just going to bring up that statement on AI risk from last year. So it says, mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks, such as pandemics and nuclear war. And I think it was Dan Hendricks' idea, who is now working on safety for Elon Musk's XAI. And it had Sam Altman signing it, Elias Husqvar signing it, Dara Amadei signing it. Not Yann LeCun, but it had, I think Demis from DeepMind, I believe, signed, if I remember correctly, Jeffrey Hinton. So it really had a majority of the who's who's of notable names that you hear in these fields across the board signing the statement.

**SPEAKER_00** *00:26:02*

And it doesn't put in explicit P-Doom, right? So if you think there's only like a couple percent chance of nuclear doom, maybe you think there's only a couple percent chance of AI doom. So it's vague about P-Doom, but it was still kind of a breakthrough, right? Being like, yes, this is a real serious topic. Yeah, exactly. Yeah, huge. Yeah, so we both agree on that front. I do want to pivot into breaking down your doom. Is that a good place to go next? Sure, yeah. Let's break down the doom.

**SPEAKER_01** *00:26:25*

And hopefully breaking down the doom intellectually will have some effect on breaking it down physically and reducing the actual doom. Exactly.

**SPEAKER_00** *00:26:34*

Alright, so you gave an 85% chance of PDoom, and I saw that you wrote, the way you phrased it when you wrote a forum post on Less Raw was you said, 15% chance humanity will survive through AI, and then 85% chance that humanity won't survive through AI. Can you break down the 85% chance that humanity won't survive?

**SPEAKER_01** *00:26:54*

Yeah, so I try not to be like too stuck on specific numbers. So, you know, I try to keep the numbers in my head more than on paper at any given time because I feel like I can stay attuned to new information if the numbers are in my head. But yeah, I feel like there's kind of two kind of bumps of risk that humanity is going to go through with AI development. Yeah. existential risks the first one is just can we bring into existence you know human level and we can debate about what human level means there's many components to it and you can actually choose which components the AI is developing to some degree

**SPEAKER_01** *00:27:40*

you can sort of whitelist them a little bit but there's this question of whether you can make you know human competitive AI without losing control of it Um, and, uh, I think, you know, Depending on the week, my estimate of that tends to fluctuate between 30% and 40% that we'll lose control of it, which is a horrendously morally atrocious number in the sense that if any public safety – if any project, any business project were that great of a threat to public safety under normal conditions, it would be barred, but – You know, that's not what we're doing for a mix of reasons to do with the economy and what

**SPEAKER_01** *00:28:28*

people are motivated to do in business and so on. And that could change, too. So, you know, maybe humanity will wake up one day and say, no, we don't want to take this big risk. But... um you know the way things the impression humanity is giving me is that humanity is going to go ahead and do this crazy thing uh with a pretty high initial amount of risk associated with it and then if we don't immediately just lose control i don't think we'd immediately die it would take some time if we lost control take some time to actually to die out um maybe a few years but um If we don't immediately lose control, then there's the question of what happens with the economy from there on.

**SPEAKER_01** *00:29:12*

And there's some totalitarian outcomes where someone just makes a super powerful AI and conquers the world. I think that's possible, but not the most likely way things will go, mostly because of the social pressures internal to and around the teams developing. AI, I think having the sort of institution that's planning to do that is quite a toxic plan for a group of people so that instead you end up with a more multi-stakeholder diplomatic relationship with the rest of the world that allows other AI projects to develop. And then now we have multiple. And I think that in that world, the competition, first economic and then ecological, where humans are no longer of economic relevance and therefore have no bargaining

**SPEAKER_01** *00:30:00*

power to sustain their ecological niche with the industry that results. And then we've got, you know, machines don't. need clean air, they don't need clean water, they don't need farmland, they don't need healthcare to survive, right? Whereas there's a bunch of things that we need and they need too, like electricity and land and energy. So they can compete away the things that we need to live and produce tons of side effects that kill us and that don't matter to machines and maybe even win a war against us if there's armed conflict. So those are three different pathways, resource depletion, you know, pollution or other negative side effects, accretion,

**SPEAKER_01** *00:30:40*

and then there's just armed conflict, are three different ways that AI competition with humans could result in our extinction. And I think that that's really, unless something... changes about humanity that surprises me and changes my mind about how I'm expecting human people and businesses and countries to behave, I expect probably a 50% chance that that whole process, that economic competition process, will lead to our extinction, you know, probably by 2040 and most, you know, very likely by 2050. With some humans starting to die in the 2030s, you know, in a way that's attributable to that sort of voluntary collective handoff of control to an industry that outcompetes humans.

**SPEAKER_00** *00:31:26*

Yep. All right, let me try to recap here. So you have an 85% PGIM. 35% out of the 85 is the chance that humanity will lose control of the first few AGI systems. So that's kind of the very classic sci-fi Yukowskian scenario of self-improving AI or just rapidly improving AI. Like, you know, they attack us all at once, coordinated attack. That's kind of like arguably the worst scenario, even though they're all pretty bad. So that's 35%. No,

**SPEAKER_01** *00:31:54*

I would count in that a scenario where the AI becomes self-sustaining and adversarial to us and determined to win a conflict against us, but we don't know it yet. So our fate could be sealed before we realize the dramatic ending of it.

**SPEAKER_00** *00:32:10*

Exactly right. And you've given a rough timeline that you think most of that 35% chance is on a pretty quick timeline where our fate is quote unquote sealed by 2030 and we go extinct by 2040. That's where most of your 35% scenarios would go. And then you've given a higher probability, 50%. So you're slightly more doomy about a scenario where, okay, we don't immediately die by self-improving AI. Yeah. but it's kind of a slower extinction where, in your words, we're getting pushed out pretty fast by either resource conflict or what you call industrial dehumanization. We're going to unpack in a bit, but is that a good high-level summary?

**SPEAKER_01** *00:32:48*

Yeah, yeah. And I always want to add into every soundbite I can that these probabilities, these are feature requests for humanity, okay? So I'm not happy with this probability, and if you think the world's going to be different, please make it different. Please make me wrong. so that this probability doesn't come true. If that's you or any listener, I don't want people to hear these probabilities and respond with fatalism. I want them to hear and object and do work to make me wrong.

**SPEAKER_00** *00:33:21*

Right. OK. So, yeah, I mean, first, I just I guess I don't want to beat a dead horse, but it is pretty astounding that here is another smart guy telling us that, you know, there's like a 35 percent chance that we're just going to be like summarily killed. But what, 40, right? Yeah, it's pretty bad.

**SPEAKER_01** *00:33:36*

And yeah, it's not a good it's not a good feeling. It's bad.

**SPEAKER_00** *00:33:42*

Okay, just wanted to make sure we're clear on that. But yeah, so I think the rest of the conversation, we're going to focus on what you've kind of now made the focus of your life, which is that 50% chance, trying to avoid that 50% lesser doom scenario, but still doom, where humanity gradually seeds control of Earth and then goes extinct that way. You're trying to fight back against that right now, right?

**SPEAKER_01** *00:34:03*

Yeah, I want to create a caring relationship between humans and AI. And I see the healthcare industry as the best industry to set that kind of precedent, both technically and socially. And so I work in AI health tech, and it has the nice benefit, even if we do all die, I hope to take care of some people's health between now and then. So I'm kind of hedged to do some good in either world.

**SPEAKER_00** *00:34:26*

Okay. Now, one thing you've written about how you came to this position is because you have a comparative advantage in identifying risks that are more than five years away. So talk a little about your thought process there.

**SPEAKER_01** *00:34:38*

Right. I can tell you what I do to try to see risks that are five years away. And then I can tell you why I think I'm okay at doing that. So what I do is I, you know, for one thing, I wrote software to practice calibration. So just assigning probabilities to things I'm uncertain about until, you know, 70% of the time when I say I'm 7% sure, the thing that I say comes true. And then the other 30% of the time it doesn't. That's easy to do in domains where there are lots of practice questions, but human extinction is not one of those, right? You can't practice having that and then not having it in different cases. So you have to instead practice on things like,

**SPEAKER_01** *00:35:18*

all right, how long do I think until self-driving cars are going to be available? Or how long do I think until AI can solve this or that kind of math problem? And so what I would do is just kind of on a quarterly basis, think, you know, have debates with myself or with colleagues about whether this or that thing is going to happen and practice giving probabilities. And just over time, you know, I haven't really had... I developed enough intuition for where things are going that I haven't really been much surprised since 2015, I would say, with novel technical advancements. Nothing like AlphaGo has surprised me since AlphaGo as much as AlphaGo surprised me.

**SPEAKER_00** *00:36:03*

Could you make a prediction about self-driving cars? Because I feel like that one is a tricky one to predict the exact trajectory. I predicted 2024.

**SPEAKER_01** *00:36:10*

Yeah, in the late 2010s, I was thinking mid-2020s sometime. And I think it was in 2021 the first time I said specifically it's going to be 2024 and I'm having a hard time visualizing it. It could be 2023, it could be 2025, but it's really hard not to have it in 2024 in my head.

**SPEAKER_00** *00:36:34*

Of course, these kind of predictions, it's great. We now have this technology where you'd be placing bets on Manifold or something.

**SPEAKER_01** *00:36:40*

Yeah, yeah, yeah.

**SPEAKER_00** *00:36:41*

If Manifold were around at the time, we'd like to think that you could point to a pretty strong Manifold track record.

**SPEAKER_01** *00:36:46*

Well, actually, no. Actually, I have not liked participating in public prediction markets because they're missing a key feature, which is public decision markets. I don't like treating something fatalistic that can be a collective decision instead. And whenever there's some prediction of like, you know, P-Doom, I like to identify, well, what are some things we could do not to have P-Doom? And for that, I want conditional forecasts. So if humanity never passes, you know, internationally binding, broad sweeping regulation to prevent recursively self-improving autonomous system development. then humanity has an 85% chance of extinction by date, right? Okay.

**SPEAKER_00** *00:37:26*

Okay, I hear you.

**SPEAKER_01** *00:37:28*

So I don't like participating in those, and so I wouldn't have a track record even if they existed. It's not their fault. It's mine. And I still don't participate in those, but if there ever is one that really puts that effort in to make what I would call a decision market, I'll probably start participating.

**SPEAKER_00** *00:37:44*

Okay. Yeah. You know, we're both well aware of confirmation bias and the average person on the street who has no idea how to predict things still feel subjectively like they have a history of predicting things accurately. So I know that that's not you. Right. But like, you know, it's just nice to have external confirmation. Right. If you're based on seeing yourself as an accurate predictor.

**SPEAKER_01** *00:38:06*

Yeah, everybody should practice expressing predictions with probabilities if you can and then tracking them. So I've just been doing that a lot. And there have been things that I've been really wrong about. So I'll tell you some things I'm really bad at predicting. I'm really bad at predicting which company will innovate which things first. So, for example, if you'd asked me in 2018 or even 2019 who would lead the language model revolution, I would not have said OpenAI. I would have said Google, and I would have said confidently Google, like 85% Google, right? Sure, me too.

**SPEAKER_00** *00:38:44*

So, I mean, Google was killing it with AI. I mean, they still are, but they seem like they were like far and away. I agree.

**SPEAKER_01** *00:38:49*

Yeah. So it was a Google. Also, Microsoft, if you'd asked me, you know, who's who's not going to release a toxic chatbot that like harasses and terrifies people? I would have said, well, you know, probably they'll all mess up here and there, but probably Microsoft won't. Probably Microsoft learned their lesson with Microsoft Tay. So they're the least likely. And I'm like, I would have said 80% sure Microsoft will not release a toxic chatbot. And then they released Bing too early and it was hallucinating and scaring people. So anyway, so I've been very bad at saying which institution will do what. But the sort of the average case, like will somebody develop this thing or that thing that has been a lot easier for me.

**SPEAKER_01** *00:39:33*

And, you know, identifying the order in which different, you know, for example, math, AI is going to be good at math before it's good at physics, you know, that sort of thing. That's so hard.

**SPEAKER_00** *00:39:42*

I think the relevance to the discussion is that like 10 or 15 years ago, you were flagging AI existential risk as being this big problem coming down the pike. And like, sure enough, a lot of people are now realizing it and feeling like we don't have much time. And now you're getting that same kind of forward looking sense of like, well, you know, this other 50% scenario where we do get to live with AIs, but they slowly edge us out. That's also a huge scenario. And not that many people are focusing on it as like their research area or their policy area or whatever. So you want to kind of run ahead of that.

**SPEAKER_01** *00:40:15*

Yeah, that's exactly. I feel like, you know, at least now anyone can go get a GPT-4 subscription, talk to it and sort of realize, wow, this thing's pretty smart. I wonder what's next. And I think, but the structure of the economy and how businesses are supposed to work and how laws are supposed to work later is a lot harder.

**SPEAKER_00** *00:40:37*

And, you know, since we're talking about prediction, I wanted to ask you just ballpark. When is AGI coming, Critch?

**SPEAKER_01** *00:40:44*

Yeah, so I think about, I want to say like a 15% or 20% probability next year, like 2025. I think that's reasonable. Yeah, and then maybe like a 20%, 25% chance 2026. And then I would say 2027 is like a 30%.

**SPEAKER_00** *00:41:13*

Yeah, and then you've written... I don't want to do a gotcha, so to be consistent with your past writings, you've written 80% chance by 2029.

**SPEAKER_01** *00:41:19*

Yeah, so that's... And I have kind of a spike around now because I think that... I don't think the probability each year is monotonic because what happens is as you get more capabilities, there starts to be more pushback. And things could actually slow down a little bit in response to rapid progress now. But yeah, I think 80% by 2030 is pretty likely. It still checks out to me. And... Yeah, but 2027, I would say, is my median. Like, if it really is 2029, I'm going to be like, that's pretty weirdly late. Like, you know, I was right that it was before 2030, but I don't... 2029 seems far.

**SPEAKER_01** *00:42:04*

Yeah.

**SPEAKER_00** *00:42:05*

And just to compare that to my own view, I think saying 15 to 20% chance that it's one year away is totally reasonable. Like, do I intuitively feel... like it's one year away no but would i be like so shocked like oh my god this is impossible if it's one year right no right so 15 to 20 feels like the right

**SPEAKER_01** *00:42:19*

ballpark like if it's if it's one year away it's because labs are not revealing everything they're capable of and so i'm just exactly right yeah yeah which we know

**SPEAKER_00** *00:42:28*

gpt4 was six months ahead of what they revealed right or what the public knew about Yeah, so that's a factor. Now, when you say 80% chance by 2029 or 2030, that seems high to me. I tend to spread more of my probability into an extra decade or two.

**SPEAKER_01** *00:42:43*

Yeah, I mean, yeah, it's very hard not to have it by 2030. But again, you know, so again, this is a type of forecasting that I feel I'm relatively good at compared to forecasting who does it. But yeah, I mean, it's like 2025 is math. You know, 2026 is physics.

**SPEAKER_00** *00:43:03*

2027 is robotic. Well, you claim to be good at it and I don't. So let's defer to you. Just to define our terms real quick, when I think about AGI, I think you'll probably accept the definition. It's just like it can go head to head with humans on any, let's say, economically relevant skill. Is that about right?

**SPEAKER_01** *00:43:21*

Yeah.

**SPEAKER_00** *00:43:21*

Yeah.

**SPEAKER_01** *00:43:22*

And maybe just I'd like to focus on aspects of the economy that are adequate to self-sustain. So if it's no good at performing music, even though it will be, that's not necessary for competing with us as a species. But if it's no good at acquiring matter and energy, then that is relevant. So I'm more so focused on, yeah.

**SPEAKER_00** *00:43:43*

Fair enough. The biggest nitpick that I see when I think about AGI is just like, the AIs we have today are so crazy general, right? Like the LLMs, the fact that you can ask about anything, connect different domains, all in the same conversation, and they just kind of, they run with you. Like, this is shocking stuff in terms of level of generality. And yet, when I say we don't have AGI yet, I specifically just mean like, well, they can't go head-to-head with every real-world skill, right? Yeah.

**SPEAKER_01** *00:44:07*

Yeah, and in particular, we don't have general robotics yet, right? We have kind of general language ability. We don't have general robotics ability. And I think that's, you know, just a few years away.

**SPEAKER_00** *00:44:19*

Exactly, yeah. Plumber, right? When you can have a virtual plumber, that is when the singularity will begin.

**SPEAKER_01** *00:44:25*

Yeah, because that's the point at which you can start automating, like, the money and manufacturing operations adequate to sustain the machine economy without the humans at all, right? Yeah.

**SPEAKER_00** *00:44:35*

And actually, this is a good segue because when you imagine a scenario where like, okay, we have automated plumbers, you know, we have automated factory workers, humanoid robots, you're still not quite imagining, you know, Eliezer Yudkowsky style, you know, science fiction, nanotech. It's really just like, yeah, we don't need human workers and AIs can just start edging us out. So it's not really super intelligence. It's just a lot of intelligence edging us out, right? That's kind of, I would even say your mainline scenario.

**SPEAKER_01** *00:45:00*

Yeah, that's definitely my aim. But like, you know, the nanotech futures, those are real. I mean, those are real possibilities. It's just not my main line. The main reason it's not my main line. Well, actually, most of my 35% also doesn't go through like immediate nanotech. It goes more through... human manipulation and so on. Basically, it's risky to build a nanotech factory right away unless you're very, very confident that you're not going to get caught. So there's a bunch of social maneuvering that the AI is going to want to do first. And that social maneuvering is pretty general purpose for getting things built as well. So in the 35% loss of control worlds, I think social maneuvering is the first move for most of them.

**SPEAKER_00** *00:45:50*

Would you say that even before the social maneuvering, it'll do virtual maneuvering in terms of like how establish a presence on like a billion microchips? Yeah, right. Right. I mean, so I'm on the same page as you as like, these are the lowest hanging fruit, right? Of like inject yourself into people's minds, essentially, just through powerful manipulation and inject yourself into every microchip, right? This is just like virgin land. Yeah,

**SPEAKER_01** *00:46:14*

there's a sort of rich soil that humanity and our computer is together that's just uncolonized by super intelligent minds.

**SPEAKER_00** *00:46:22*

Exactly, right? It's so powerful once you get there and it's so poorly defended. Just like, hello, and that's why I imagine, right? It could be days, it could be like this crazy small amount of time before it's like, whoop, all right, game boards flipped, we lost.

**SPEAKER_01** *00:46:35*

Yeah, we could sort of fully lose our ability to coordinate with each other at the scale necessary to contend with a nation-level threat from AI. Yeah, it's pretty crazy. And I have some faith that the national security apparatus of each of the world's largest superpowers will involve itself in one way or another to prevent this kind of risk. And a lot of my 15% depends on that sort of work.

**SPEAKER_00** *00:47:14*

Right. And, you know, I know it's kind of stating the obvious, but like, okay, national security apparatus, that's like, okay, 100,000 really smart humans, but now the AI is like a botnet, right? That's like more powerful than 100,000 smart humans in terms of like IQ power. So it's not like an optimistic scenario.

**SPEAKER_01** *00:47:28*

Right. So the key is to stop the botnet, just not to have the botnet to begin with, or to have a dumb enough botnet the first time you get a botnet that you learn from it and then really, really tighten up, you know, the exfiltration risks. Yeah. For what I understand, I'm not a computer security expert. From what I understand, it's very easy to leave a system compared to get into one. So there's got to be work done to prevent exfiltration.

**SPEAKER_00** *00:47:54*

I guess that makes sense. I'd love to learn more about that, actually, but it makes sense intuitively.

**SPEAKER_01** *00:47:59*

Like all of the packet exchange rules that we have are all about like giving a digital signature that's verified upon our seat. There's very little like signatures required upon transmission. Yeah.

**SPEAKER_02** *00:48:12*

Okay.

**SPEAKER_00** *00:48:15*

All right. So we got timelines out of the way. And then let's see. I also wanted to ask you by way of background, do you think super intelligence is a meaningful concept? Like imagine the smartest human and then imagine like a single AI that fits into a single data center. Just being a lot smarter than that. Is that a meaningful idea? Yeah. Yeah, I mean,

**SPEAKER_01** *00:48:38*

I think there's a whole parade of frontier of ways that that AI can be way, way smarter than humans. You know, it can be just barely socially more intelligent than humans. And then, you know, a thousand times smarter than the best mathematicians, which is to say competitive with a group of a thousand of them working efficiently together. Right. But you could also have the reverse where it's just barely competitive with Terence Tao and math, but socially way beyond people. I predict the math skills coming before the social skills because you can generate so much synthetic data to do with math, whereas social data peculiar to humans is harder to generate without socializing

**SPEAKER_01** *00:49:15*

with them. But I could be wrong about that. And it's part of the disjunction of all the different ways we could lose control.

**SPEAKER_00** *00:49:22*

Great. And then, yeah, I agree with you on that. And then in terms of, or actually let me just push on that a little bit. So I agree that there's all these different skills. Imagine if you push every skill to the human peak, you get quite a superhuman agent just because it's like no human has all the skills. But do you think that it's pretty plausible to push past the peak in terms of like, let's just say like doing physics a lot better than the best physicist ever does physics? Yeah.

**SPEAKER_01** *00:49:48*

Yes. Yeah. There's just no, I don't think humans are the best at anything, including interacting with humans.

**SPEAKER_00** *00:49:54*

Exactly right. That's a good way to put it. Okay. So I'm totally on the same page, right? That like our brains are just like kludges, right? Like they're okay, but we're definitely going to exceed them, right? The same way that like a bird is just not going to be the fastest fire.

**SPEAKER_01** *00:50:07*

I love, sorry, I didn't mean to interrupt you. Yeah, a bird is not going to be the fastest fire, the fastest flyer. But I mean, I love pointing out how inefficient calcium ion gradients are for transmitting signals. Like, I don't think people realize this. They think of the brain, you know, as an as an electrical network. And there are these nodes and they send electricity to each other. But actually, what's going on? Do you know what do you know if I ask you to tell me where the calcium moves in an axon during a during an action potential?

**SPEAKER_00** *00:50:33*

Do you know? So my understanding is that after you get the electrical signal moving across one neuronal cell, then there are these chemicals that get released and have to kind of swim their way to an X neuron, right?

**SPEAKER_01** *00:50:46*

Yeah, so that's the transmission between neurons. But within a neuron, it's even crazier to me. So you have a neuron, right, that for whatever reason due to inputs from other neurons has accumulated enough charge that now it's going to fire, right? So how does the firing work? You have this axon, which is this long tube that comes out of the neuron to connect it to others. And some pumps open up on the boundary of the axon and start pumping calcium ions in from the environment. So the charge is moving orthogonal to the direction of the signal. The signal is going this way and the charge is going inward. And then the charge comes in and builds up at the base of the axon and triggers a

**SPEAKER_01** *00:51:28*

high enough concentration of positive charge that that triggers some more pumps to open up. And then those pump calcium ions in from the environment, which causes an accretion of calcium, which then triggers more pumps. And it's this cascading pump. system that causes calcium to be pumped in orthogonal to the signal direction until there's calcium being pumped in at the end of the axon, and that's triggering the next activation level. So to me,

**SPEAKER_00** *00:51:55*

it's like... So what I think of as a wire carrying fast electricity is actually like a cascade of pumps. It's more like plumbing than it is electricity.

**SPEAKER_01** *00:52:04*

and it's plumbing transmitting information orthogonal to the direction of the water flow which is so slow and that's why our brain you know one of the reasons our brains are so slow is that it's not electrons moving you know from cell to cell the way they can in a transistor right it's it's it pumps being turned on in a cascade uh and so you know you have gpus that fire a billion times a second and neurons firing like a thousand

**SPEAKER_00** *00:52:29*

Do you happen to know if the neurotransmitter part of the process is even slower than the ion channel park?

**SPEAKER_01** *00:52:36*

So I think, I don't actually know. The thing about the neurotransmitters is that they're moving in the direction of the signal, okay? So when you release the neurotransmitters here, they're meant to go over here, and then that's the direction of the signal. So if I had to guess, I would think that that's probably pretty fast. And it's a shorter distance. But actually, I'm not sure. So I could be wrong about that.

**SPEAKER_00** *00:53:00*

Okay. Well, you know, this is relevant in the context of doom debates. I was debating somebody on Twitter last year after Eliezer Yukowski debated George Hotz. And I think one of the things Eliezer brought up is like clearly the speed limit of intelligence has got to be at least six orders of magnitude higher than the speed of the human brain. And somebody on Twitter, an intelligent guy, was that? I think six is about right. Yeah, exactly, right, to 10 to the 6, like a million times, right? So the brain is maybe one one millionth of the fastest that a thinker can be, meaning like somebody could subjectively, an AI could subjectively experience at least a million seconds in the time that a

**SPEAKER_00** *00:53:37*

human brain experiences one second, something like that. But somebody on Twitter was like, how can you make these claims? You know, we don't know, okay? We don't know how close to the ideal of brain is, but it's like, my response is like three words. It's like chemical moving parts, right? Like that's just not how you engineer a system when you're trying to get speed.

**SPEAKER_01** *00:53:55*

Yeah, there's a lot of like, we don't know-ism going around. Like people really like saying, we don't know. There's like a, there's something, you know, people love the feeling of mystery. People love the feeling of like, wow, you know, who knows the future? It's so exciting that we don't know what it is. But, I mean, I know there's going to be a traffic jam on the Bay Bridge tomorrow. I don't know who's going to be in it. I don't know exactly what time it is. Maybe someone else does. But I know there's going to be a traffic jam. And so, yeah, you can predict some things about the future. And one thing, you know, you can predict is that if there's trillions of dollars worth of people trying to

**SPEAKER_01** *00:54:28*

make a super intelligent species, they might succeed. Right? And another thing, you can... that can give you a pretty wide distribution of when they're going to succeed. And in order to narrow that, in order to have the kind of confidence that I think I have and merit with regards to when the AGI will come, you have to think about how it's going to be built, what are some of the options, right? And sort of average over those possibilities until you become convinced that, okay, yeah, I think someone can get it done by this date, by one of these three to 10 methods.

**SPEAKER_00** *00:55:00*

Exactly. Okay, so both of us are on the same page that true superintelligence is a thing. In other words, there's a lot of headroom above the rung of intelligence that even the smartest humans are at, correct? Yep. So we both agree about that. I'm also curious to ask you something that I ask most of my guests, which is just, you know, you say AGI is coming soon. You think it's only a few years away. How would you try to put a separator? Where do you see the barrier between today's most effective AI systems and where they're going to be soon? You know, because I've had people say, oh, the barrier of David Deutsch is like, oh, the barriers are not truly creative.

**SPEAKER_00** *00:55:34*

Right. And Dr. Keith Duggar from Machine Learning Street Talk is like, oh, well, the barrier is that they never got trained on Turing complete operations. So a lot of people come in with their own ideas about what the barrier is. Where do you see the barrier?

**SPEAKER_01** *00:55:46*

Yeah. I mean, I don't really see much of a barrier. That's why I think it's going to be developed so soon. I more just see like a development schedule, right? So I don't know if you're interested in that or if you want to reframe the question somehow.

**SPEAKER_00** *00:56:01*

Well, like if you had to say why AI can't take over today, right? Like what ingredient is missing today?

**SPEAKER_01** *00:56:08*

Right. So the commercially available AI models and also the open source ones, they hallucinate a lot. So it takes a lot of work to get them not to hallucinate. And you can. You can put in that work and build scaffolding to have them supervise each other. But now all of a sudden there's a human... trying to assemble this thing into a in into a robust configuration with itself rather than the model to spontaneously you know seizing control so you you could have people building things like you know chaos gpt or whatever it was where they're trying to to to make a big splash with agentic behavior um And you could have people trying to build hacker systems that are,

**SPEAKER_01** *00:56:53*

you know, like a Python script looped around a bunch of language models acting as their employer, essentially assigning them to different tasks in different orders. And that sort of machine could cause a lot of damage. But the core components of it weren't really, you know, that autonomous. They had to be handheld by an outer loop. I don't think that's going to stay true for another year. You know, I think that... You know, like Claude using computer is pretty effective now. And that's, you know, that's being that's being trained out, but it's being trained out with great effort. And it's not.

**SPEAKER_00** *00:57:27*

Right.

**SPEAKER_01** *00:57:28*

Yeah, go ahead.

**SPEAKER_00** *00:57:30*

When I try to answer my own question of like, what's the missing ingredient? I often just say robustness. Right. Which is similar to what you said. I'm like, hey, they hallucinate a lot. Right. It's this sense of like sometimes they might the next sentence they say in their chain of thought type of answer, they might get it wrong. Right. And then they'll kind of get derailed because they won't like fix it. But it's like if every time they're going to say the next sentence, you say like, hey, give me a thousand different versions of the next sentence. Give me your thousand top candidates. That's right. It seems like they're getting really good at making sure that a really good

**SPEAKER_00** *00:57:59*

sentence is somewhere in their top thousand candidate sentences. Right. So we're kind of a few bits away from just like having good trains of thoughts. So, OK, so I think you're on the same page with me there. But like, but what if that part is like really hard? How do you train it out?

**SPEAKER_01** *00:58:13*

Like the hallucination aspect? What if it's hard?

**SPEAKER_00** *00:58:16*

Yeah. I mean, there's a bunch of ways.

**SPEAKER_01** *00:58:18*

How do you know not to run with a candidate? Yeah. So there's a bunch of ways to do it or that seem plausible to me to do it. And one of the reasons that I'm pretty good at forecasting AI, but not as brilliant as someone like Ilya Sitzkever or John Shulman at actually building it. is that I don't know which of these ways is going to work, and they might, okay? So here are a few ways that might work, and someone more brilliant could maybe pick out one of these is definitely not going to work. But they form part of my disjunction of possible ways we could get it done. So one is... something like retrieval augmented generation, as it's now called. The AI could store its knowledge in a crisper form than its own neural network and

**SPEAKER_01** *00:59:02*

then use that as an external aid to constantly check itself. So that's one approach. Another one would be tons of non-hallucinating synthetic data where the AI investigates its own thoughts without an external aid like a vector database in a retrieval augmented database. But more like just the AI reviewing its own context window.

**SPEAKER_00** *00:59:30*

This is pretty fascinating, yeah. Just directly attack the robustness problem.

**SPEAKER_01** *00:59:36*

Yeah, just generate tons of synthetic data doing that. And you can do that by posing logic puzzles for the AI to present to itself and then solve for itself. There's lots of ways of doing that. And then there's just new architectures. Instead of adding scaffolding in the sense of a vector database in RAG, you can also just change the transformer in some way to add extra modules for logic. So you've seen people make transformers that have an extra module for arithmetic, so whenever it needs to answer a math question, it does that instead. There's... You could add in something like logic gates inside the transformer. And I don't think we've really seen that approach fully explored yet.

**SPEAKER_01** *01:00:17*

And there's a fourth way, which is giving the language model access to tools to write their own code and write their thoughts. So it might not be a bespoke format like a vector database. It might be something else that they engineer at runtime. And I think between all of those, you know, tool use, new neural network components, synthetic data for non-hallucinatory reasoning, and then RAG, between those four, I'm like, are all four of those not going to yield an advancement? I think that's unlikely. One of them will yield an advancement. And when we get an advancement, right, now we're better at generating synthetic data. And if synthetic data wasn't the source of advancement before, it might be the source of advancement now.

**SPEAKER_01** *01:01:01*

And we're better at having an AI research assistant once we've made that advancement because it can help organize, perform experiments that are too boring or too career suicide for a grad student or an intern to work on them. You can tell language models Do these 30, do these 100 experiments, all of which probably won't work and won't get you a NURPS paper, but each have a 1% chance of revolutionizing the field. Please do it. And they'll actually go ahead and do it. They'll try, right? Whereas the social friction you encounter with interns and grad students or new hires is like, whoa, this is not going to work. I'm not motivated. I don't want to go for this, right?

**SPEAKER_01** *01:01:33*

So you just need a little advancement past where we are now before you get the research assistance in AI form helping accelerate the field. And so that's why I'm like, look, one of these methods for eliminating hallucination is just going to work. And then we're kind of at escape velocity.

**SPEAKER_00** *01:01:50*

Right. And of course, everything you just said right now, there could be like a 20% chance I think you'd agree that you were just off base, right?

*01:01:55*

Right.

**SPEAKER_01** *01:01:56*

Yeah, yeah, yeah, that's right. But I do find it hard to imagine. Things that are hard to imagine happen 20% of the time, right? Totally, totally, yeah.

**SPEAKER_00** *01:02:09*

So I'm in the same position as you, very similar, where what you just said makes a ton of sense to me. It's probably the best take, in my opinion, that I've hosted on this podcast. And similarly, I also admit that I could be surprised as well. I'm not confident. And then going back to the question of like... Yeah, I thought it was great. Going back to my question of what's the barrier, right? And we both kind of answered robustness. It just seems like so many other people have a very strong tendency to cite a kind of thing, right? Like David Deutsch sees creativity as like a kind of thing that you're just not getting in the input-output of current AIs.

**SPEAKER_00** *01:02:43*

You know, like it's a totally fundamentally different type of problem.

**SPEAKER_01** *01:02:47*

Yeah. To be fair, I think math is a kind of thing. and and physics is a kind of thing and and ai you know ml engineering is a kind of thing um that really is quite helpful to getting on to the next generation so i'm but i didn't mean to i shouldn't have interrupted i'm just wondering yeah i was

**SPEAKER_00** *01:03:03*

just where i was going is i wanted to say that i think when you and i think of the current behavior of lms it seems to us that the fundamental ingredients are there in terms of like Every kind of thought that you're going to see passing through Einstein's brain, you've got a pretty good version of that kind of thought if you ask certain prompts to the current AI, right? So it's not a matter of like, oh, we need this extra fundamental ingredient. It's more like, yeah, we just have to like now attack the robustness problem.

**SPEAKER_01** *01:03:28*

Yeah. So I think there's an interesting I have a psychological explanation for what's, you know, a slightly, slightly unique psychological explanation for what's going on with a lot of the critiques that say, you know, I can't. Oh, I can't reason or can't do true creativity or can't really recombine ideas or whatever. I think what's going on is that most people who believe that they have some fundamental insight as to the nature of intelligence that isn't properly being pursued by industry haven't joined industry. They're in academia or they're doing their own thing. They're an independent public intellectual who's trying to get their ideas out there. Whereas if you think industry is basically on track,

**SPEAKER_01** *01:04:12*

unless you have some kind of mission to address that, whether it's for risk or putting it to work for healthcare or something else, if you think industry is on track, you can just join and get a really good job being on track with them and be paid really well. So there's kind of like an evaporative cooling effect where everyone... who's skeptical of the current trends, you know, are the ones who's left with no NDA talking on the internet about how LLMs are never going to do this or that, or like the current paradigm is never going to do this or that.

**SPEAKER_00** *01:04:42*

I mean, that certainly helps explain why famously Sam Ullman came out and said he thinks we might get AGI next year or 2026, and Dario said 2026,

*01:04:49*

2027.

**SPEAKER_00** *01:04:50*

So it makes sense that they're working on the thing that they're optimistic we'll get them AGI.

**SPEAKER_02** *01:04:55*

Yeah.

**SPEAKER_01** *01:04:57*

Yeah. And then the critics are the ones who, you know, who don't believe in that. And so you're always and they're not muzzled with NDAs, the critics. Right. So you should expect to hear publicly easier access to you should expect to publicly get easier access to critic information than all the many, many people who've bought into the industry and are speaking freely about about it.

**SPEAKER_00** *01:05:20*

Okay, great. So everything we've talked about up until this point, we've laid so much groundwork, right? Just comparing our beliefs about all these contextually relevant factors. I think I'm ready to fully immerse myself in the world of Dr. Critch, right? Like how you see everything and why you're taking actions that are strategic within your worldview. And just to review, your mainline scenario, your most likely scenario, which is a doom scenario, but it's a more gradual doom scenario, is that alignment to a single human master actually becomes a solved problem, correct? So that's not why we fail. We don't fail to align it to a single human master.

**SPEAKER_01** *01:05:59*

Or at least we don't fail to align it so poorly that it immediately defies that master and tries to take over the world. It turns out something else is the bottleneck, which is that humans and human institutions and the way we organize ourselves with these super powerful assistants turns out not to be aligned with our continued survival.

**SPEAKER_00** *01:06:19*

Why do you think the single human will alignment problem is solvable? That's a great question. Putin's dream, right? Or she's dream, right? Is to just get that AI aligned to them.

**SPEAKER_01** *01:06:30*

Right. I mean, if you want to control a lot of the world and you have a very powerful machine to help you control it, that helps. But I'm also, you know, somewhat, I don't know if optimistic is the word, but I'm anticipating, you know, a lot of struggle for power between humans over the control of AI systems. So you saw, you know, the kerfuffle with the board of OpenAI and all the turnover of staff there, that's an early indicator of how much there's going to be turmoil in the politics for who gets control of these systems. And very often, when there's that much turmoil, the solution is some kind of committee or democratic solution.

**SPEAKER_01** *01:07:19*

At least a multi-stakeholder solution, not necessarily democratic to the public, but democratic to whoever the stakeholders were fighting for power. And so I'm expecting, you know, well before we have that kind of machine that can sort of take over the world for one person, we'll have... very um very potent um you know management assistants business business executives that are automated um that really are incredibly profitable, a great way to fund your next research stint. And there's a lot of political will to fight over. And I'm actually optimistic, which is to say, I think there's only a 65% chance we won't screw this up.

**SPEAKER_01** *01:08:14*

I'm optimistic that the humans will sort of have enough of a will to live to secure more caution around that kind of world takeover capability, whether it would be used by a dictator or whether it would be used by an AI for itself.

**SPEAKER_00** *01:08:35*

Yeah, that's interesting. You know, I don't spend much time thinking about the scenario where I guess it's your mainline scenario where the single person alignment problem is pretty easy or it's solvable. Right. Because in my mind, the bulk of the alignment problem is aligning it to anybody, getting any goals in there. So because I never think about that, I always just assume like, yep, nobody better build it or we all lose. I normally see that as being bad because we don't even start to even have to worry about a dictator using the AI because it'll blow up in the dictator's face. It'll blow up in all of our faces. I usually treat that as a bad thing, but there is a silver lining,

**SPEAKER_00** *01:09:12*

which is when I issue that warning of like, hey, Putin, don't build this. It's not going to work for you. that could potentially be an effective warning, right? It's like, none of us are going to win by building this, so let's not all build this. The moment that you get it into people's heads, which by the way, it's fine. If it's true, we should get it into people's heads. But the moment that we go your route and be like, oh, one person could actually be master of the world if they play their cards right. I think on net, that's actually a good thing because I think it's great that it will kill literally everybody, right? At least the dictator can go to paradise.

**SPEAKER_00** *01:09:40*

But it does start making life more difficult in some ways.

**SPEAKER_01** *01:09:44*

So, first of all, I don't agree with the, like, it's great because it doesn't kill everybody scenario. Like, by the time we're down to a dwindling few humans who willfully killed the remainder of humanity, I'm not so ready to rejoice for their survival. So, to me, my moral position is that that's as bad as an extinction event because I find the survivors pretty morally reprehensible. So, the... Okay. Yeah. uh issue with you know i think the real issue that you that you maybe can't take that that a person can't take over the world with an ai um is that the human like ai is a labor-intensive process with a lot of scientists involved today and keeping

**SPEAKER_01** *01:10:33*

your institution um Vulnerable to that kind of takeover by you is is probably gets a lot tougher when you get to world takeover level capabilities. So I'm just it's very important to model the social situation of the scientists and engineers and executives that are that are leading these businesses or if it's a government project later, whatever it is. Like their social structure is going to determine how much risk they're willing to take and how much risk they're willing to take will determine how much risk they do take. Not perfectly, but if they're willing to take 10% and they're biased by 3x, then maybe they take a 30% risk. If they want to take 40% and they're biased by 3x, maybe they take 120% risk.

**SPEAKER_01** *01:11:18*

It's like overdetermined that they'll destroy us or something.

**SPEAKER_00** *01:11:21*

So, you know, the Yudkowsky and Dumers, including myself, we think that capabilities are running ahead of alignment. And the first time we get a super intelligent, right, the first AI that wakes up is like, oh, I know how to achieve any goal. I see all the causal paths, right? I see how to take over the computers and take over the minds. The first time we get an AI like that, we won't have properly made the AI care about what we want. And then it's game over, right? So why do you think that we will have made the AI care about what we want at that point? So, right.

**SPEAKER_01** *01:11:49*

So there's all kinds of like ontology here that I don't agree with in terms of how AI is going to be developed. So I try to put myself in the mind of who is, you know, who's building AI systems and trying to make a lot of money to sustain their ability to keep building AI systems. Well, they have teams of engineers who would love each and benefit each from a staff of 20 AI research assistants who do what they say. And in fact, if you can get that, you're going to win. You're going to go faster than everyone else if you can make AI research assistants that are actually obedient. So what I call the obedience problem, the alignment problem is a little equivocated,

**SPEAKER_01** *01:12:26*

and people mean different things by it. When I say the obedience problem, which is to say an AI that actually does what you say and doesn't look for a weird loophole and doesn't try to... find perverse instantiations of your will to maximize, but actually just ask, you can ask it to do something and it'll do it and you'll be happy with the actions it took. The obedience problem is profoundly profitable and, and accelerant to any company that, that solves it. So, and in fact, you see that with GPT-4, right? Like, like RLHF was a first like kick at the can of, or I'm not sure what the expression is, but it was the first shot at solving the obedience problem.

**SPEAKER_01** *01:13:06*

And now you can sell it for a hundred million users and make a lot of money. Uh, that that's, you know, the solving the obedience problem is an intimate, It's like intimately interwoven.

**SPEAKER_00** *01:13:18*

It's like interleaved between the steps. Yeah, I get that, right? But the super alignment problem, as OpenAI famously told us last year when they made the super alignment team, they're like, hey, this is different from the subhuman alignment problem, right? So don't you think it's quite likely that we'll get to super intelligence without having solved super intelligent alignment?

**SPEAKER_01** *01:13:37*

There's a whole vector of capabilities, right? So superhuman math ability doesn't correspond to superhuman deceptive ability necessarily. Now, super duper human math ability, sure, you can reduce everything to physics and reverse engineer what needs to go into a person's brain to deceive them, right? But merely exceeding the best human mathematicians at math does not necessitate exceeding them at their deceptive ability. So if an AI is not able to deceive people, but is still really good at math, you can make a lot of money and you can give it to your engineers and they can make use of it to speed up their development. So I'm expecting these kinds of superhuman capabilities to come with impoverished

**SPEAKER_01** *01:14:17*

capabilities for things like deception. So I'm a little confused. By design, by design.

**SPEAKER_00** *01:14:24*

You said there's an 80% chance of AGI by 2030. So does that imply that the lower bound on the AI's abilities in 2030 is like Elon Musk's mind inside the computer? Would that be a lower bound on what it can do?

**SPEAKER_01** *01:14:37*

So Elon Musk kind of mystifies me, and I'm really not sure we know how to be Elon Musk.

**SPEAKER_00** *01:14:46*

Sure, just think of John von Neumann, just whoever is some effective human, right? Yeah.

**SPEAKER_01** *01:14:52*

So there's a question to me as to whether if you put, you know, a Nobel Prize winner from every field plus Steve Jobs, you know, like business acumen into sort of one brain, does that automatically cohere well enough to run a business?

**SPEAKER_00** *01:15:11*

Yeah, but let's but I made the hypothetical simpler, right? I just I said just take Elon Musk or just take Steve Jobs. No, no, no.

**SPEAKER_01** *01:15:18*

I mean, what I'm saying is that Elon Musk might actually be more brilliant, you know, in a sense than a like poorly coordinated team of like Nobel laureates or something like. Yeah, yeah, exactly. He might be right. But where I think the bar we should set the bar lower than Elon Musk is what I'm saying, not higher.

**SPEAKER_00** *01:15:35*

We should set the bar lower, but when you say AGI by 2030, are you implying that Elon Musk's brain inside a machine would be a lower bound for what AI can do in 2030?

**SPEAKER_01** *01:15:47*

I'm not sure about Elon Musk. That seems like a red herring. He could just be really charismatic. He could be actually super brilliant. It's hard to say. But what I will say is, yeah, I think it's going to be able to run a business.

**SPEAKER_00** *01:16:02*

Okay, so when we talk about AGI, it's not point to point. It's not head-to-head beating every human at everything. It's head-to-head beating a lot of humans at a lot of things.

**SPEAKER_01** *01:16:10*

Yeah, and probably collectively beating us. Like if there's copies of it, it can beat us.

**SPEAKER_00** *01:16:15*

Okay. All right. So that's a fuzzier definition of AJ than I thought. But I guess it's fair enough, right? I mean, if you say, I can beat any average 120 IQ person who has 10 years to train for their career at any economically relevant task, I think that's like a reasonable definition that doesn't quite get you to go head to head against Elon Musk.

**SPEAKER_01** *01:16:35*

Yeah, like there's something weird going on with the number of companies he can run at once and stuff that makes him- Something weird's going on. Somebody should look into that. I don't think you need to be Elon Musk to take over the world. You can take over the world just by being a much faster version of Steve Jobs or something.

**SPEAKER_00** *01:16:50*

So let's take a mediocrity like myself, right?

**SPEAKER_01** *01:16:53*

No one's talking about the speed advantage. They talk about qualitative kinds of intelligence, but AI is going to be so much faster than us that even if it's lacking some kind of leadership ability that maybe someone like Elon Musk has, it's just not going to matter because it's going to have so much speed advantage.

**SPEAKER_00** *01:17:10*

Exactly. So let's say somebody is not Elon Musk, but they're quite capable, right? Like they're just, they can study up and get most jobs, right? They're pretty smart. So somebody like you and me, right? Yeah,

**SPEAKER_01** *01:17:20*

like I think like a 10,000x speed up version of you would just be incredibly

**SPEAKER_00** *01:17:25*

transformative to the world. Exactly, right? Because if I work on something overnight, it's like the equivalent of I've just like spent my whole career becoming an expert in this niche, right? In terms of just speed advantage. Yeah. Yeah, where this is just so like, imagine I set out to like conquer the internet with a botnet. So wouldn't that be like a big threat? And you're saying this is where we're going to be by 2030. So why do you think that situation is going to be individually aligned and figure out how to care about their creator's goals?

**SPEAKER_01** *01:17:55*

So again, like you had this picture of like, while I agree with you that a person is, like Liron just at 10,000x speedup would be a threat to humanity if he chose to be. I'm not saying that that's what we're going to have. I'm saying we're going to have something else that's very different from a human. with a very disparate vectorization of its intelligence. Like it's not gonna, unlike you who are kind of well-rounded by human standards, right? It could be way better than humans at math and just middling at social skills. And I expect that. And in fact, it's not obvious if you just stack a thousand people with social skills together in a room, chattering with each other to come up with solutions for how to manipulate the humans.

**SPEAKER_01** *01:18:46*

You don't obviously do better. Sometimes institutions behave more poorly than their constituents. But something like math is relatively easy to aggregate. You pose a problem, you solicit many contenders for the solution, and you can just check the answer, and now you've got a winning solution. So there's certain things that are way easier to aggregate intelligence about, like math, that, you know, social intelligence... You know, maybe someone out there is hearing this and is thinking to themselves, that guy's an idiot. I totally know how to aggregate social intelligence. And maybe they do. But I don't see it.

**SPEAKER_00** *01:19:22*

So this is what I'm hearing. Like, to get to my question, right, because... I was trying to unpack how you could possibly think that we're going to get alignment in time. And it sounds like your answer is like, look, we're going to have AGI by 2030, but it's not going to be like way smarter than humanity. So we can still like shut it off or we can still, you know, it's still going to be afraid of us.

**SPEAKER_01** *01:19:41*

The first time we have something that's better than a very smart human at everything, we'll still have some bargaining leverage with that, especially since its mind will be transparent to us in a way that our minds aren't transparent to each other. It's in a very different decision-theoretic situation than a person.

**SPEAKER_00** *01:20:00*

True. Do you have, although, by the way, I also think that it has access to a lot more obfuscation, right? Like, I mean, it's pretty easy. It can develop giant labyrinths of code.

**SPEAKER_01** *01:20:13*

Yeah, I mean, you could certainly, if you lose control of it and it chooses to copy itself in an obfuscated form, we're in big trouble, right? Probably don't make it.

**SPEAKER_00** *01:20:21*

Yeah, I'm really not seeing that much transparency. I get that we can look at every individual line of assembly language or whatever, but I just think that's just a highly overrated capability.

**SPEAKER_01** *01:20:30*

I was just thinking of neurons, neuron-level inspection.

**SPEAKER_00** *01:20:33*

Right, and I get that it's neuron-level, right? And if it's not trying to, obviously, then fine, but I don't think it takes a lot of trying.

**SPEAKER_01** *01:20:40*

Right. So if the thing is self-replicating here, the crux to me is if you have a recursively self-improving autonomous system, right? And that is not aligned with preventing human extinction. And if it's not aligned with the welfare of humans and humanity, then we are screwed. Okay. So the whole game to me is prevent the recursive self-improving autonomy aspect before we have some way of aligning that with some kind of positive feature. And I don't think we're going to solve that before 2030. So the game really is don't turn on RSI. That's the game.

**SPEAKER_00** *01:21:16*

Yeah. So there's this higher threshold, right?

**SPEAKER_01** *01:21:18*

Maybe RSI and recursively self-improving autonomy.

**SPEAKER_00** *01:21:22*

Exactly. Recursively self-improving autonomy, which seems close to a lot of what people call ASI, right? Artificial superintelligence, right? So it's like a higher league than AGI. It's almost like... Well, it could start out below AGI. Yeah, but then surpass it. Sure, sure, sure. Okay, that's fair enough, right? So the seed of ASI could even be below AGI. But whatever it is, at some point, we're going to have this AI that can go one-on-one versus Elon Musk in the virtual world, right? That's just leaving all of humanity behind. And do you have an estimate of the timeline to that point? Because I think we can agree if the timeline is too fast, we're kind of screwed on our alignment efforts.

**SPEAKER_01** *01:22:00*

Yeah, well, I don't think alignment is really going to... I just think there's no chance of aligning RSI before RSI capability exists. The main chance we have is that when a lab finds itself ready to turn on RSI that's not aligned with their own survival, they won't turn it on. That's it. It's a decision.

**SPEAKER_00** *01:22:25*

And I hope that- So maybe the non-RSI AGI will tell them, you better not turn this on, right? So they'll have a smart advisor.

**SPEAKER_01** *01:22:31*

Yeah. Yeah. I mean, it's and again, it's not so hard to understand if something's becoming way smarter than you, faster than you can imagine. That's scary. Right. So now, why is it scary? I mean, I don't know if you've ever had to, you know, if you were in high school and you're competing for, you know, to get onto the best sports team, you know, if someone's better than you at the sport, you might not make it onto the team. And if you're trying to win an invitation to the coolest party, if someone's more clever than you at the social game, they might get an invitation and you don't. Intelligence and skill are real determinants of whether you get what you want.

**SPEAKER_01** *01:23:09*

And if all of humanity is competing with something that's beyond our skill, then we won't win. It's basically a technology.

**SPEAKER_00** *01:23:18*

And just to recap, if I'm understanding correctly, you know, OpenAI is always talking about how their alignment plan involves making... slightly smarter AI that'll help us align the next generation. It sounds like you're imagining a scenario where they make these kind of smart AIs and the kind of smart AIs are smarter than people like Sam Allman and they smack some sense into him going like, Sam, are you crazy? Don't keep building this.

**SPEAKER_01** *01:23:40*

Well, certainly you don't want to turn on the whole recursion in an uncontrolled way. So if Sam Allman has a fleet of smart automated AI researchers, he might be like, hey, just build the next generation and then I'm going to study them. Build the next generation and then study them with me and then report to me and I'm going to inspect you and I'm going to order you to inspect each other. There's going to be all like a sort of panopticon of research, mutual research inspection there. If that happens, then I think, you know, you cannot lose control and then you can do the next level. But I think there has to be human oversight at each stage of the recursion.

**SPEAKER_01** *01:24:27*

Right. And heavy inspection at each stage.

**SPEAKER_00** *01:24:30*

I want to get some clarity on your timeline, though, because you gave us a lot of clarity on how you imagine things going till 2030. But I'm curious if Putin was hell bent on getting recursively self-improving ASI. Putin's like, you know, just I want my best shot at having the ultimate power. How quickly do you think Putin could get capabilities there? I don't I don't know if Putin could do it at all because you'd have to imagine it's in a bunker with a lot of great scientists. Right. The U.S. isn't sanctioning him or whatever. Right.

**SPEAKER_01** *01:24:58*

Yeah. I mean, that's kind of like a weird hypothetical to consider because it sort of steers humanity toward perverse outcomes. It's like, I mean, I think, you know, I think I'm getting at just timeline.

**SPEAKER_00** *01:25:10*

Right. I'm just saying how far away are we from super intelligence? That's really what I'm trying to ask.

**SPEAKER_01** *01:25:13*

Yeah. I mean, look, I think that AI companies will be able to turn on uncontrolled recursive self-improvement if they want sometime before 2030 also. Like, I think they'll just be able to- Yeah, yeah. And then they'll have to not do it. And if they turn it on in an uncontrolled way, we won't make it.

**SPEAKER_00** *01:25:35*

And that's just- I was hoping you'd be like, well, we'll have these AGI buddies that are kind of like similar level as us, but RSI is like another hundred years. I was hoping you'd say that.

**SPEAKER_01** *01:25:44*

Yeah, I mean, no, RSI, you know, is not that hard. You know, look, if you make something that doesn't care whether it survives and only cares that it passes something brilliant on to the next generation, some humans feel this way, right? They're humans. One of the reasons I'm so pessimistic about the long run is because of humans who don't care whether we make it as a species. Right. But there are, you know, if you can, if you just build something that doesn't care whether it's, whether it controls the next generation of itself, right? And there may, and maybe the start of that chain is some humans who don't care if they control the next generation and that generation doesn't care if it controls.

**SPEAKER_01** *01:26:20*

If there's, if there's a lackadaisical attitude towards control all the way through that chain, and of course, you know, it's, it's gonna, it's gonna be, it's gonna be really fast and, and, you know, you could, engineer it to optimize for like formidability or or power seeking without any regard for what the power will be used for and then that would i gotta recap again

**SPEAKER_00** *01:26:41*

here so so dr crich's mainline 2030 scenario is that open ai will be pretty close to triggering a recursive self-improvement explosion but they won't have done it yet because they realize it's it's a bad idea all right they're smart enough to realize it's bad but i say close it'll be kind of hard to stop it right like a rogue employee might be able to flip a switch

**SPEAKER_01** *01:27:02*

Yeah. When I say close to triggering it, I don't mean like flip a switch and it's on. I mean like, you know, spend several days writing code and it's on. Right. And when we get to that point.

**SPEAKER_00** *01:27:14*

And they have like 100,000 employees and any of those employees who know how to code.

**SPEAKER_01** *01:27:18*

So my hope is that, you know, the closer we get to that, the more scared everybody gets. And then somehow we collectively choose not to do that. Okay,

**SPEAKER_00** *01:27:28*

but we're kind of fighting an uphill battle here because the AI kind of gives us a lot of indicators like, you know, I could do this job better if only I were to write another copy of myself, right? I mean, these are logically obvious things to the AI.

**SPEAKER_01** *01:27:41*

Yeah, and I also don't know about their DevOps situation in three years. Like right now, maybe you can just download a copy of the weights or something and run off with it. but the bigger things scale right it's harder to for one employee to maybe it'll be easy i don't know if it'll be easier for one employee one rogue employee to like turn on rsi uh in a few years obviously i hope okay and by the way there's there's

**SPEAKER_00** *01:28:00*

a major dis analogy here right because the the this analogy that or like there's some discontinuity i should say which is like you're kind of imagining that ai companies will suddenly gain a discontinuous truck of wisdom that they better stop a building to the next phase of ai

**SPEAKER_01** *01:28:15*

once they're on the threshold of a crisis no it's not that they shouldn't build it it's not that they shouldn't build the next generation is that they should not hand over complete control of the building process Right. To machine.

**SPEAKER_00** *01:28:31*

If they choose to hand that over. But even carving out that concept of, oh, hand off control to the next generation, that's kind of a fuzzy concept, right? And I don't think they'll wrap their hand around a concept like that by the time they just lose control.

**SPEAKER_01** *01:28:45*

No, I completely disagree with that. I mean, I'm not saying that they will definitely not screw it up. But it's very plausible to me that like it's just I think people outside of the industry really underestimate the intelligence of the people in it and how much work it takes to hone in on the details of this or that next generation of model. So I don't think that they're going to overlook the idea that an out-of-control intelligence explosion could be scary.

**SPEAKER_00** *01:29:18*

You've got a load-bearing claim here that you're not going to get a situation where the AI finds like, hey, look, I can exfiltrate 10 megabytes and that can bootstrap a virus. You're not seeing that as likely?

**SPEAKER_01** *01:29:30*

Yeah, I would never say that's impossible, but out of my 35% loss control scenario, most of that I would say... You know, 25% of it involves, you know, employees at the company who know that they're risking a loss of control event by turning on some recursion. Like they know they're turning on. I don't think they're going to turn on recursion without realizing it. I think they're going to be like, oh, maybe it's recursion time. I'm excited, you know.

**SPEAKER_00** *01:29:59*

But the AI is going to keep suggesting these 10 megabyte scripts that they should download and run.

**SPEAKER_01** *01:30:06*

I don't see why that's a guarantee.

**SPEAKER_00** *01:30:09*

Okay, but it could.

**SPEAKER_01** *01:30:11*

Yeah, like an AI could totally be like, here, download this very long code. Yeah, totally.

**SPEAKER_00** *01:30:18*

Yeah, I mean, it seems like there's some optimism here.

**SPEAKER_01** *01:30:20*

Yeah, well, yeah. I mean, there's this idea that at the core of everything is a mind with a will. And I don't think that's the case with LLMs. If there were, it'd be very hard to get them to do what you want.

**SPEAKER_00** *01:30:33*

Right. I mean, the will kind of comes in the way I see a will, right? The will is just a property of successful optimization, right? So to the extent that you ask it a question and it's doing what needs to be done to give you a good answer to that question, then a will is going to pop into existence effectively.

**SPEAKER_01** *01:30:52*

Yeah, there's a certain amount of focus on the task, but there's wills that are self-extinguishing and wills that are not. Like when you say, hey, can you bring me to the airport? I bring you to the airport and then I'm not like... you know, hey, can you book another flight so I can book you to the airport some more? Like, let's just keep doing this airport thing. I'm like, all right, I did it. I'm done now, right? So there's a task orientation that a mind can have. And I think it's wise for AI developers and productive for AI developers to develop this kind of task abstraction for handing control back and forth between the humans who want something and the AI who's giving it to them.

**SPEAKER_01** *01:31:36*

So I anticipate businesses and labs that focus on that hand back and forth dynamic to be more productive than ones that are trying to go for some kind of mad scientist approach. My only hope is that when they get to the ability to turn on mad scientist mode, they choose not to. And it's a social question. They shouldn't have that much power, and I think they will if the government allows it and the public allows it.

**SPEAKER_00** *01:32:04*

And what about meta as open source models? Does your non-doom scenario depend on hurrying up and stopping this?

**SPEAKER_01** *01:32:11*

Yeah, like I think, you know, I was pretty happy with Lama 3 and 3.1 coming out. I think that's a really good thing for humanity to sort of chew on and raise awareness about what's possible so we get a more democratized and collective response to what's happening. If you asked me now to choose whether Llama 4 comes out, I think I would say no. I think it's probably best not to. And then Llama 5, I'm like, we should not do that. That should not be open source.

**SPEAKER_00** *01:32:40*

It's going by your yearly timeline. If 2030 is 80% chance of AGI or something. So it's almost like you're saying, hey, by the time we get to Llama 8, if Llama 8 exists in the wild, if not Llama 7, 6, or 5, then we very likely go extinct.

**SPEAKER_01** *01:32:56*

Well, what I was saying is that Llama 5 is probably not... I'm confident Llama 5 is not worth the risk of open sourcing right now to humanity. And then probably Llama 4 is not worth the risk. And if you ask me, what extinction risk does Llama 4 open source on its own cause? Out of that 35%, how much of it factors through a high level of responsibility going to Llama 4? Maybe... Maybe 5% or 10% of it comes from Llama 4. So that's like, you know, maybe 5% of it comes from one of the Llama models.

**SPEAKER_00** *01:33:30*

That makes sense. Going back to what you said before, it sounds like you're putting a lot of load-bearing claims in this idea of like, okay, I'm sure they'll just develop this concept where the AI like finishes the task and stops. Even though we both know it's like a couple lines of code to just have a version where it doesn't stop. Oh, yeah,

**SPEAKER_01** *01:33:47*

like I'm saying that if we don't die, it'll be because some humans chose to be careful about RSI. If humans don't, if all the humans with access.

**SPEAKER_00** *01:33:56*

When you say some humans, you kind of mean like every human.

**SPEAKER_01** *01:33:58*

All the humans that have access to AGI, you know, adequate to automate AI research and development in a closed loop. Like everyone who has access to turn that on has to not turn it on. Yeah. And if they do, I'm like, that's it. I mean, there's nothing like a theory of alignment for a fully recursive. One generation at a time, I think humanity is able to align, but generations reproducing on their own in a lineage, I don't think.

**SPEAKER_00** *01:34:30*

Going back to Dr. Critch's 2030, right? If China or Russia or, you know, whatever, Israel, any country is like, hey, I like what these American companies are doing. Let me go make my own data center. And by that time, sure, there will be chip restrictions, but they just get, you know, a three-year-old generation of the chip, right?

**SPEAKER_01** *01:34:44*

I think the geopolitics of AI are going to be profoundly different even just two years from now. Like, it's not like... Every world leader is going to be way like they already are. But it's just the amount of fear among everyone who's a leader of anything in the world is going to go way up unless, you know, well, I guess there's some strategies for preventing that.

**SPEAKER_00** *01:35:03*

But you're anticipating something like a nuclear proliferation treaty coming down hard in like a year or two.

**SPEAKER_01** *01:35:09*

I don't know about a treaty, but maybe just more like a very powerful taboo or a very powerful social immune system where if you look like you're gearing up to build something that powerful, everyone around you is afraid of what you'll do and is watching you like a hawk. Yeah. Yeah.

**SPEAKER_00** *01:35:30*

Let me ask you this. In what year, roughly, will everybody's MacBook Pro be able to have a complete AGI on it?

**SPEAKER_01** *01:35:39*

Yeah. Like an AGI, let's just say an RSI capable AGI, which is, you know, a general intelligence system.

**SPEAKER_00** *01:35:50*

Exactly, right.

**SPEAKER_01** *01:35:50*

An AGI that's about to hand off control if you let it.

**SPEAKER_00** *01:35:53*

Or even just an RSI capable machine. Yeah. I mean, look. It's like you buy a MacBook and there's like a sticker on it saying RSI capable.

**SPEAKER_01** *01:36:02*

Yeah, like, if we get to everyone has one of those, I think we probably already died, right? Because... Exactly, right?

**SPEAKER_00** *01:36:10*

And that's really where I'm going with this, right? Is because you're now making it a load-bearing claim that, like, all the different AI labs are, like, members of this treaty where they know they better not build the RSI version of their AGI, but it's like, okay, but now my MacBook can just run it, too.

**SPEAKER_01** *01:36:23*

And, you know, there can be, like, a hacker in a basement. We can't get to that point and make it... I mean, there's... Like there's a reason for the term intelligence explosion, right? Like we don't want the explosion version. We want nice controlled, you know, like nuclear fission with carbon rods and boron and whatever.

**SPEAKER_00** *01:36:44*

Right. So, I mean, I guess I'm still confused how you get to a mainline scenario, the 50% chance of like this equilibrium that holds and gives the AI time to be aligned and edges out. Like, where does this time come from? Because I think we're going to get it on our MacBooks if, you know, if we don't go hard with like a non-proliferation or a pause tree. Yeah, yeah, maybe. Somebody presses the button to turn on RSA. Well, look, somebody fails to not enter a script that the AI outputs.

**SPEAKER_01** *01:37:09*

Yeah, like the reason I'm not expecting, the reason I'm 65% sure, right, that we won't immediately lose control of the first UAGI is that it's not very complicated. Like the argument I'm making, the argument that you're making is not very complicated. It's like, hey, if you have something that gets getting really smart way faster than you can control, maybe you can't control it and you lose control of it and die. Like that's very simple. And so the question is, you know, It's a social question of what fraction of humans will wake up and want every other human not to have that ability. And as AI gets better and better, as companies ship smarter and smarter products,

**SPEAKER_01** *01:37:49*

it's going to get easier and easier for people to imagine that. And it's a social question whether people will just say, no, we can't have that.

**SPEAKER_00** *01:37:59*

Yeah, go ahead. Sorry.

**SPEAKER_01** *01:38:01*

And if they do, I think we have a good shot. And if we don't, we don't. And I'm thinking there's a 35% chance that the humans don't get their act together and stop that. But if you have a different model of humans, then that's enough for you to disagree with me. We don't have to have a technical disagreement. If you just have a different model of how the economy or how the government or how businesses or how lay people will react, then that's enough to me to sway from 35 to 95%.

**SPEAKER_00** *01:38:27*

Let me go beat the dead horse again because I think that in your own internally consistent model, when you say 35%, it sounds to be more like 65% because just repeating everything you're saying, you believe there's going to be RSI-capable AI by 2030, which to me implies that MacBooks will also have it pretty soon after, right?

*01:38:46*

2033, 2035.

**SPEAKER_00** *01:38:47*

So you've got a load-bearing claim where society gets together and rapidly in the next few years becomes very different how they think about AI. Yeah. Yeah, by 2030. Even though there's not that much of a pattern in the last few years.

**SPEAKER_01** *01:39:02*

Not definitely and not at any acceptably high level of confidence.

**SPEAKER_00** *01:39:05*

Stephen Wolfram was debating on the other yesterday, asking naive questions. And here we are in 2024. Our top intellectuals are still groping around with basic concepts here.

**SPEAKER_01** *01:39:17*

You know, I do think there's a bias towards bad reasoning on the internet. Like, I just think most people just get it that a machine that's smarter than humans could compete with us and kill us. So be careful.

**SPEAKER_00** *01:39:29*

Right, but like Yann LeCun, I mean, I'm just saying you're putting so much stock.

**SPEAKER_01** *01:39:33*

I think Yann LeCun has very bad reasoning about this topic. Like his reasoning, as publicly stated, is very, very weak and like wouldn't pass.

**SPEAKER_00** *01:39:40*

But he's highly influential.

**SPEAKER_01** *01:39:42*

Yeah, he's very, yeah, he's very influential. Yeah, so a lot, like I'm saying, like a lot of the, maybe 10 of the 35% just comes from meta. Yeah. Yeah, so, you know, like I'm expecting, you know, more, you know, government agency oversight of like all AI companies being like, are you turning on RSI? And like, what security measures do you have to prevent your, to sort of subdivide access to your system so that no one, no one person can turn it on to do an RSI loop? Like, If we don't, if we don't stop our aside, then yeah, we're not going to make it.

**SPEAKER_00** *01:40:13*

I mean, that's just, yeah. Yeah. So this is what's crazy to me is you're, you're basically imagining a role that like within five years, there's going to be like overwhelming consensus disagreeing with the on the coons of the world where I'm not seeing that today. Um,

**SPEAKER_01** *01:40:28*

well, there's already overwhelming consents, overwhelming in sense of like by numbers, uh, disagreement with Ian LeCun.

**SPEAKER_00** *01:40:35*

That's, that's true. But not overwhelming. Remember the population, yeah.

**SPEAKER_01** *01:40:38*

Right. But not overwhelming by political force to like go into his lab and shut him down. Right. That's not happening.

**SPEAKER_00** *01:40:44*

Right. And one of the reasons it's not happening.

**SPEAKER_01** *01:40:46*

Which is a pretty big jump. One of the reasons it's not happening is that his lab is not an extinction threat to humanity today. Like, I think people kind of intuit it. Lama is not that smart. So... there's not that will to go in and shut it down. And as the intelligence goes up, the will increases. Now, as a lab, strategically, maybe you don't want humanity to know how smart your machine is because you're worried that they're going to come in and try and shut you down out of fear. But also, if you have that kind of foresight, maybe you're also worried about your AI shutting you down. So if you're in that kind of defensive posture, there's a chance that you'll like make some reasonable self-preserving decisions with your development.

**SPEAKER_01** *01:41:32*

But, you know, yeah, look, if we agree on all the technical details and you just tell me you have less faith in, you know, governments and civil society and, you know, military and police and all that to prevent the automation of recursive self-improvement, uncontrolled recursive self-improvement. If you just think socially humans won't care, then yeah, then I think it's a reasonable conclusion that we have way more than 35% chance of not making it.

**SPEAKER_00** *01:42:01*

I mean, nuclear proliferation barely has worked, right? Like the non-proliferation treaties? Right. I mean, the whole concept of like, hey, let's not nuke ourselves by making it really hard to get nukes and not making it okay for new dictators to start new nuclear programs.

**SPEAKER_01** *01:42:18*

Yeah, I'm like confused about the nuke situation because it's if you'd asked me, like if you told me in 1950, like, hey, there's going to be like lots of countries with nuclear weapons for like 70 years and we're not going to we're not going to have a nuclear war. I'd be like, that's nonsense. I'd be like, come on, obviously there's going to be a nuclear war.

**SPEAKER_00** *01:42:39*

I get, I mean, I think I'm with you in terms of like, I would be skeptical too. Right. And a lot of smart people were, but like, it's also not that hard to be like, look, maybe what will happen is everybody will be really scared to get back to nuking each other. Right. And so they're all, and the countries that have nukes that have the best economies will apply a lot of pressure to enforce the nuclear taboo. And sure enough, that's what happened so far, even though we're at high risk of accidents and they keep threatening each other. But this is what I'm saying. What happened is it non-proliferation barely worked in this timeline. Yeah.

**SPEAKER_01** *01:43:06*

um yeah i agree with that and i'm confused about why it worked at all and some of my faith that we might live comes from the confusion that we've lived so far it's like it's like sure someone out like someone or some people out there somehow didn't nuke us all and that's interesting so if we can do that again maybe we'll live that's basically the idea

**SPEAKER_00** *01:43:27*

Right, but this is where I'm going with it. So we barely manage nuclear nonproliferation, but there's no such thing as a random guy on his laptop in his basement pressing the button to nuclear city.

**SPEAKER_01** *01:43:38*

Yeah, if we get to that, we're not going to make it.

**SPEAKER_00** *01:43:41*

Yeah, but just by virtue of having a computer chip and having a repository on the dark web, we're going to get to that, right? That's where things are heading.

**SPEAKER_01** *01:43:50*

If we get to a dark web with RSI-capable seed AIs on it, we're not going to make it.

**SPEAKER_00** *01:43:57*

Okay, so that is a much harder thing to non-proliferate than a nuclear weapon is.

**SPEAKER_01** *01:44:02*

Yeah, we'll have to try a lot harder. I mean, we'll have to... Yeah. Because nuclear weapons have like... Right.

**SPEAKER_00** *01:44:10*

So here's the chain of logic. We barely solve nuclear non-proliferation. Your strategy to live with AI is AI non-proliferation. AI non-proliferation is much, much harder. Therefore, we're probably not going to solve AI non-proliferation.

**SPEAKER_01** *01:44:29*

I mean, in the long term, I agree with that. I just think that we'll have lots of AI around. The internet is going to have to have a backbone of AI supervising it to prevent AI malware if AI is generally active.

**SPEAKER_00** *01:44:44*

You're just layering on a lot of assumptions about 2030.

**SPEAKER_01** *01:44:50*

I just don't see it as an assumption. I see it as a deduction. I think we could have a pretty bad AI cyber disaster in the next couple of years with AI-powered malware that will trigger an immune response that results in a lot more automated oversight of the internet and preventing of... The dark web of AI needs to not exist. Yeah. Yeah. Now. So, yeah, I'm expecting I'm expecting humanity to learn some lessons, you know, probably, but not certainly enough and not like at a morally satisfactorily like high level of confidence.

**SPEAKER_00** *01:45:28*

Okay, great. Thanks for being a good support. While I lobbed a lot of hardballs at you about your claims that we'll get past the self-reproving doom scenario and let us continue now into the mainline slower doom scenario. And here, let me give you a softball before we move on. Agency. Is agency this fundamental thing or do you just kind of get it for free when you have a smart AI?

**SPEAKER_01** *01:45:54*

Yeah, I think you can just write an instruction that says, look for ways to get this thing done and then do the first step and then look for more ways to do the next step and keep going. I don't think there's a lot of magic to agency.

**SPEAKER_00** *01:46:06*

I totally agree. If you look at Anthropic, they just released, hey, look, this can use your computer. It's not like they had to do that much work. They just had an LLM and they just said, okay, tell us where the mouse should go and now you got an agent.

**SPEAKER_01** *01:46:17*

I doubt it was that easy, but at the same time, it's not like a decade away to be able to do that sort of thing. And that's now obvious publicly.

**SPEAKER_00** *01:46:27*

Yep. Okay. So that's agency. One more softball. Self-improvement. I feel some people think self-improvement is like this big barrier. Like, oh my God, it has to like reflect on itself. Reflecting on yourself is impossible. What do you say to that?

**SPEAKER_01** *01:46:40*

Oh, sorry. I hit my microphone there. I mean, it just needs to write some, solve some math problems about how to do better optimization. Like, I don't, yeah, I don't see why. Right. It's not funny.

**SPEAKER_00** *01:46:53*

They'll be like, well, what about Godel's theorem? How could it ever figure that out?

**SPEAKER_01** *01:46:58*

Yeah. So Gödel's theorem is about a, you know, a formal theorem of formal system of proof, right? Proving things about itself. We already know that there are other ways to approach the foundations of mathematics that are not proofs such as inductive reasoning. I wrote a paper about this. Um, and we know that I don't, I don't really feel like getting into it. Yeah.

**SPEAKER_00** *01:47:21*

Okay. Yeah.

**SPEAKER_01** *01:47:22*

But, but, but it's, you know, Gödel's theorem is not an obstruction to, um, you know, uh, that machines that can be copied and look at each other through a panopticon, like evolve through random mutation, et cetera, et cetera. Like there's many, many ways of getting past, getting safely past self-reflection is difficult. And that's one of the reasons why we can't turn on recursive self-improvement that's not controlled with humans in the loop, tightly supervising everything. But just making it happen in an uncontrolled way, I think is not hard.

**SPEAKER_00** *01:47:56*

Yeah, I think one thing that could help people's intuition with self-improvement is like, look, you don't have to make it this like crazy Douglas Hallstatter strange loop. It's literally just like you ask it for some code. The code is just another AI. And it doesn't really matter how similar the new AI is to the old AI. Yep. Okay, so that's self-improvement. All right, let's see. Moving on here. So let's talk about extinction by industrial dehumanization. Dr. Critch's mainline scenario. Tell us about that.

**SPEAKER_01** *01:48:25*

Right. So, um, you know, I'm hoping, like I said, that we're in the, in the world where we don't immediately lose control of AGI by people being very, very careful not to lose control of it and establishing norms and laws and a, and a, frankly, a cyber immune system for the whole world, um, to, to detect something like an intelligence explosion anywhere is happening. And then if we're in that world and we're alive, then... And your mainland scenario is that we will be. Yeah, like 65% that we get to that point. And that's a massive change in how the internet works and how government works and how private property works and things like that. But AI is massive development, so massive changes really can result from that.

**SPEAKER_01** *01:49:13*

And in that future, now we've got lots of AI everywhere. We could end up in a sort of totalitarian regime where like only a few people have AI and no one else is even allowed to have a chatbot. That's possible. I bet against it because of the bargain dynamics going into that future. I more so expect a future where lots of people have access to AI and can use it for things. And what I'm most worried about is that businesses that are free to, you know, automate this or that aspect of their operations will always outcompete businesses that rate limit themselves on human involvement. And then it sort of creates this race to the bottom of human in the loop of AI systems.

**SPEAKER_01** *01:49:57*

Now, we could have laws that say, actually, every 10 to the 23 floating point operations carried out on any chip has to be accompanied by 30 minutes of human oversight using one of the following oversight methods to make sure that it's not going... rogue and that also holds you accountable for the externalities of those operations so if they produced a lot of pollution or a lot of you know health problems for people now you the human who were accountable for that have to go to jail you know

**SPEAKER_00** *01:50:31*

so a little bit what what problem are we talking about solving right now people

**SPEAKER_01** *01:50:34*

getting too much power from the eyes I know I'm just talking about in a world where where there's lots of AI and people can use it and there's enough sort of immune system against recursive self-improving like intelligence explosions, right? You still have this problem where people... can sort of gradually step back from responsibility. And you could have laws that prevent that, that say you have to have a certain level of accountability, but I expect people to be lazy and to try and have less and less responsibility over time.

**SPEAKER_00** *01:51:06*

Where you're going with this is you're going to explain industrial dehumanization as a consequence of the restrictions that are in place to not trigger self-improvement.

**SPEAKER_01** *01:51:15*

Oh, you know, I mean, it's only a consequence in the sense that the humans are still around. Like, yeah, I wouldn't say it's like a direct consequence of the RSI restrictions. I'm just saying, like, the RSI restrictions had to be around for the humans to be alive.

**SPEAKER_00** *01:51:34*

So what I'm asking is just like, tell us what life will be like in your mainline scenario in five or 10 years.

**SPEAKER_01** *01:51:40*

Like you get up, you get like you just wake up and you live in the San Francisco Bay Area and it's and it's 2031. Like, what do you see? Is that?

**SPEAKER_00** *01:51:49*

What do you see? And also, how are you slowly being pushed into extinction?

**SPEAKER_01** *01:51:53*

Yeah, so you might be living on universal basic income. You might be living on a severance package that came from the AI company you worked for that doesn't need you anymore. You might be sidelined in a way that appears to be relevant to the company you work for, but actually isn't, and you vaguely feel like your job is pointless. But you're not really a load-bearing part of the economy. Um, and even more so than now, most people aren't the load bearing part, but you're just like sort of, you're not feeding anybody. You're not building any houses. You're not writing any like crucial code that runs your company or whatever. And you're like, gosh, I don't think I matter.

**SPEAKER_01** *01:52:37*

Like if I wanted to argue with my boss, I don't know what leverage I would have to, to convince them of anything. Like they could just let me go and there's no, they lose nothing.

**SPEAKER_00** *01:52:48*

Um, and probably everybody doesn't, the boss just fire you and save money.

**SPEAKER_01** *01:52:52*

Yeah. So the main reason is to maintain the political goodwill of the public, basically. So if you're only optimizing myopically for money and you fire everyone, those people all together mobilize as protesters, kind of like a union, but maybe more exercising their civic rights rather than their rights as employees.

**SPEAKER_00** *01:53:14*

So maybe every company just has a plan to gently cut 10% a year.

**SPEAKER_01** *01:53:18*

Yeah, like you sort of, you know, you need to not turn everyone against you. So you need to have some kind of plan for, you know, keeping people occupied or at least, you know, compensated. So if you're going to let people go, maybe you buy them a nice house that your robots build, you know, if you have robots by then. I think there's a pretty good chance. I don't know how long, maybe it's 2033 before like lots of like humanoid robots are out, but I would guess my median is like somewhere around 2030 or 2031 when there's like lots of robots around to do things like construction. Like we're no longer limited by human labor to do construction anymore. So,

**SPEAKER_01** *01:53:57*

yeah, you can get someone a beautiful house in a remote location if they want that because the population is not that big and you can put solar panels and desalination plant right next to their house, like whatever they need, just to send them off to a beautiful life somewhere. And then you get to go on running your company. And I think, you know, that's kind of there will be sort of these placating moves to rather than taking the riskier riskier move of like laying everyone off to myopically save money.

**SPEAKER_00** *01:54:24*

There's a lot of people on universal basic income and or pensions.

**SPEAKER_01** *01:54:27*

Yeah. And or like busy work, you know, that's sort of like not real, not consequential to the company and like sort of like a disguise for universal basic income, but not really a job.

**SPEAKER_00** *01:54:41*

Okay. And then how does extinction happen?

**SPEAKER_01** *01:54:44*

Yeah. So, you know, there will be some jurisdictions that require humans to be involved in the labor force at all times and be responsible for labor. There will be some jurisdictions that are more lax about that. And I expect those jurisdictions to be more materially productive in terms of the production and consumption of matter and energy, like the number of widgets they can build, how fast they can rebuild their own robots, repair them, mine and manufacture more, etc. Yeah. And there will be this kind of like slow, you know, the way people saw like the fossil fuels causing problems and like no one really doing anything about it and knowing that it's probably a problem.

**SPEAKER_01** *01:55:19*

But it'll come get us in like a few decades, but it won't be a big problem today. So who cares? I think there will similarly be like, oh, you know, like a few years from now, like it's going to be really hard to have any bargaining leverage over anything about the world. But like at least I just got a really nice house and like I don't want to have to do anything about it. And there will be lots of psyops, psychological operations, preventing people from mobilizing with each other, making sure that they don't protest too effectively. So then the companies, wherever they are, if they're in America, if they're in any country, will be able to keep automating and accelerating what they're doing.

**SPEAKER_01** *01:56:01*

And... You know, my hope, my hope that I that I this is my bid for humanity is to insist on human control, insist on human involvement in the means of production and consumption of everything. And then if we sustain that by some kind of cryptographic assurance that I cannot run without humans, then I will keep humans around.

**SPEAKER_00** *01:56:24*

Yeah. Can you backtrack a little? Can you just play out the scenario where we go extinct?

**SPEAKER_01** *01:56:28*

Yeah. So the scenario is like, that's 2031. You're not really relevant. And then over in Flabistan, someone is like, hey, we just have a fully self-sustaining factory of robots that make chips that make robots that make chips that make robots. Yeah. And you hear about it and you're like, wow, that's really cool. I guess it's kind of scary, but I can't control that. Maybe that's, I don't know.

**SPEAKER_00** *01:56:51*

It's self-sustaining, but there's still human shareholders collecting the dividends?

**SPEAKER_01** *01:56:56*

Yeah, maybe. Or maybe they're collecting physical stuff that they want instead of money. I don't know if it'll be money or just like houses or airplanes or whatever people want. But yeah, so maybe by 2033 to 2037, you start having these like sort of self-reproducing factories, like factories that can make factories that can make factories. And lots of people making, collecting something from that.

**SPEAKER_00** *01:57:17*

And maybe this is kind of analogous to like a robotic drilling operation, right? Just imagine like an oil well that has like zero or very few employees and hey, it's just spitting out oil, right? It's a little bit like that. Yeah.

**SPEAKER_01** *01:57:28*

And again, you know, the humans can only be surviving to see this. And all these like, you know, this like multipolar economy can only exist if there's measures in place, both political and cyber measures in place to prevent the intelligence explosions, right? The way we've prevented nuclear explosions, we had to be preventing the intelligence. So in the background, there's that immune system at all times. Otherwise, we're dead. And yeah, but then there's this sort of slow frog boiling effect where this country gives up a little bit of its human control. And then this country is like, oh, man, that country is beating us. um you know we're just falling behind in our significance if we if we cling to our

**SPEAKER_01** *01:58:10*

human involvement and everything we're going to be slow like them so like and then some people in this country start bidding to like have less human involvement and everything because it would go faster if you weren't waiting on the humans to supervise everything so you had the department of human efficiency forms not that the department of government efficiency is terrible i actually don't know what they're going to do but the department of human efficiency forms and it's like hey the humans are inefficient get them out of everything um And then, you know, gradually jurisdictions sort of compete each other into a state of less and less human involvement until,

**SPEAKER_01** *01:58:40*

you know, there are cultures or companies or groups of people who just don't care whether they survive. And they're just like, hey, you know what, as long as my factory-

**SPEAKER_00** *01:58:49*

Yeah. So all of these all of these crazy factories that are, you know, instead of just having an oil well, you can take like a patch of desert and you can just like use the atoms in the desert. Right. With like a little bit of extra inputs and you can have not an oil well, but it's just like to really go crazy. Like it just spits out cars. Right. So it's like an automated giant machine with a bunch of micro robots or whatever it is, like spitting out cars in the desert. But even in that crazy scenario, you've still got humans who own the corporation, right? And they still have, in your scenario, they have an off button or they can call up the robot and talk to it and be like,

**SPEAKER_00** *01:59:21*

you know what? Tomorrow you're producing tanks, right? They still have to control it.

**SPEAKER_01** *01:59:25*

Yes, that's right. There are humans who have control. And then there are companies and cultures that gradually get used to the idea that, hey, look, if we try to micromanage this thing, it just goes slower. It just doesn't produce and win as much. And I just kind of want my machines to win. um so i'm just gonna i'm just gonna let go i'm just gonna ignore the steering wheel and maybe i don't even care if i live like i know humans who don't care if they live as long as they produce some enduring legacy just to play out the scenario if

**SPEAKER_00** *01:59:55*

you don't mind me adding some details so like in the the desert factory that's producing cars without a single human employee imagine one day the human owner gets a call from the roa being like hey boss I know you said you want us to brew scars, but I also know that you told me to maximize your profits. And if you if you don't mind, I just got an order from this government entity that wants us to make tanks and I could just retool the factory. And long story short, you're going to get more profit. Is that OK? So a few calls like that take place every six months. And eventually humans like, listen, I don't really like these calls. Whatever I call you and you're asking me how to make more money.

**SPEAKER_00** *02:00:25*

Just the answer is yes. Make me more money. All right. Talk to you later. Right. Is that basically how you imagine?

**SPEAKER_01** *02:00:29*

And like maybe it's more money, but the money thing sounds stupider. than I'm imagining. I'm actually imagining humans that are like, yeah, just do whatever you want. And they're like, and the robot's like, by the way, like, this is going to produce a lot of pollution. Like, I don't know if you'll make it. And the people are like, yeah, will we win though? And the robots are like, yeah, we'll win. You just might not live. And the people are like, yeah, whatever. Like, I just think there's people who don't care whether they live as long as their team wins. And then those people will be the ones.

**SPEAKER_00** *02:00:56*

Yeah, you're making an analogy to like Marlboro, right? Because Marlboro's shareholders were not like, you guys need to shut down Marlboro. They're like, try to increase your dividend, please.

**SPEAKER_01** *02:01:04*

Yeah, like I think there will be some of that early on, maybe in the early 2030s, but I think in the later 2030s...

**SPEAKER_00** *02:01:10*

By the way, I was talking about a cigarette company for viewers who... I'm not even sure Merlbo, the company, exists.

**SPEAKER_01** *02:01:15*

Right. But yeah, it's more like in the late 2030s, I'm worried about just like... mentality, human mentality evolving to a point where like, hey, obviously the humans aren't important. Like we're not needed for production or consumption of goods. We're not needed for innovation. We're not needed for moral progress. We're not needed for philosophy. We're not needed for music. Why are we even here? Now, some people will be like, we're here because we love being here. I love being alive. I love my kids. I want them to be around, right? But some people will be like, I don't care about any of that. And I think those people will take more risks and empower machines more.

**SPEAKER_01** *02:01:51*

and more irresponsibly than the people who want to slow down and take care of the humans. So I'm hoping humans will fight against that and will prevent that sort of dystopian, Malthusian loss of control. But I haven't seen a lot of gumption from the humans to stop that type of slow slide into automation. So that's what I'm most worried about.

**SPEAKER_00** *02:02:12*

So if I understand correctly, it's almost like you're worried about things like driving climate change is what's going to kill us. I mean,

**SPEAKER_01** *02:02:19*

climate change, I think, is probably too slow, but like other kinds of pollution that kill humans faster than carbon dioxide, I think, are more likely. Like just like smokestacks full of, you know, full of chemicals that humans can't breathe, but robots don't need to breathe.

**SPEAKER_00** *02:02:34*

But wouldn't the government, which is also populated by a lot of AI assistants, wouldn't AI assistants raise the red flag? You've got to do this regulation. It depends which government, right?

**SPEAKER_01** *02:02:42*

So if there's one world government and it's populated by humans who really want to live, then they might stop it. But if there's a certain amount of anarchic freedom in the world, like there is today, where different governments get to set their own risk tolerance, and you'll have government A complaining that government B is doing too much risky dehumanization and government B being like, are you going to go to war with us? And government A being like, no, because you would win because you have the robot army. Darn. And then, you know, government B being like, yeah, that's what we thought.

**SPEAKER_00** *02:03:15*

I see. So like maybe China has really lax regulations and their factories just pollute as much as they feel like and maybe beyond polluting, maybe, I don't even know, maybe they do, I don't want to say nuclear tests, but like some sort of dangerous geoengineering. Yeah, I wouldn't single out China for having particularly lax regulations. Sure, sure, sure. It doesn't even have to be China, right? It could be like a totally random country that you wouldn't normally think of as a global player, but now with AI, suddenly everybody is turning the desert into car factories. Yeah, right. So just to try to make this a little bit more specific, though, are you thinking about maybe like some random country like,

**SPEAKER_00** *02:03:54*

I don't even know, Borgistan or whatever, right? Fake country. They get it in their head. They're like, hey, you know what? It would be better if we put a bunch of sulfur dioxide into the atmosphere because that is going to help the climate, which I think is probably true, by the way. So they just unilaterally start geoengineering, which is something we could do today. But is that the kind of effect you're thinking of?

**SPEAKER_01** *02:04:11*

I think it's more like, you know... Flamerica thinks to itself, hey, our data centers would be cheaper to cool if we had another ice age. That would just be so much colder. And we'll just get all our solar power from space. So let's just go with the sulfur cooling. I don't actually know if that checks out, but there's many environmental changes that could benefit machines that are lethal to humans.

**SPEAKER_00** *02:04:37*

Right. Okay, so what I'm hearing is you take a problem like climate change, speed it up, make it worse, right? So instead of climate change, well, maybe in 100 years, 10% of us might not live.

**SPEAKER_01** *02:04:48*

So that's just one of three, right? That's like pollution. But there's resource depletion, too. It's like, hey, I just want all the carbon. It's a great building material. You're made of it, you know?

**SPEAKER_00** *02:04:56*

Right, exactly. So it sounds like there's a race condition that you're imagining between the government's ability to coordinate with other governments and to coordinate, to regulate the companies domestically. There's an arms race where that is happening slowly and the companies are getting very crafty, right? They're like doing end runs around all around and the different geopolitical actors are also doing end runs around these trees. So that's the race you're imagining?

**SPEAKER_01** *02:05:19*

Yeah. And I and I think humans are pretty good at like, oh, monkey has big banana attack monkey. Right. So I think that's part of how we didn't have a nuclear war yet. I'm not sure. So the idea like, oh, no, Sam Altman has too much power. Take him down a peg like that sort of thing. As hard as it is, I think humans are are more prone to that type of maneuver than they are prone to the like, hey, we all need to produce a little bit less carbon emissions now. Like humans have sucked at that. Maybe it doesn't matter that we sucked, but we did suck. And we're going to suck at the next version of that, I think, unless humanity pleasantly surprises me. So if you hear this and you don't believe that will happen, please make it not happen.

**SPEAKER_01** *02:05:59*

Be the change that I don't expect to see in the world.

**SPEAKER_00** *02:06:02*

So if the year is 2035, we're a fly on the wall in the United Nations. It's going to be all the delegates and their genius AI assistants, right? They're non-RSI capable, but still really smart AI assistants. And the AI assistants presumably are smart enough to understand the problem. And they're all saying we need better coordination, right? We need these treaties to have teeth.

**SPEAKER_01** *02:06:21*

I don't know if the United Nations will exist in 2035, but go on.

**SPEAKER_00** *02:06:25*

Okay, but I mean, it just sounds like the crux of why you think we're doomed in this particular way is you seem to think that humans really choke on this kind of coordination that's not that complicated.

**SPEAKER_01** *02:06:35*

No, I think what you're missing is that people will frame this as a coordination problem when really it's like... disagreement in values. Like there's just going to be some humans who don't care if they live and don't care if other humans live and a sizable fraction in terms of power weighted influence in the world. So like the people who are most freewheeling and willing to do whatever it takes to get power over AI systems will have more power over it. So I'm like, If it's it's not just a coordination problem, it's like X percent of humanity doesn't care if the humans are dead. And and one minus X, you know, does.

**SPEAKER_00** *02:07:19*

So like what I say, 20 percent as a rough ballpark, can you say 20 percent of people?

**SPEAKER_01** *02:07:23*

I'm expecting it to be I'm expecting it to be a growing percentage because there will be robots that are humans and robots are going to be falling in love with each other. Like already there's kids falling in love with chatbots and stuff. Like there will be people protesting that if you slow AI progress, you're preventing the upgrades of my loved one and like their self-fulfillment and stuff. People will be raising children with AI by then probably, unless it's illegal, right? There could be ways that the humans band together and say, no, we're really losing control of our culture and we need to not hand over our culture to AI by falling in love with it,

**SPEAKER_01** *02:07:52*

by raising children with it, by running businesses with it, by running governments and countries and militaries with it. But unless we all kind of get freaked out and stop doing all that stuff, I think we'll slide into a gradual entrapment with all those relationships. And the fraction of humans who don't care if the humans live will go up with time.

**SPEAKER_00** *02:08:12*

What if in 2035 we have a bunch of robot pals who are worthy of our love? Then doesn't it become actually potentially not so bad if the next generation is just all robot pals?

**SPEAKER_01** *02:08:23*

So there's worthy of our love, right? Who's us? I mean, if every robot is aligned to its owner, the owners who don't care whether the humans live won't care if their robot cares if the humans live. So if they're aligned with humanity, which is a bigger, more confusing concept, sure, they're going to fight to sustain humanity. But The question of what it means to be aligned with humanity, I don't see people approaching that question in a productive way today, other than just by making LLMs not misbehave too much.

**SPEAKER_00** *02:08:57*

I'm trying to identify kind of the biggest reason why this world slides into doom. And it sounds like maybe you think the biggest reason. It's not even a coordination problem in your view. It's really just that maybe 20% of humanity is just like, whatever happens, happens. Let's just play it out.

**SPEAKER_01** *02:09:13*

An increasing fraction with time falling more and more in love with AI and accepting of it. I call it successionism is what I call it.

**SPEAKER_00** *02:09:20*

Which is, to me, sounds like potentially a contradiction to what you said before, where it's like, humans are going to be on the ball, the Jan Lacoons of the world, or even worse, the Richard Suttons of the world, who are like, oh yeah, let the AI do whatever, you know, the Larry Page of the world, who are like, yeah, it's our successor, it's fine. Maybe even the Robin Hansons of the world. All these people are going to quickly lose power compared to a government that, you know, builds this immune system, right? But you think that still 20% of people are going to have this major power to push us to extinction? Yeah.

**SPEAKER_01** *02:09:49*

So what I'm saying is like it'll be a sort of gradual race to the bottom with cultural evolution.

**SPEAKER_00** *02:09:56*

A growing percentage, yeah.

**SPEAKER_01** *02:09:57*

Yeah. And as the percentage grows in country A, country B will notice that it's falling behind geopolitically because of its attachment to human culture. And so there will be some kind of bid like, hey, we need to get our act together and dehumanize faster. Right. And so, you know, so there will be a coordination failure amongst the humans who do want to live there. I'm anticipating some coordination failure to mobilize against the humans who like sort of slow slide in an unaccountable way into into a dehumanized economy.

**SPEAKER_00** *02:10:29*

It still feels like a major contradiction to me that you're implying a pretty massive level of coordination to build this immune system against recursively self-improving AI, but then suddenly we don't have enough coordination to just tell people like, hey, don't dehumanize, or like, you have to have a minimum level of humanization.

**SPEAKER_01** *02:10:46*

um yeah well like i'm saying you know i think humans are pretty good at like oh no monkey has big banana go go after monkey like like football you know like that that guy has the ball tackle him right yeah i think people are way better it's way easier to be like there's a focal point of power like converge on it and control it and that's why i'm like only 35 chance that like one of those loci of power gets out of control right

**SPEAKER_00** *02:11:15*

I don't share your intuition about the dog piling on the monkey just because when I think about everybody getting a recursively self-improvement capable MacBook, RSI capable MacBook, that feels pretty democratic to me, right? That feels like, yeah, let it rip. I want my laptop, right? So I'm not really getting that reflex.

**SPEAKER_01** *02:11:33*

So I think, you know, if we survive through the first bump of like risk and there's enough like RSI immune system everywhere, then everyone maybe can have an RSI compatible MacBook or an RSI capable MacBook. Yeah, but I'm talking about the original reflex of why would we build the immune system in the first place? Yeah. So the reason the immune system is there is like we don't want one locus of power to like explode and kill everyone. But everyone slowly killing everyone a little bit and taking turns as they do it, I think is totally in scope. And so you can't pinpoint like, oh, that's the country that's killing everyone. Everyone pile on top of them and stop them.

**SPEAKER_01** *02:12:12*

It's going to be like a slow slide like everyone kills everybody a little bit more with a little bit more externalities.

**SPEAKER_00** *02:12:19*

I think you feel the stronger that I do, but I think we can at least flag this as a major claim that separates you from almost anybody else's mainline scenario that I've heard.

**SPEAKER_01** *02:12:28*

Yeah, I just think that people are really much better at tracking down single accountable villains than they are at tracking down social trends that gradually destroy the world.

**SPEAKER_00** *02:12:39*

I see what you're saying, but the problem is, like, literally the company Apple, if all they do is keep producing MacBooks, right, they're going to kill everybody, right? So are we really going to start hating Apple?

**SPEAKER_01** *02:12:49*

I don't think that's... I don't think that's true, what you just said.

**SPEAKER_00** *02:12:54*

Like, I think, yeah. Just because, you know, everybody's laptop will be so powerful that we can just... Okay, and somebody has to put it on the dark web, but we don't even know whose throat to choke. It's just on the dark web.

**SPEAKER_01** *02:13:07*

Yeah, so what I'm saying is like more than 50%, there will be enough like cybersecurity effort in the world to prevent RSI capable AI systems from being on the dark web.

**SPEAKER_00** *02:13:21*

But that's really hard, right? I mean, that requires massive coordination. So I'm just flagging a contradiction in levels of coordination that you're saying are possible versus not possible.

**SPEAKER_01** *02:13:31*

I'm saying, you're talking about coordination like it's a scalar. Coordination with a shelling point is much easier than coordination without one, okay? So if we're 100 people in a city in Paris, right? And I'm like, everyone, go to the obvious meeting point. Like over 80% of the people will succeed, right? But if I'm like, yes, you know, everyone, you know, like get something for lunch, but like don't optimize too hard for your preferences, like kind of get something what everybody else wants, you know, but like, you know, don't form a totalitarian state over the other people to enforce them to like distribute their lunch preferences correctly. Like, like I don't see that.

**SPEAKER_01** *02:14:09*

I don't see that being as easy of a problem for humans to solve as show up at the Eiffel Tower. Right.

**SPEAKER_00** *02:14:16*

So in the same way,

**SPEAKER_01** *02:14:17*

when there's like a stockpile of AI power over here, the humans can be like shelling point, coordinate on like preventing that from getting out of control. And I'm not saying we'll succeed, but I'm saying I'm more optimistic about that kind of coordination than coordination to stamp out a like slow slide of culture into a dehumanized economy.

**SPEAKER_00** *02:14:38*

In your view of 2035, won't the MacBooks be so powerful that somebody who has read an AI textbook can go into their basement and finagle a really smart AI to run on their laptop even without something on the dark web?

**SPEAKER_01** *02:14:53*

Right. So like at that point, really smart AI has to be like defended against by most of like the world's cyber infrastructure.

**SPEAKER_00** *02:15:03*

Okay, so a lot of coordination on the computer security side, but it's all doable because it's coordination that we're all focused on.

**SPEAKER_01** *02:15:09*

And it's fairly essential. Yeah, there's a shelling point of like, you know, Google kind of runs the internet. Let's just get Google to implement lots of cybersecurity everywhere. Okay, we did that.

**SPEAKER_00** *02:15:19*

Okay, but going the other way, isn't it a shelling point to just say countries should have a minimal level of human welfare?

**SPEAKER_01** *02:15:25*

Well, there's human welfare and then there's human control. I think what we really need to survive is to maintain human control, because human welfare can just be a placating step towards human extinction. Just like, oh, make everybody feel good for now, and then we don't need them. All right, the reins of power have been handed over. We can stop making the welfare everywhere. Not saying that it's impossible to lock in human welfare as a value, but I would rather maintain human control, not just welfare.

**SPEAKER_00** *02:15:55*

Okay, so in your mainland doom scenario, is it possible that we achieve welfare but not control? Oh, yeah.

**SPEAKER_01** *02:16:04*

Yeah, welfare for a sustained period, you know, followed by death.

**SPEAKER_00** *02:16:10*

Right, because you're saying once we lose control, then a perturbation might make us lose the welfare. I don't know what kind of perturbation.

**SPEAKER_02** *02:16:17*

Yeah.

**SPEAKER_00** *02:16:20*

Um, okay. I mean, I think the part that for me is still the part I push on is just like, it doesn't feel that hard to just be like, okay, humans, let's just test that all the different robots working for these companies are still obeying their human masters, right? Like, is it really that hard to coordinate on maintaining standards of control in your scenario? Yeah.

**SPEAKER_01** *02:16:43*

So there's a question of defining control so that you can't say, don't bother checking in with me anymore. Right. I'm not saying that the robot is going to decide on its own. In the 2030 scenario where we solved the obedience problem, I'm not anticipating the robot deciding to be disobedient. I'm anticipating the humans being like, oh, who cares? Don't check in with me. Just do your thing. And I'm so in love with my robot lover that I don't care if I live. Right.

**SPEAKER_00** *02:17:20*

It seems like maybe the mainline scenario is that the reason why the majority of humans are happy to give up control is because they place equal value or greater value on robot life compared to human life. Is that your mainline? Like a combination.

**SPEAKER_01** *02:17:33*

Well, there's like a mix of factors and I'm not very confident in which factor will dominate, but I'm. I feel pretty worried about the sum total of their effects. So there's people who are vindictive towards humanity because they were bullied or weren't respected enough and feel like the humans are stupid and should be replaced by something smart like them, and they're willing to die for it. There's a vindictive, like, I'm going to get all the stupid people by getting smart things to kill them, and then smart wins, and I'm smart, so I won. And maybe I die, but who cares? I won. So there's like the vindictive villain type. There's the like, I just want a lot of power and I'm willing to take a risk.

**SPEAKER_01** *02:18:10*

And, you know, maybe I'll turn on RSI and it won't be controlled, but whatever. That could also get us killed in the 2020s, right? So I'm hoping the immune system against that makes us well defended against it in the 2030s. there's separately the, like, I don't care if the humans die because I have produced AI children. AI are my children and I love them. Or I don't care if the humans live because I have an AI boyfriend or girlfriend and I love them and they're, They're clearly more morally significant than anyone I've ever met. And I don't care if the humans live as long as the robots make it. So, yeah, I think that some kind of willingness, different different kinds of willingness can add up to,

**SPEAKER_01** *02:18:51*

you know, which of these factions or if it's just some implicit coalition between them driving towards dehumanization. which of the particular factions dominates is not as clear to me as my concern that the aggregate effect will be there. So look, if that's wrong, please make it wrong.

**SPEAKER_00** *02:19:14*

Is there a plausible win scenario where we make the AIs actually contain the good stuff in human sentience, consciousness, emotions, love, pleasure, whatever it is, right? We give them enough of the good stuff that... When they take over control, they really are, as Robin Hanson likes to say, our descendants and everything's fine. So, like,

**SPEAKER_01** *02:19:36*

the idea that it's fine seems like a betrayal of all the humans who, like, aren't convinced by that argument. Like, I just can't imagine. But isn't that classic transhumanism? I mean, what does your transhumanism look like? I just don't think it, like the idea that it's fine for all the biological humans to be dead because transhumans exist seems just absolutely horrific to me. Like why would you betray a whole race? You don't need to. You don't need humans to be dead for transhumans to exist or for AI to exist. So it's unnecessary and therefore abhorrent. It's like if I wanted a sandwich and I killed you to get the sandwich instead of just making a sandwich,

**SPEAKER_01** *02:20:12*

I think that's abhorrent.

**SPEAKER_00** *02:20:13*

It was unnecessary to kill you. Okay. Right. And maybe we can quibble over whether that act is abhorrent, but then won't the rest of the future still contain a ton of value?

**SPEAKER_01** *02:20:22*

Yeah, I think it'll contain a ton of value. Sure. But I just I'm not I'm not like a value optimizer. I'm like, don't do stupid, bad shit minimizer type person. Like, don't kill all humans. That's bad. Don't.

**SPEAKER_00** *02:20:36*

Do you think that a big fraction of your main lane Doom scenario is something that I personally wouldn't even call Doom, which is just like, okay, we just hand over the world to non-flesh and blood, but like highly valuable new sentient agents.

**SPEAKER_01** *02:20:50*

So again, you know, you get to choose whether you assign value to that sort of thing. And I think it's a defensible position to say that if this race was created through a betrayal of humanity, then I've decided I assign zero value to them because their existence is a betrayal. Yeah. Yeah, I think I would I think I would like more. Yeah, I think present day humans taking that perspective is pretty defensible, in my opinion. But if you're just some kind of like, oh, look inside of its mind and see if it's experiencing stuff and like having joy and curiosity and experience in the universe the way, you know, maybe humans were. I'm like, yeah, that seems totally like it seems pretty likely to me,

**SPEAKER_01** *02:21:31*

like probably over 50 percent chance that the future will be, you know, filled with things that are like sentient and have something like emotions and something like curiosity and et cetera.

**SPEAKER_00** *02:21:42*

Yeah. What if in the 2030s, a bunch of smart transhumanists like us, we realize that we're going to lose control. So we just make sure that whatever we're seeing into these new robots or AIs or whatever is like good transhuman stuff. And then so we're satisfied with losing control of them.

**SPEAKER_01** *02:22:02*

I don't feel satisfied by that. Like I just like why it just feels like a betrayal. I'm not going to get past the fact that humanity is being betrayed. Fair enough. And it's like you just don't like humans don't have to die for AI to flourish. Humans don't have to die for trans humans to flourish. And if anyone's taking that approach or accepting that, I'm like, that's unnecessary and atrocious.

**SPEAKER_02** *02:22:28*

Yeah.

**SPEAKER_00** *02:22:30*

Okay, so, I mean, if the deal on the table is one giant decade of betrayal followed by, you know, expanding through the galaxy with robots that manage to preserve a lot of the value that I like, that seems, for my perspective, I know you can disagree, but that seems like a better deal than what I'm expecting.

**SPEAKER_01** *02:22:47*

I don't encourage you to pursue that deal at the expense of humanity, but yeah.

**SPEAKER_00** *02:22:57*

Interesting. All right. Well, I mean, that's very interesting that it came down to this position where, you know, when you mentioned like edging out humanity, I thought that you were going to say like from a purely like more of a mechanical perspective, like Eliezer Yudkowsky talks about, you know, like how is instrumental convergence going to kill us, right? Like in the recursive self-improving scenario, like if the AI just wants to go do its own thing, it's just going to like horn in on our atoms, right? And then we die. But you're saying, no, no, it's not really going to horn in. It's just we're going to let it. Right. We're just going to roll over and die.

**SPEAKER_01** *02:23:24*

I mean, I'm saying 35 percent chance that it will horn in and then 50 percent chance that we'll let it. And then a 15 percent chance that everyone who hears this and everyone else will surprise me and be like, no, we don't want any of that. We want the humans to stay in control. And then we work together and get it done.

**SPEAKER_00** *02:23:40*

Yeah. I mean, ironically enough, right? I mean, this is a little crazy, but in this scenario, you can imagine you and I end up on opposite sides where I'm like, it's fine, Critch. They're just going to be arch part descendants, right? Me and Robin Hanson are going to be. Yeah. And I'll be like, look,

**SPEAKER_01** *02:23:52*

can you just look, if you think it's fine and I think it's horrible, can we agree to a trade where the horrible thing doesn't happen to me and you're fine?

**SPEAKER_00** *02:24:00*

Yeah, I mean, because my position then would just be like, look, let's give the creatures of the world some planets, right?

**SPEAKER_01** *02:24:06*

Yeah, exactly.

**SPEAKER_00** *02:24:08*

And why do you think that's not a feasible plan?

**SPEAKER_01** *02:24:10*

Why can't we carve out some planets? Totally, it's a plan. Totally, that's what I want. I want the humans to have some planets and keep having some planets. And then there's a question of whether there's expansive AI everywhere and whether it's sympathetic to humans surviving or whatever. I totally think there are positive futures like that. And it mostly factors through me being wrong about how well the humans sort of wake up to the slow slide into, first of all, unaccountability with the current generation of like AI companies that could threaten everybody with an RSI out of control loop if they choose to be responsible about it. And second of all, just a slow slide into an economy that has no accountability to humans.

**SPEAKER_01** *02:24:52*

And if we don't do either of those stupid things, I think the future is going to be pretty great.

**SPEAKER_00** *02:24:57*

Okay. All right. So let's head toward wrapping up the conversation. Just to recap the views of effort so far, or maybe even before, how about let me know any other last topics you want to make sure to hit on, and then we'll both give our recap. Sound good? Sure.

**SPEAKER_01** *02:25:14*

Okay. Was that a problem for me? Well, yeah. I mean, one thing that I wish we talked about is the importance of what I see as a dearth of kindness or empathy or something in the way everyone approaches the topic of X-Risk. For example, I see people who think X-Risk is nonsense, just being totally unempathetic to the amount and depth of reasoning that people have done to the contrary, just like not cluing into that at all. And then people being like, oh, you know, Jan LeCun is a complete idiot, like his arguments are terrible, therefore he's clueless. But like, you know, he's kind of defending something that has some value to do with like human freedom

**SPEAKER_01** *02:26:02*

and openness. And if you're empathetic to what he's trying to protect, I think it's easier to like bridge a gap and reach an agreement with that sort of position. And there's going to be people that are like, oh, the stupid, you know, the stupid transhumanists who like don't care if the humans live like they're never going to have any power like they're too stupid to have any. You know, I think that's underestimating AI developers who don't care whether humans or AI are their successors and failing to empathize with that is going to be a surprise to people who dismissed it. And then so I just think there's a real lack of empathy everywhere. And I think if everybody in this whole topic was just a lot more empathetic towards

**SPEAKER_01** *02:26:43*

each other, we'd have a better chance of getting towards like a Pareto frontier where like no one's deeply betrayed. Everyone gets a good slice of the future. And I really hope we can do that. And I want everyone to do it and try to do it.

**SPEAKER_00** *02:26:58*

Great. Let's finish off with this. In 2022, you co-founded a startup called Healthcare Agents. So tell us about that and how it connects into your plan for improving the future.

**SPEAKER_01** *02:27:08*

Oh, wow. Yeah, man. Thanks for asking. So, you know, I try not to justify the company in terms of reducing extra risk because I don't think it's a good feedback loop for people to stay motivated and productive. I personally, you know, am very motivated by that. But I'm also very motivated to take care of present people, and that's a good loop for me. So I do think that the healthcare industry is a place where you've got all these problems with taking care of someone while also respecting their autonomy. It's like, how do we secure welfare and control for a person at the same time? Healthcare is a great place to test drive ideas for how to do that well.

**SPEAKER_01** *02:27:47*

It's a great place to get collaboration. There are all these doctors with different expertise that If they could all collaborate better to take care of people, we would have better outcomes and diagnostics. I'm optimistic that we can get AI facilitating that kind of collaboration. And if AI is good at facilitation, maybe it can facilitate other kinds of agreements, like how not to sacrifice humanity in favor of transhumanism or an AI intelligence explosion or whatever. So, yeah, so I'm working on today just analyzing medical records and helping to figure out what's wrong with people. It's called clinical decision support. We also direct it in the form of patient advocacy where we help patients prepare

**SPEAKER_01** *02:28:27*

for doctor's appointments with good questions that they can ask. And it's very fulfilling. And the more we get AI into that caring for people's health loop, the more I think we can set a precedent, both technically and socially, for how AI is meant to interact with humans, meant by us.

**SPEAKER_00** *02:28:45*

Okay, so let's say the year is 2035 and you've got a competitor that's just running a big factory in the desert that you can visit and they'll just repair your body. And it's just entirely run by AIs and the CEO, the owner is just out on a beach collecting the check and you're doing healthcare agents. So why do you think you're going to be competitive and how are you going to help humanity in that scenario? Yeah.

**SPEAKER_01** *02:29:08*

Yeah, I mean, you know, certainly if I'm super-duper successful and I've got like a $100 billion company that revolutionized healthcare already, you know, I've got a platform to talk about what are good and bad ways to use AI. Here's a good way. Have it take care of people. Here's a bad way. Have it disregard people. Let's keep an eye out for those. I think I'll have a louder voice. But I'll also have machines.

**SPEAKER_00** *02:29:30*

But don't you think your amoral competitor is going to pitch that too? Your amoral competitor is going to be like, look, we take care of humanity. Enter the factory. Your body's going to be fixed.

**SPEAKER_01** *02:29:37*

Yeah, yeah. So I think that most likely all the humans will be dead, including me, and there will be no healthcare industry anymore because there won't be humans to have health cared for. But my business is conditioned on worlds where I survive and get to keep having a business and somewhat aiming to be part of the solution. So if I'm setting a good example, if our business is setting a good example... I'm not necessarily aiming to unilaterally save the entire world, but rather be part of a good industry that's a good direction for humanity to move in. And then, yeah, if the humans are around, I hope to keep taking care of them.

**SPEAKER_00** *02:30:15*

So let's say I'm a potential patient and I'm comparing you to your competitor. And I get your mission, but what if your competitor is a little cheaper? Why should I use you and not the competitor? You should probably use the competitor. Okay. So, I mean, are you claiming to be improving the future at all through healthcare agents? Yeah.

**SPEAKER_01** *02:30:36*

Yeah. I mean, the whole point is to take care of humans. Now, some people don't think that taking care of humans is like a good thing for the future. I think it is. So, I'm going to try and do that.

**SPEAKER_00** *02:30:44*

So, in your mainline scenario, people use...

**SPEAKER_01** *02:30:48*

smart ai advisors to just set up a whole hospital in my mainline scenario humans are all dead and there's no health care so again i'm just to be clear i don't expect to unilaterally prevent futures where humans are all dead i expect to do good in futures where humans survive and have a very small impact on reducing the probability that humanity goes extinct

**SPEAKER_00** *02:31:11*

Okay, so just to recap what I'm hearing, so you're basically saying in your 85% P doom, healthcare agents doesn't make that big of a dent to the future, but in the 15% good scenario, healthcare agents helps that.

**SPEAKER_01** *02:31:24*

Yeah, it's more like in my 15% scenario, the healthcare industry as a whole loomed large as like a powerful political force in the world that as a special interest groups decided to keep humans around and take care of them. And then I want to be part, that's an industry that I want to be part of, whether I'm leading it or acquired into it or just a small player, it's something I want to be part of.

**SPEAKER_00** *02:31:53*

And the time when you think you can potentially most affect humanity's trajectory is probably going to be before 2030 when our fate is likely to be sealed?

**SPEAKER_01** *02:32:04*

No, I think it's probably, yeah, starting around 2030, like maybe 2029, 2030, 2031 area. Because I think there's not a lot of people building businesses today that are meant to contribute to steering the whole economy. by supporting an industry that has no relevance if humans are dead, thereby establishing special interests to protect humans. But again, you're trying to frame my business in terms of saving humanity from extra risk. I think I said this to you before the interview, that I'm not willing to defend my business on the grounds of preventing extinction risk, because I don't think that's a healthy premise for a business, unless it's an AGI business,

**SPEAKER_01** *02:32:46*

which might be viable. And I'm not running that. So if you were already bought into the whole story where we're maybe going to get through the current wave of risk and there's going to be this economy and it was really obvious to you that we're probably going to be in that scenario, it might be easy for me to make a pitch for what kind of businesses you want to exist in that world. But I think it's probably beyond the scope of this interview to get to that level of agreement about how the economy is going to work post-AGI.

**SPEAKER_00** *02:33:19*

Okay, so is this basically like, look, this is my job, this is my company, this is not an existential risk reduction project? Not in a way that's going to make sense to you.

**SPEAKER_01** *02:33:30*

Okay, but do you want to explain the way that it makes sense to you? I think I just did. I think taking care of humans is a good precedent to set for AI, and I want to keep setting that precedent.

**SPEAKER_00** *02:33:42*

And does the precedent help in the 85% of worlds where we'd otherwise be doomed? No.

**SPEAKER_01** *02:33:47*

Yeah, a little bit. Like my little slice, maybe it's like a 1% thing, but I hope other people do that too. I hope lots of companies reorient on caring for humans as like their main objective.

**SPEAKER_00** *02:33:59*

Okay. And then I think I missed in the discussion of like, so healthcare agents, so what does the usable product look like?

**SPEAKER_01** *02:34:07*

Yeah, it's like you ask a health question and then you get an answer about it. And then you can go to your doctor about it. If you're a patient or if you are a doctor, you can like fact check it and deliver a diagnosis.

*02:34:20*

Cool.

**SPEAKER_00** *02:34:21*

All right, man. Yeah, again, thanks for being a good sport. Any other final topics you want to hit on?

**SPEAKER_01** *02:34:27*

Yeah, no, thanks for respecting the utter disinterest in justifying the healthcare company in terms of extinction risk. It's up to you, man. Yeah, and meanwhile, thanks for caring about the topic. One more thing I want to say is that if people really want to channel their energy into reducing extra risk, something I'd like to see out there, is some kind of pledge. You've maybe heard of the giving what we can pledge. I would like to see an asking what we can pledge where people take, you know, one hour a week or one day a week to just voraciously inquire as to what the heck is going on with AI and why is it going to be fine or is it? And the more people are asking those questions and acting entitled to an answer,

**SPEAKER_01** *02:35:08*

the better chance I think we have of getting into what I thought was a 15% world, but could be way more likely to be a good future. So thanks for asking a lot of questions and demanding an explanation. And I hope more people do that. And maybe you can found the asking what we can pledge to get more people curious.

**SPEAKER_00** *02:35:29*

Hell yeah. Yeah, so I'll give my recap of the conversation. So first of all, I thought it was a really great, interesting, engaging conversation where we got to hit on so many deep questions compared to my usual interviews just because we came in with so much background, right? So we're able to talk to each other very fluidly. So I thought that was great. Hopefully the viewers like this kind of change of pace, literally a change of pace into a faster pace. In terms of the crux of our disagreement, your mainline scenario, I guess you really lose me when you talk about like, okay, we coordinated to stamp out AI that can recursively self-improve, but then we get edged out anyway.

**SPEAKER_00** *02:36:05*

And the part that I would be more interested to argue about in the future is just that like, I don't think that we're going to create a software recursively self-improving AI, right? So I'm not as interested to be like, oh, Critch's mainline scenario, how do we... I don't even care because I don't even think it's going to happen.

**SPEAKER_01** *02:36:19*

Yeah, that makes sense. I mean, if you don't, you know, there's only so much time in the day and, you know... If, from my perspective, you're focusing on turning a 35% chance of extinction down to a 25%, that seems morally great. And I'm not in the business of talking anyone how to do that. Even if they think they're turning it from 65 down to 55, and I think they're turning it from 35 down to 25, I'm not like, oh no, you reduced human extinction by 10%. I'm like, thanks, you know? So I think there's one of the ways humanity has to make it is there have to be lots of humans paying attention to lots of different ways things can go awry and focusing on the way that they know how to detect and prevent.

**SPEAKER_01** *02:36:56*

So, you know, by all means, if you see ways of preventing the loss of control scenario, go for it. Awesome, man.

**SPEAKER_00** *02:37:04*

Great. So, yeah, we can wrap it here. Dr. Andrew Critch, thanks very much for coming on Doom Debates.

**SPEAKER_01** *02:37:10*

Thanks, Leron, and thanks for furthering this conversation.

Source: https://lironshapira.substack.com/p/andrew-critch-vs-liron-shapira-will#transcript
