# Summary

Liron 讲述自己改用 GPT-4o 制作节目封面后，为什么可能不再去 Fiverr 找设计师。Nathan Labenz 介绍平台让创作者借 AI 提供服务的尝试。两人从就业与创业前景谈到 Emmett Shear 的新机构 Softmax、Anthropic 对模型内部运算的研究及国际安全合作。

Source: https://lironshapira.substack.com/p/gpt-4o-images-ai-unemployment-emmett#transcript


---

# AI News: GPT-4o Images, AI Unemployment, Emmett Shear's New Safety Org — with Nathan Labenz

Doom Debates · 2025-04-03

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_03** *00:00:00*

All right, let's do some news and social media. Connor Leahy finally got a haircut. So this is Connor Leahy with a haircut. This is what he normally looks like. He looks really good. I think this new hairstyle is working. The stock went from a peak of around 150 down to 104.05. So I'm embarrassed to say I went long when it was up 150. Like I bought some options, like I'm kind of destroyed here. How about you? Welcome to Doom Debates. Today I've got a very special episode. It's a collab with Nathan LeBenz from the Cognitive Revolution. Nate and I actually go back all the way to 2010 when we were both living in Silicon Valley.

**SPEAKER_03** *00:00:48*

We were both doing startups and he was recently an undergraduate in chemistry at Harvard. That's his education background, even though he later went into Silicon Valley startups. As you know, Nate hosts the popular Cognitive Revolution podcast, which is a highly educational podcast. It's one of the deepest dives that you can regularly see. Interviews with people who are hands-on deep in the field. All kinds of AI engineers and safety researchers. Diverse topics and perspectives. And it's driven by Nate's own interest and curiosity. So it's a very authentic podcast. Highly recommend it. Nate is also a software engineer. He's the founder of Waymark, which is a turnkey solution for small businesses to generate video ads.

**SPEAKER_03** *00:01:30*

It's known as one of the first companies to integrate GPT-3 when nobody was even paying attention to that technology. They currently offer a watch-first experience where you can easily generate a candidate video ad and then watch it and iterate. You can check out Waymark in the show notes. Nathan LeBenz, welcome to Doom Debates.

**SPEAKER_01** *00:01:48*

Great to be here.

**SPEAKER_03** *00:01:51*

So, Nate, you and I were talking about, you know, how do we do a collab episode? Because oftentimes I like to clash with the guests and, you know, push back on where the guests and I disagree. But I think for the most part, you and I are analyzing the situation with a lot in common. Like, I'm sure we have minor disagreements, but it's not like a fierce debate type of situation. So we were thinking, you know, what can we possibly do? And then we're like, oh, what if we just both sit on the same side of the table and look at all these other tweets and all these news articles? And then we both chat about that, right?

**SPEAKER_00** *00:02:21*

Yeah, I think it should be fun.

**SPEAKER_01** *00:02:22*

I do, you know, I take all the issues that you cover regularly very seriously myself. So I think it's really good and healthy that there are, you know, people coming out with different, you know, kind of tone and tenor. Mine is a little bit more maybe dry. Yours is more gallows humor. And I think both of those are, you know, are... very valid and worthwhile contributions to make to the overall discourse.

**SPEAKER_00** *00:02:52*

I'm maybe a little less. I mean, and I know there's a big question coming up.

**SPEAKER_01** *00:02:58*

I think I'm maybe a little less confident in my, you know, downside worries about the overall AI situation than you are. But by no means am I like, you know, denying or downplaying the risk. It does seem like very, very substantial to me. Just I wouldn't go, you know, quite as far as like, feeling like it's the overwhelmingly likely scenario that we'll end up in some in some doom situation.

**SPEAKER_03** *00:03:24*

OK, OK. Thanks for the clarification. So, Nate, you're you're originally from Michigan, right?

**SPEAKER_00** *00:03:32*

Yep. And I'm in Michigan now.

**SPEAKER_03** *00:03:34*

Nice. OK, so you basically had like a half decade in Silicon Valley.

**SPEAKER_01** *00:03:38*

Yeah, 10 years away from Detroit. And then, honestly, I never really thought I would come back. But, you know, topic for another podcast, maybe. But there was a revitalization effort of Detroit that included investment in startups. And I had to start it. My co-founder was also from Detroit. My wife is also from Detroit. And it was kind of a contrarian move at the time to leave Silicon Valley, move to Detroit and build a startup here. But that's what we decided to do. And we are here to this day.

**SPEAKER_03** *00:04:08*

Nice. Yeah. So you moved to Silicon Valley and you really created the ultimate trifecta here because you became a software engineer, entrepreneur and podcaster. Doesn't get any better than those three.

**SPEAKER_00** *00:04:20*

Yeah, I would say, you know, and only modestly competent in all three. I would say I'm and my teammates would certainly sign off on the idea that

**SPEAKER_01** *00:04:33*

I've always been a sort of vibe coder kind of software engineer, like much more a proof of concept guy, like showing that things can be made to work and mostly leave the sort of production grade engineering work to others. And I guess all entrepreneurs are to some degree flying by the seat of their pants, so I shouldn't feel too bad about that. Then when it comes to podcasting, I sometimes describe myself as the Forrest Gump of AI because just so many times in my life in a not very strategic way, I've ended up stumbling through these important AI moments and scenes. I've always been the extra background character, but it really has been amazing how many times that's happened.

**SPEAKER_03** *00:05:18*

All right, before we move into our news and social media roundup, are you ready for the most important question about you that everyone wants to know?

**SPEAKER_00** *00:05:25*

Yes, I am ready.

**SPEAKER_03** *00:05:27*

P-Doom. P-Doom. What's your P-Doom? What's your P-Doom? Nathan LeBenz, what is your P-Doom? Well,

**SPEAKER_01** *00:05:35*

I don't know if it's a cop-out to give a range, but what I usually answer when people ask this in general is 10% to 90%. And... What I mean by that is basically like, I really have no idea. I think it's, you know, very uncertain. I would put most of the weight on the lower end of that range and, you know, kind of fall in line with like the Dario.

**SPEAKER_03** *00:06:00*

Okay, I haven't heard that one before. 10 to 90, but most of the weight on the lower end. That's an interesting way to describe it.

**SPEAKER_01** *00:06:06*

Yeah, and I don't really know why I'm saying that other than I'm kind of following folks like Dario who says 20%. And, you know, it seems like there's a decent amount of things going right. And, you know, we are talking about like a pretty extreme outcome.

**SPEAKER_03** *00:06:22*

Did you hear Dario recently walked it back? on i forgot which recent interview he was on but he basically walked back the 2023 logan bartlett statement where he's like you know i never really said like 10 to 25 chance of doom i was just talking about like a big shake-up for civilization like

**SPEAKER_01** *00:06:37*

he was like walking it back well they've changed their messaging on a lot of things recently and um i don't love it i um it feels to me like strategic communication, honestly. And, uh, the, my candid take on that is I've lost a little trust in Dario as a result. And I wish that were true.

**SPEAKER_00** *00:06:58*

I would love, you know, I, I wanted, uh, to believe in like, uh, you know,

**SPEAKER_01** *00:07:05*

squeaky clean good guy um and i'm you know i'm just feeling like the the level of strategic ness in the strategy in these communications recently um you know with he who must always be named presumably in mind as you know center of the target audience for some of these statements um You know, I just don't like that. And it does make me sort of trust the situation or, you know, trust what we're hearing from anthropic leadership less than I used to. About that much less. And they're still doing a lot of great work. And, you know, they're going to show up in our rundown. So, you know, I still hold anthropic in general in very high esteem. But, you know, a little less than I used to because I don't feel like some of these walkbacks or,

**SPEAKER_01** *00:07:52*

like, about faces are... Well, first of all, they're just not like properly explained. And, you know, in the absence of a proper explanation, it feels like they're more sort of strategic and kind of memory holing, you know, things that I think were sincere in the past rather than, you know, an honest change of perspective.

**SPEAKER_03** *00:08:18*

Yeah, that's a great segue into some of the tweets we have bookmarked. So I think we're going to elaborate on this theme because I agree with you.

**SPEAKER_01** *00:08:23*

One more thing I'll give you on P. Doom, though, too. One of the best things that anybody ever said to me, it was my friend Gopal, who said we should think less about what the probabilities are and more about what we can shift them to. And so I do think, you know, big part of the reason we have this 10 to 90 percent, in my view, is there is probably some amount of risk that is an irreducible fact about developing this sort of technology at all. And, you know, I do think like the overhang arguments of if you have web scale compute and you have web scale data, you know, somebody is going to figure out an algorithm at some point. So like we live in a world in sort of a pretty,

**SPEAKER_01** *00:09:05*

you know, wide range of timelines around this specific timeline where like, Powerful AI is probably going to happen. And so given that, you know, there's probably some pretty irreducible risk. But then there's also the like really stupid risk that, you know, in theory, at least would be like very avoidable. And that is the like, let's weaponize this, you know, technology as fast and as aggressively as possible and like have a superpower race to global dominance. And, you know, that might be not just like a little bit more risk, but like that literally could be like a 10x multiple of the baseline risk. And to the degree that I feel like I can do anything,

**SPEAKER_01** *00:09:42*

it would hopefully be to sort of try to tamp that part down. So, you know, that's if I if I have any contribution or any, you know, any impact, that's kind of what I hope it will be.

**SPEAKER_03** *00:09:53*

Now, this particular scenario that you're calling the stupid scenario seems like the closest one to reality.

**SPEAKER_01** *00:09:58*

Yeah, that is. I think that's unfortunately currently the path that we're on and hopefully we'll get off it. But yeah. Right now, few people seem to be inclined to receive that message just yet.

**SPEAKER_03** *00:10:17*

Yeah. And the fact that I think that kind of implies that my PDO is more in the... So there is some signal here. There is some information about what I think is justified to believe, that it's like in this double-digit section. But what I wanted to say about your position is it's kind of similar to mine. Let's say a little bit lower because you're waiting it toward the low end. But if people listen to your communications, right, if they listen to the cognitive revolution...

**SPEAKER_03** *00:11:04*

I don't feel like that is a podcast where you're communicating that P. Doom is 10 to 90 percent. You know, it's why I say, hey, you listen to Doom Debates. It's one of the only two podcasts that are communicating that P. Doom is high. So my question for you is, don't you think you should communicate more explicitly that P. Doom is high?

**SPEAKER_00** *00:11:23*

Maybe. You know, I haven't been too strategic enough.

**SPEAKER_01** *00:11:29*

in my approach but if there's been any strategy it's to be sincere about both um my you know very genuine enthusiasm for the upside of ai as well as my you know very real fear of how it could all go very badly wrong and so i do try to communicate both of those things i guess maybe i'm just like dispositionally not you know super emotional and maybe a little bit afraid of being wrong. And so kind of conservative in my positioning broadly. Um, but I do try to represent both of those takes and, and I feel like in almost every episode, there's sort of this, like the future is like dramatically uncertain,

**SPEAKER_01** *00:12:15*

at least, you know, kind of vibe. Um, yeah, I mean, I think it, you know, it is, you're i think it's a good question and it does it is worthwhile i think to hold oneself to account to the idea that like have i gotten used to you know a 10 to 20 you know percent kind of even if i consider 90 to be sort of a risk like am i i'm trying to be the one to sort of wake the public up about a lot of things good and bad um Have I kind of allowed myself to become the boiled frog on the bad side? And, you know, should I be more, you know, shrill in my statements? I do try to reevaluate that, you know, periodically.

**SPEAKER_01** *00:13:03*

And I do think there's like possibility in the future that I could reposition myself as more of an advocate and less of kind of a... you know, today I would say I'd maybe present as like a neutral analyst. Um, and, and neutral does mean like, you know, recognizing and appreciating the upside for what it is. And I do think what it is is tremendous. Um, but yeah, I don't know. I think it's a, it's a certainly not unreasonable and, and maybe, um, you know, shouldn't, shouldn't motivate a little bit of a different tone in my, um, in some of my commentary. I do have a ton of episodes on like all the bad behavior. So I think that's one thing that I'm also kind of watching very closely is like,

**SPEAKER_01** *00:13:47*

just how bad are the bad behaviors and at what threshold levels, um, you know, should I really start to be, I guess there's another distinction too, between like what is sort of, theoretically appropriate to consider to be like a, you know, real possibility. And there I, again, have like, you know, very open mind versus like what I can sort of credibly warn people about. And so I currently have this slide deck of AI bad behaviors, which is growing rapidly that documents all these, you know, different studies, many of which have, you know, have been done by guests on the show. scheming and, you know, deceptive alignment and reward hacking and even like,

**SPEAKER_01** *00:14:32*

you know, reward hacking in the wild. I'm sure you saw the Sakana CUDA engineer thing where it was like, you know, we deeply apologize. But unfortunately, our AI CUDA engineer does not actually write, you know, CUDA code that's that much more performant. But in fact, it reward hacked our system. You know, that was done. I mean, that's crazy. That's starting to be the level where I think decision makers actually should start to take it pretty seriously. And so that is one that I'm like, you know, this could happen to you guys, you know, like this is not that a researcher went and set up a situation and found some tendency under certain circumstances. This is like a well-funded AI company published a project that was fundamentally

**SPEAKER_01** *00:15:16*

totally flawed due to reward hacking. Like, you know, yeah, we are starting to hit some of these milestones where, um, the yikes factor and the sort of like, there's no denying the reality of these things is like starting to get more real. And as that continues to happen, I do think I'll probably like get more, um, you know, the alarmism in my tone probably will go up as well.

**SPEAKER_03** *00:15:42*

Nice, nice. I appreciate that you're even, you know, being reflective and entertaining the question because I'm definitely not trying to put you on the spot or single you out. On the contrary, if I had to list, hey, out of all the podcasts out there, which podcast has a host who has a totally reasonable sane PDoom, like what you just said, that's way into the sane zone. Like for me, the sane zone is 10 to 90%, like any number 10 to 90%. Hell, even 5% to 95% is reasonable, right? It's just crazy to me that some people will go lower than 5% or higher than 95%. Like, that's unreasonable to me. So I would actually put you at the top of hosts who are sane about PDoom,

**SPEAKER_03** *00:16:17*

and you never do low blows, right? Some hosts of some podcasts and some guests have definitely seen dismiss the question so glibly, like, I'm not a Doomer. You can't just be a Doomer. You know, Doom is very quick to dismiss it. You're not like that at all, right? You're actually kind of one of the top. And yet, at the same time, if you just have a random technical listener wandering into the space, listens to like 10 episodes of your podcast, I'm just not sure they're taking away the message of like how doomed we might be.

**SPEAKER_01** *00:16:49*

Yeah, maybe I should put a little... tag on it or something. You know, I have like a little audio outro that we append every episode that just invites feedback and thanks people for listening or something. I could imagine adding to that like, you know,

**SPEAKER_00** *00:17:07*

just to reiterate as a PSA, you know, and I might as well. Well, I think, you know, reminding, I do think it's, it is,

**SPEAKER_01** *00:17:21*

And I think people are also definitely picking and choosing between episodes because I do two a week typically. And I'm well aware that that's more than the average person is going to have time for. And I do recommend people follow a diversity of feeds and voices. I don't think people should over-index on my perspective on AI by any means. So it is... an unfortunate situation if people, you know, pick and choose episodes and they sort of only hear one side of my overall outlook and, you know, don't take the other part on board. So maybe a... you know, kind of consistent reminder that like, this is sort of how I see things.

**SPEAKER_01** *00:18:07*

And I might put a P utopia on there too, or like a P, you know, post scarcity world of abundance, whatever. I also think that's pretty high. And I tend to think it's probably more likely than doom. Why I can't really justify that, that maybe it's just my disposition, you know, more than like a real rigorous synthesis of all the evidence. But nevertheless, that is like gut feel how I feel. But I do think we're like rolling the dice, you know, and for me, you know, if you're if it's only, you know, one of six chambers, Russian roulette style or whatever, like I would still be like very terrified to play that game. And I think, you know, people should have a better sense that that is kind of the game we're playing.

**SPEAKER_01** *00:18:51*

So maybe, you know, maybe I should add a little message, a little token message on every episode or something like that.

**SPEAKER_03** *00:19:01*

Exactly. And I don't know what would work best for you, but just as a brainstorm suggestion, you could always just start the show every episode by being like, hey, welcome to the cognitive revolution. I just want to let you guys know that I think AI is very likely to bring about utopia, but there's also like a 30% chance that it'll literally make humanity go extinct in our lifetimes. I just want you guys to know that I think that. All right, moving on.

**SPEAKER_01** *00:19:20*

Yeah, the stakes really couldn't be higher, honestly. I mean, I do sincerely believe that. So, yeah, I can't... I'll think about the right form to do that, but I think there is something that could be quite socially similar.

**SPEAKER_03** *00:19:38*

You seem to be sympathetic to the cause of, like, you know, why I'm asking this, which is because, like, I think the Overton window could use more moving, right? Like, I know there's less wrong, there's effective altruists. Like, I know this is now, like, in the water, and it's, like, a fun punching bag, right? People know to, like, bring it up when they want to, like, go to the extreme. Like, oh, my God, Eliezer Yudkowsky thinks we're all going to die. So I think the Overton window could use more moving, where people like you, who frankly have, like, a very middle-of-the-road, like, mass appeal podcast... still make it clear that we're, like, pretty likely doomed.

**SPEAKER_00** *00:20:11*

Yeah. And I'm even... I am pretty sympathetic even to, you know, outright protest movements.

**SPEAKER_01** *00:20:20*

You know, people have recently... While I was in the Bay Area not too long ago, back in February, folks, like... chained themselves to the open AI, uh, you know, front door or whatever, and got arrested. Right. And I, you know, that's not going to be my strategy. And I wouldn't necessarily say I like endorse it, but I do think that that's like definitely not too radical, you know, of an action for some people to take given the situation. I think like, you know, if there's, I think we talked about this one time, you know, offline to like how to frame these questions. I think it is often interesting to before asking people what they think the risk is,

**SPEAKER_01** *00:21:09*

ask them what risk they think we should be willing to accept and sort of say, you know, okay, you're excited about AI. What, you know, extreme risk, uh, What percentage chance of truly extreme risk do you think humanity should tolerate as we develop AI? I think most people would give something like under 1% for an answer there. Online, you do hear people more and more that are like, well, we're fucked with climate change or whatever anyway, or we're going to have World War III unless we get AI to somehow make peace. So they might accept something higher, but most people will come in pretty low.

**SPEAKER_03** *00:21:48*

Yeah, I'm pretty willing to go to 10% just because, you know, a lot of the arguments people bring up of like, look, because when you factor in the cost of coordination, right, if there's a lot of problems with trying to slow it down or like the alternative has a lot of problems, then a Hail Mary where it's like, look, it's a 90% chance of success. Yeah, 10% chance we all go to hell. But 90% chance, this is kind of like one of the few humps that we have to get over. So there's not going to be that many of these in a row. So gambling everything on a 90% chance, to me, that's plausible. And Eliezer Yudkowska said something similar, like he's not opposed to like a 90-10 type of gamble or even a 50-50 type of gamble

**SPEAKER_03** *00:22:21*

from his perspective. He even thinks that those odds are good. For him, the problem is just that Pidun is like even higher.

**SPEAKER_00** *00:22:28*

Yeah, and I mean, the public, though, like broadly... if they actually knew that, you know,

**SPEAKER_01** *00:22:34*

many people in the industry see it this way and are willing to take those kinds of risks, like would in fact, you know, be motivated to go, you know, protest in person at their offices. And so I think that's like, you know, in a sense, a pretty good, normal and probably should be expected reaction from people who are just like hearing for the first time that, uh, wait, you're telling me that you think this and you think that's okay. And you're like planning to go ahead and do it anyway. Like, um, it is, it is a pretty wild situation. No doubt about it.

**SPEAKER_03** *00:23:10*

Yup. Yup. Yup. Yup. Okay. Um, great. Well, thanks for, uh, indulging me in being such a good sport. You know, when I, when I'm asking about communicating P doom, I thought you were super nice and introspective. Thanks. My pleasure. All right, let's do some news and social media. Here we go. First tweet. This is a good one to get you energized here. Sam Altman. He says, tremendous alpha with images in chat GPT right now. I thought this would be an exciting way to start because I've been using chat GPT 4.0 images and gotta say, they cooked.

**SPEAKER_00** *00:23:43*

Yeah, it's really good. No doubt about it. It's...

**SPEAKER_01** *00:23:49*

You know, one really interesting thing about Waymark that people are often surprised by is to date, we have not integrated any... AI image generation. And the reason for that is our customers are typically small business. We partner with media companies or whatever. If you go to our website, you'll see all these cable companies. But they, in turn, are selling the creative that our technology creates to local advertisers. And these local businesses, they want things that really represent them. So they have images. They have stuff on their website. We pull that stuff in. We use a lot of computer... Well, it used to be called computer vision. These days, it's like...

**SPEAKER_01** *00:24:28*

Asking Claude or 2B40 Mini or, you know, Gemini Flash to, like, choose which images are appropriate, you know, for a given piece that we're creating. But we use their images because they want to look like themselves. And it's been really hard to... use any sort of text prompting or even sort of image and text that they just haven't been good enough to create something that sort of has this different style or like you know opens up the space of creative possibility while still being true to who they are so that when people actually show up at their like typically physical local business um you know that they feel like what they saw on tv you know matches what they're getting in person and this does feel like the one that

**SPEAKER_01** *00:25:09*

crosses that threshold they haven't put out an api yet so we haven't been able to integrate it but reportedly that's coming soon so i think this probably will be the first one um and you know it'll be up to the waymark creative team to determine like what sort of motifs or you know strategies we'll use but you can see with all this um you know stuff that is going on online that you you can kind of project yourself into these other you know creative spaces and i think that is going to be really exciting it's going to be a big unlock for our product

**SPEAKER_03** *00:25:44*

Yeah, does this kind of compete with Waymark? Because I've actually been experimenting with generating a bunch of Facebook ads that are just images, and if I have a really good image, I feel like I don't need a video.

**SPEAKER_01** *00:25:55*

Yeah, I mean... It's coming for all of us eventually, I think. And I think this one, not quite yet, certainly not for like, actually a lot of our business is TV. So it's like 15 and 30. Got it, got it.

**SPEAKER_03** *00:26:12*

So you need another year of development basically to compete with TV.

**SPEAKER_01** *00:26:15*

The presumption also is that it's a sound on environment. So there's a voice component to it as well. We do voiceover, you know, as a native part of every generation. And by the way, that's also gotten really good recently. So, yeah, not quite yet does it substitute for us, but I do think, you know, one of the big existential risks at the scale of Waymark is that, you know, that you can just prompt your way to something in ChatGPT in the, you know, not that distant future. It's not that hard to imagine that.

**SPEAKER_03** *00:26:47*

Right, right, right.

**SPEAKER_01** *00:26:48*

So, yeah, it's not, I don't think it's a wrong thing to be somewhat concerned about for us, for sure.

**SPEAKER_03** *00:26:55*

When I ruminate on Sam's tweet that there's tremendous alpha with images in ChatGPT, I think I've identified a type of alpha there is. Looking at my own company, Relationship Hero, when we're just putting up our own Facebook ads, I had the realization that we could work with the most expensive professional marketing firm in the world. And if we ask them for an image ad deliverable, I don't think it's going to be better than what a few prompts at ChatGP 4.0 is going to give. I think we're maxing out the quality of image ads here.

**SPEAKER_01** *00:27:23*

Yeah, very plausibly. And how much of the space... you know, of all possible image space is sort of not yet explored by humans such that it's not in the data set, such that, you know, you would really have to be a, you know, true novel creative to go somewhere that nobody.

**SPEAKER_03** *00:27:45*

Right, right, right. And, you know, and I'm not saying any format is on it, but I think specifically for ads, right, where people look at the ad, they don't judge like the artistic quality. They're just like, did this catch my eye? Did this deliver the message? So all these imperfections, right, like the six finger or whatever doesn't really matter.

**SPEAKER_01** *00:27:59*

Yeah, no, I think in most cases it will satisfy and certainly on an ROI basis. And also like, you know, for anybody who's done substantial digital advertising, know it's hard to predict what's going to win when you actually make a bunch of variations and you know let the algorithm figure out what's resonant so right right

**SPEAKER_03** *00:28:17*

i was going to mention that right so a bunch of variations so that's what i'm saying is like so when sam's talking about tremendous alpha i think one of the types of alpha now is you have quality and quantity so you could just generate 100 high quality image ads in like a short afternoon you put and then you combine that with meta's ad network right which is like this ultimate network for evaluating how much engagement or how much conversion a particular ad will get you And suddenly you have this almost automated pipeline, right? Where it's like high quality creative, get signal on what it's worth. And then within like a couple of days, you use like the evolutionary process.

**SPEAKER_03** *00:28:47*

Maybe you spend like a hundred dollars total testing all these different creatives. And now you have like this insanely good, like best possible ad that there is.

**SPEAKER_01** *00:28:55*

Yeah. And I think it won't probably be too long before Meta will have their own version of that, that will literally just work in the you know, in the ad creative workflow.

**SPEAKER_03** *00:29:05*

Right. It's crazy. That's so, yeah, but I'll report back. I can't say we have data yet to show that this has actually worked for my company, but I did make the observation of like, look, either this will work or nothing will work because, you know, typically we do advertise on Facebook, Instagram, and we got like a trickle of traffic. We've never gotten like a ton of traffic. So I told my team, I'm like, listen, this is the final test. Like if this doesn't work, it just means we can give up on med ads.

**SPEAKER_01** *00:29:30*

Yeah, I think that seems probably right. I mean, good, fast, and cheap, you know, you can get all three now. So that is... Right. That does change things. I don't know what that means for, like, Adobe. I don't know what that means for, you know, the creative workforce more generally. But it is, you know, maybe the beginning... I mean, one story I can't tell you from Waymark, this is, you know, a different modality, but... We used to do, before text-to-speech, we had professional voiceover as an optional add-on service. People wanted it. But there was just no way to do it in product. So we just had it as sort of a if you want this, we can like, you know, facilitate it for you.

**SPEAKER_01** *00:30:15*

But it's an extra cost and you got to wait like two days for it to be turned around. And then maybe there's like back and forth. And we worked with like a really good voiceover specialist that, you know, provided great value at honestly a great price point and was like always very well reviewed. But the volume that we're sending to that service provider today has dropped by more than 90% now that we can generate, you know, probably still not quite as good. You know, this is kind of the classic definition of technology disruption, right? We're offering something now that is probably still inferior most of the time, maybe all the time. Like, again, the service provider that we worked with was really good.

**SPEAKER_01** *00:30:59*

Um, and I remember having a conversation with him two years ago and he was like, I'm worried about my, you know, my future. And I was like, I think we should all be worried about our future. So, you know, it's not just you don't feel too bad. Um, but it is maybe you sooner than some others. And, you know, sure enough, even though it's still not quite at the level that, you know, he and they used to provide, uh, this is one main guy and a team that, you know, kind of supported them. Um, It's immediate. People can hear it right away. They determine it sounds good enough. It's included for free because it only costs us a couple pennies versus it was $99 was the human price point.

**SPEAKER_01** *00:31:38*

That was, by the way, considered to be a very good price point. We made no margin on that. We charged $99, passed it entirely through. We just wanted to provide the most value we could to customers to meet this need. But You know, it's really hard to argue with free compared to or functionally free compared to 100 bucks combined with, you know, the speed of turnaround and the ability to just edit right there and get it done and be on to your next thing. And so, yeah, the volume has dropped by more than 90 percent. And, you know, does that same thing now come to like graphic design broadly? I think it very well could. I don't know, you know, why it wouldn't to some,

**SPEAKER_01** *00:32:21*

you know, maybe not order of magnitude, you know, in the next few months, but like hard to see how it doesn't happen. Something like that, you know, on, you know, maybe one more evolution of the model kind of timescale.

**SPEAKER_03** *00:32:35*

Yeah. So you were impressed with this screenshot. Riley Goodside tweeted, the screenshot, a fake screenshot generated by ChatGPT4O of a Wikipedia article about the screenshot itself with a copy of the screenshot in the article. So for people listening on the audio, it looks like a totally authentic Wikipedia page, but it's just a rendered image. It's got, you know, the sidebar, the title that says the screenshot, self-referential image. And then within the article is like an image of an entire Wikipedia article, right? So it's one of those recursive images, right? It's like the image inside the image. And what's crazy is this was done just typing in a prompt and then immediately just

**SPEAKER_03** *00:33:09*

getting this entire recursive image of a Wikipedia article rendered, complete with a bunch of text in it too, like description. The screenshot is an image depicting a screenshot of a Wikipedia article titled the screenshot. So GPT-40 was able to combine all of these elements on the first render. And you were quite impressed by this.

**SPEAKER_00** *00:33:27*

Yeah, I mean, I think everybody should be. You know, if you're not impressed by this, I'd like to know why.

**SPEAKER_01** *00:33:33*

It's... I mean, by the way, I think everybody should follow Riley on Twitter. He is consistently an outstanding demonstrator of new model capabilities. He was... At one point, maybe the world's first and only staff prompt engineer was his original title at Scale AI, which he joined maybe two years ago now. A job that he literally tweeted his way into by just, you know, providing one example after another of like what...

**SPEAKER_03** *00:34:05*

Right, and to be fair, I think he said this took him a few prompts, right? But even the fact that one reasonable prompt will generate this is insane.

**SPEAKER_01** *00:34:12*

Yeah, I mean, he may have iterated a little bit, but in the end it is kind of, you know, it's a single shot You know, the thing outputs an image, right? And this is the image that it output.

**SPEAKER_03** *00:34:23*

By the way, I zoomed all the way in because I'm like, wait, if it's infinitely recursive, it looks like there's only like maybe three levels of recursion. So I zoomed all the way in and in the innermost level, it doesn't have like another picture. It just has like a yellow block of text that you can't read. Funny enough.

**SPEAKER_01** *00:34:35*

Yeah, it shows you kind of the, I mean, there's a bunch of little, when you really start to inspect this closely, you see a bunch of little issues. You know, there's like a bunch of words that are not words and there's words that are like spelled wrong. And so I think it's kind of charming in that respect as well.

**SPEAKER_03** *00:34:49*

Yeah, the deeper you go into the screenshot, the more the words are just like not words, but there's some non-words in the outer screenshot too. Anyway, it's quite interesting. I mean, it's, it's, file this under the category of like, if this, if we knew that this was our future going back in the past five years ago, we'd be like, how the hell could this ever happen? Yeah.

**SPEAKER_01** *00:35:06*

Yeah, absolutely. I mean, it shows obviously real depth of understanding, and it also, I think, shows the power, and this is one of the ideas that I'm kind of chewing on a lot right now, of deep integration of modalities. I think a huge question, this has kind of become a little bit of a stump speech for me, is, you know, what does superintelligence look like? it's hard to predict, right? I mean, it's, it's sort of, I think for many people, a very vague notion. Um, and I wouldn't say I have like a super crisp answer, but I think one candidate answer is you take a frontier model of the sort that we are familiar with today and you integrate in a similarly deep way,

**SPEAKER_01** *00:35:55*

a bunch of different modalities instead of, you know, just the, you know, the image modality that we're seeing demonstrated here. Like imagine if, Instead of the text and image being so deeply integrated, you had text and text. interaction of biological molecules so deeply integrated or, you know, predictions about the evolution of a cell, like the next transcriptome state of a cell. We have seen, and there are plenty of narrow models that can do wondrous things, right? Alpha fold and, you know, many, many, many more that are developing a sort of Sometimes I call it intuitive physics for all these other problem spaces such that,

**SPEAKER_01** *00:36:43*

you know, they can take a DNA sequence or a protein sequence and predict how these things will fold up in 3D space, which like people can't do or even predict how they're, you know, they're going to form into a complex or how they're going to interact or how they'll sort of cohere together around some metal, you know, ion at the center. Like, it's getting really quite amazing what these things can just sort of spit out from a little bit of data. But right now, at most, an AI can call that as a tool, you know, can make like an API call. And this is sort of analogous to what we used to have in ChatGPT, where, you know, the language model could call Dali with a prompt.

**SPEAKER_01** *00:37:21*

Okay, the user has asked for an image of this. I'll write this long prompt and try to capture what the user wants and get it back. But, you know, as we just talked about at Waymark, like... It never looked like them. It was never really quite what they wanted. There was this super lossy bottleneck due to this sort of arm's length API call or tool call type structure between the language model and the specialist model that just really limited what you could get out of it. And now you see this integration and an explosion of possibility. And I think... One good candidate or at least one mental model I found super helpful for what a superintelligence might look like is do that again for 20 more modalities,

**SPEAKER_01** *00:38:07*

most of which we don't have. We do still have the image modality. Not all of us can draw at this level, but we can at least kind of visualize and we know what's right and wrong when we see it. But when we get into sort of how is a cell going to respond to a certain perturbation, You know, we're starting to have models that can do that. We can call them as tools and interact with them in this sort of, you know, iterative way. But we have not seen the latent space, deep integration mind meld between a sort of broader reasoning system and one of those narrow systems.

**SPEAKER_03** *00:38:38*

To give some context for the audience, you're talking about this because GPT-4.0 is actually a breakthrough in integrating. It's not just drawing a diffusion model where it's saying, what is this pixel likely to be once I do it at a finer grain resolution? It's more like it's somehow simultaneously thinking about the prompt using GPT-4.0. It's thinking about the prompt. It's thinking about the text separately, right? Because they like made some improvements somehow to text rendering by actually like understanding how to make exact text shapes. Like we don't really know what they did because it's a secret, but we know that it's not just like naively predicting image.

**SPEAKER_03** *00:39:11*

It's like drawing and thinking.

**SPEAKER_01** *00:39:14*

Yeah, there have been some interesting, we could even pull a couple of these up, but you know, they demoed this almost a year ago, maybe even a little more than a year ago now for the first time, and Greg Brockman put out a tweet showing a person at a blackboard with handwriting, and this image was generated by GBT4O, and the handwriting on the blackboard is like, what if we model... text plus image plus audio all jointly and so there's you know there's some deep integration that is happening where there's like a shared latent space and you know the whether an idea is presented to the model in text form or an image form or in audio form it's all

**SPEAKER_01** *00:40:01*

converging into some shared space of understanding that is much higher dimensionality and allows for much richer communication across these modalities than a simple prompt to an image generation model previously did.

**SPEAKER_03** *00:40:19*

Yeah. So then I tweeted a couple days after GPT-40, I just said Fiverr stock holding steady this week, which it's still holding steady last I checked. So what do you think of that? I mean, it's already gone down a lot. It's already down to like an 800 million market cap. I think it used to be 10 billion plus. Don't you think it should fall farther when GPT-40 comes out?

**SPEAKER_01** *00:40:41*

Well, it's going to be a challenge. I mean, I have... Maybe too early for me to say, I have an episode coming up next week. I should be recording with the CEO of Fiverr. And, you know, they're not sitting on the sidelines of AI by any means. You know, they are basically every aspect of their business. They're trying to reimagine with AI, including like how the service providers sign up and present themselves. You know, they provide AI gig support for you to define your services. They have... You know, similar things on the buy side, like to help you flesh out your requirements and make sure that you're like actually, you know, properly asking for what you need.

**SPEAKER_01** *00:41:19*

I assume that they have a lot of AI matchmaking going on behind the scenes to try to, you know, grease the wheels of the marketplace.

**SPEAKER_03** *00:41:28*

Sure. Yeah. I mean, and it's already kind of low valuation already. Right. So people are just saying, look, as long as there's some chance that humans will be in the loop somehow, then this business will have some value and it's already low. So, I mean, it makes sense.

**SPEAKER_01** *00:41:40*

Yeah, they have an interesting thing called Fiverr Go too that I have just been exploring a little bit, which is like, it'll be interesting to see how people take to this, but it's sort of things like you're a voiceover artist, they'll clone your voice and then allow you to provide an AI version of your voice where like a human, you know, gets properly paid. And, you know, some, obviously for creators that is like upside, right? Their goal is to, you know, make the creators indispensable i think that's how they put it so right you know will people pay though you know it's the ratio between my my like original human voice over 99 bucks and the like three cents or whatever from uh 11 labs leaves a

**SPEAKER_01** *00:42:25*

lot of room how much more will people be willing to pay and like is that going to be sustainable to know that like some underlying human was you know in some sense justly compensated um i don't know that reigns to be seen but

**SPEAKER_03** *00:42:38*

I will say this. I went to Fiverr to try to get a YouTube thumbnail for an episode of Dunabates. And I also went to 99designs and I got OK work. And it was like it took my attention, right, to like review the submissions and talk to them. And now I don't think I'll ever go back from GPT 4.0 and, you know, maybe some tweaking in Photoshop. But I'm pretty sure I'm done with Fiverr for that particular job.

**SPEAKER_01** *00:42:58*

Yeah, I think a lot of it also is just arbitrage. You know, one of the... I recently gave a talk to a bunch of students about the possibility of working as an AI scout. And one of the things I told them is, you know, don't apply for grant funding. If you want to be an AI scout, instead you should live off the digital land. And what I mean by that is like, you know, AI can do just straight away. A lot of the jobs that get posted on Fiverr and, you know, Upwork 2 and whatever. And so like... why is that happening? It's because why are people still posting those jobs? Like they don't know, they don't know how to use these tools. They don't know where to go.

**SPEAKER_01** *00:43:34*

Um, but if you do and you can go just use AI to deliver quality work, um, you know, I think, I think praises will come down. It's definitely like a deflationary phenomenon, but at least for the foreseeable future as like the, uh, options in AI are overwhelming, it's going to be worth it to a lot of people just to pay somebody who knows what the right tool is to use. That's a lot of the work that I do commercially. Sometimes I come up with a really creative or insightful solution. I like to flatter myself. But more often, it's like I just have a pretty... you know, as close to comprehensive as anyone can maintain these days, again, if I'll flatter myself,

**SPEAKER_01** *00:44:16*

sense of like what the tools are. And that's really what they're paying me for is just like my knowledge of what is the right tool to use. And then, you know, they use it and then they can sort of feel confident that like they got the best available AI option. So, you know, a lot of what goes on, if I ever might shift toward that, but there's at least, you know, probably still some volume there for a while.

**SPEAKER_03** *00:44:36*

Exactly. Now, when you bring up that you're such an expert at the tools, you know, I totally agree. And I think people should hire you for your expertise based on that if you're if you're doing any consulting. But it also reminds me of, you know, it's like how long will this last where expertise in the tools is going to be a competitive advantage? Probably not that long, right?

**SPEAKER_01** *00:44:52*

Yeah, no, I agree. I mean, it's coming for all of us.

**SPEAKER_03** *00:44:56*

Yeah, Naval tweeted yesterday this image where in his mind, he's like, you know, that classic image with the astronaut where there's an astronaut shooting Earth and Earth is labeled jobs and the astronaut with the gun says AI, like AI is killing the jobs. And then there's another astronaut behind him saying AI jobs, right? So you can get a job where you can like work the AI and that'll actually defeat the AI, like AI jobs gets to shoot the AI. But it seems to me like you want to add another astronaut behind AI jobs saying AI again, right? Because then AI will just learn how to do the AI jobs. Yeah.

**SPEAKER_01** *00:45:25*

Yeah, I totally agree. I mean, I think that, you know, I hope that what I'm doing, first of all, there's a question of timeline. So like, you know, exactly how fast does that happen? Um, I tend to talk about the shorter range of the timelines that I actually believe. Um, so if you said like, you know, when does transformative AI arrive for some definition, I might say, you know, two to five years might be my like 80% confidence range, but I usually kind of try to think and talk more about the two years just cause that seems like, you know, better to put that time pressure on myself than, you know, and play for that. And if I have more time, like, great.

**SPEAKER_01** *00:46:07*

Um, i hope that what i'm doing and i hope that and i think that what like other ai scout type people would do over these next couple years is you know is an ai job um that might be really socially valuable because i think we just have a lot of work to do to like characterize the ais you know and just know what's going on with them broadly so i think it is both a um you know, I think it's both like a job you can do that, you know, can pay the bills and potentially a really socially valuable contribution. But I do think it is, yes, a like relatively short, uh, timescale that that holds. And beyond that, you know, by anybody's guess really is, is as good as mine.

**SPEAKER_01** *00:46:52*

I ultimately think in a good scenario, we get to a world where you don't have to work to eat, you know? And I think like, that's a big part of why I'm excited about AI living in Detroit, you know, AI is not on everybody's minds. Um, I ask people pretty regularly, like if you didn't have to do the job you do to have the resources, you know, for the rest of your life, like, would you still do the work? And the answer is overwhelmingly no. You know, people are not like desperate to keep the jobs they currently have. So I feel like, you know, that would be ultimately a good thing. And yeah, I think the AI jobs thing is like,

**SPEAKER_00** *00:47:32*

transitionally maybe really useful.

**SPEAKER_01** *00:47:35*

But beyond that, I totally agree there's another AI coming for the AI jobs.

**SPEAKER_03** *00:47:41*

So speaking of AI jobs, let's listen to Amjad Massad. He tweeted, I no longer think you should learn to code. And he quote tweeted, this account of Vitruvian Potato that posts a lot of good clips from tech industry at AI. And Vitruvian Potato says, instead of learning how to code, Replit CEO Amjad Massad says, learn how to think, learn how to break down problems, learn how to communicate clearly. Okay, so this is a hot topic, right? Should you learn how to code?

**SPEAKER_01** *00:48:07*

My twist on this is I tell people you should not be afraid of code. And if something you want to do, including like, you know, living off the digital land as an AI scout, making money on Fiverr or whatever, requires some code, you should be very confident that the code that's required won't be, if you're willing to put in, you know, any modest effort, a fundamental barrier. Like anybody can get over that barrier today. I do think, you know, Yeah, it's my sense right now is that the market is tough already for junior developers. And I feel like in general, what I'm hearing from most people is a lot of denial and cope. You know, it's it's I definitely expect we're going to see a lot.

**SPEAKER_01** *00:48:51*

And one of the arguments is like, well, when software, when something becomes more valuable, you want more of it. So, you know, this is all very empowering to software developers. They're going to be able to create so much more software. We need more software. That's why it's been in such demand. So there's going to be, you know, more and more demand as they become more productive. I think that like logic holds for a little while, maybe. Although, the time to use such software is, you know, sort of questionable and like how much of it is ultimately going to be just dynamically written on the fly as sort of AI agents navigate the world and kind of interact with each other at some point.

**SPEAKER_01** *00:49:25*

Um, you know, ultimately feels to me like that trend wins more so than the, like they're more productive. So we want to hire more of them. And, you know, again, you see this, you look at cursor, like how many people do cursor does cursor employ? Not very many. Um, You know, a company like them would have been hiring at like insane pace not too long ago. But they're just like, we want the most, you know, cracked AI agent managers that we possibly can find. And, you know, that's going to be our team. I just did an episode with shortwave, which is an email client product. And they are aiming to keep their team at 15 for the foreseeable future. And this is a company that's got exponential growth curve right now and raised more

**SPEAKER_01** *00:50:07*

money on the strength of their exponential growth curve. But they're not... scaling the team so you know i did you look at some of these leading companies and you're like okay are they behaving in the way you know these are the people that know the technology best right they're the people that presumably are the ballpark

**SPEAKER_03** *00:50:25*

now is i think they just landed like a 10 billion valuation and their team sizes i don't even know like a dozen engineers right it's not many yeah i think it's it's

**SPEAKER_01** *00:50:32*

like for sure under 50 and i don't know exactly what the number but

**SPEAKER_03** *00:50:36*

yeah i mean that's yeah that's definitely an insane ratio i mean people people thought it was incredible when instagram sold for 1 billion and and their team was like a dozen but now we're like okay let's do it for 10 billion yeah i mean again

**SPEAKER_01** *00:50:49*

like these people should know best they you know they should be the best at at getting the most out of the ais you know if if it's true that like the software developers are so productive, you're going to want more of them. Then why wouldn't that be true at cursor? Why wouldn't that be true at shortwave? Uh, why wouldn't it be true at Replit? Replit's not that big either. They've built, you know, pretty crazy stuff, but I think there may be a hundred people, maybe a little more than a hundred people. Um, they predate, you know, the whole AI wave, uh,

**SPEAKER_03** *00:51:21*

Yeah. People were dunking on Amjad like Theo T3.gg. He tweeted, look at the screenshot from Hacker News. Replit is hiring engineers to automate coding. But people were pointing out, look, Amjad isn't saying he doesn't need to hire a software engineer today. He's saying that like in four years or whatever, right? By the time you finish college, is he still going to be hiring engineers? Maybe not.

**SPEAKER_01** *00:51:43*

Yeah, and I mean, it's just a question of number, right? Like, he's... We have told... Society has told people for the last... decade that you know you learn to code it's a path to a good income stable employment you know it's like it's the surest ticket to the american dream and so

**SPEAKER_03** *00:52:04*

much so that i've always thought of it as such right that's i think that's been like a pretty good source of my self-confidence is always knowing like look i can always code right so i can always park myself like anywhere in the world with a laptop right and yeah it has been true like a surprisingly high income right and i feel like in the back of my mind it's always been a source of confidence

**SPEAKER_01** *00:52:21*

I think it has been true. Um, I think it's been questionable sometimes when it's been like, uh, yeah, if your job gets, you know, eliminated, you can always learn to code. I don't know how realistic that's been for a lot of people that have kind of been sold that. Um, but that's maybe a different question, but now it's like, right.

**SPEAKER_03** *00:52:37*

I mean, that's the problem is right. It's not true. It's not true about every citizen, right. It's like, I'm, I'm cognitively fortunate or whatever, right. To have that like highly, uh, technical or one might say Aspie mind.

**SPEAKER_01** *00:52:48*

Yeah. And it seems to me that we might be headed for a situation where, you know, to just very roughly not, these are not meant to be like literal numbers by any means, but maybe we'll see 10 to a hundred times as much software built by 10 to 20% as many dedicated humans doing, you know, most of the high end work. Um, and you know, probably what we need in those humans is like the deepest, you know, hardest core experience possible. Cause those are the things that the AI struggle with the things that the, you know, bootcamp, uh, grads are learning of like how to create react components and, you know, make front end UIs like that's being commoditized very,

**SPEAKER_01** *00:53:32*

very rapidly. Um, you know, and like full stack rag apps, you know, or not rag, but full stack, you know, crud apps, like that's also being commoditized very, very rapidly. Um, When you're talking about, you know, deep tech, hard software, that's not being commoditized so much, but how many people work in that line of work? You know, my guess is the numbers go down and, you know, wish it weren't so, but I don't know how to see it another way.

**SPEAKER_03** *00:53:59*

Yep, yep, yep. Okay. And then let's see. So then Rohit Krishnan on the subject of AI unemployment. He tweets, considering AGI is coming, all coding is about to become vibe coding. And if you don't believe it, then you don't really believe in AGI do. And then Ethan Mollick replies, interestingly, if you look at almost every investment decision by venture capital, they don't really believe in AGI either, or else can't really imagine what AGI would mean if they do believe it.

**SPEAKER_00** *00:54:26*

Yeah, or else just have to deploy money somewhere and would rather continue to deploy as

**SPEAKER_01** *00:54:33*

if no AGI than return the money to investors. I'm not sure, I'm sure it's a mix, but I do agree that like most of the venture capital investments I see today feel like they're going to zero because, or just, or at least not zero, maybe too strong, but like, seems like it's going to be hard to achieve venture returns when, you know, the AI platforms just seem like they're going to be sort of the black holes into which everything is going to collapse.

**SPEAKER_03** *00:55:08*

Yep. Now, here's my candidate for best tweet of the week. Peter Levels says, being an entrepreneur now has more job security than a job. I think I agree. Right. Because like when I when I see unemployment, like, yes, there's robotics, like maybe plumbers will be the last ones to be replaced unless it's a teleoperated robot. But like putting robotics aside or putting like physical world stuff like, oh, you got to climb a tall pole. Right. That'll be like the last job in order to do a repair. Putting that aside, if you just look at, let's say, white collar work or work at your laptop. It does seem like the tide is rising, and I think I'm on the same page as Peter where,

**SPEAKER_03** *00:55:43*

like, entrepreneur is going to be the last one standing because it's, like, by definition, it's just, like, the ability to know where to scurry to to, like, be able to make the next chunk of money.

**SPEAKER_00** *00:55:54*

Yeah, I think that seems apt.

**SPEAKER_01** *00:55:55*

I mean, it's a... Again, I sort of feel like we need to start to wrap our heads around a new social contract. We can't all be... you know, entrepreneurs scurrying around looking for, you know, change in the couch of the broader AI economy.

**SPEAKER_03** *00:56:12*

I mean, you and I are, to be honest, in a pretty good position to be like that, right? I mean, we're kind of good candidates to be like the final scurriers.

**SPEAKER_01** *00:56:21*

Yeah. I mean, I'm certainly much less worried about myself than I am, you know, many other people who, you know, don't have the sort of generality of skills or you know just kind of uh aren't as accustomed to like taking on whatever random you know thing happens to be next and in front of them as as i've become over you know years as an entrepreneur so right but but you know i'm

**SPEAKER_03** *00:56:44*

becoming a little bit of a coding boomer because now that i'm like i'm using cursor um i'm not using the very latest like i'm not using windsurf or code buff uh why comedy or company um but i'm using cursor and I still am manually editing my code line by line. Like, yes, I accept suggestions, but I'm still manually editing line by line. And my understanding is that the kids these days, they try to be hands off. Right. So they try to just entirely just talk to the editor. Right. And I think even Andre Carpathy is trying to do that now. Right. So I haven't done that yet. I'm like nitpicking at the individual characters of my code. I'm like a boomer.

**SPEAKER_01** *00:57:16*

Yeah. Well, you're probably a better coder than I am. And that probably does play into it. You probably have a higher sense of like craft and, you know, pride in the work. Interestingly, I'm more precious about my writing and I'm much more willing to engage that way with code. So I do like the writing task that I do most often is an intro to the cognitive revolution. And I'll, I do use AI to generate the first draft of that. I try to use AI and everything I'm doing just because I need to, I need to find ways to do it, if only to learn, even if it's not useful. Increasingly, it's almost always useful. So I context stuff Claude. My best solution is still a pretty simple one.

**SPEAKER_01** *00:57:57*

Just collect a bunch of previous essays. And initially, I was writing them totally from scratch. Now they're like the refined versions of what Claude has given me. But paste those in there as examples, along with the transcript. And I just say, adopting the style, tone, voice, and perspective represented in the essays write a new one for the attached transcript uh and then sometimes if i have other things on my mind you know that the model is obviously not going to know or not going to be able to to guess um that i indicate that as well and have it write it um when i do that with code i'm always like you know sometimes it'll get wrong enough and i'll be like okay that's not what i meant you

**SPEAKER_01** *00:58:34*

know do something different um but i almost never edit at the at the, you know, line level. Um, I, you know, if I, if I flatter myself, I would say that's because I'm, you know, uh, good at staying in touch with youth culture. But then when I look at my behavior on the writing side, I'm like, Hmm, maybe it's just that that's where I have identified, I developed like a sense of identity and pride in the details of the output. Um, And I'm not sure that that really even matters to the audience. Frankly, I think like a lot of times I probably could just read what Claude wrote and everybody would be fine. But I care. And so I do go through and edit and, you know,

**SPEAKER_01** *00:59:13*

keep decent chunks of what it wrote, but also like massage and, you know, refine word choice and try to make it truly my voice. And so maybe it's, you know, to maybe there's sort of a almost disadvantage in adopting technology in some ways where you feel like you have a distinctive voice that you, you know, care about and want to maintain versus in areas where like for me with code, I don't, I've never cared about, you know, the details, the craft. It's for me, it's like, make it work, move on, you know? Um, and so, yeah, I'm, I'm in the camp of basically no line edits on the code side. Um, but still haven't been able to get over my own, you know, preciousness on the writing side.

**SPEAKER_03** *00:59:54*

Totally. When I'm using these tools, also, I think back to the first decade of my career, we used to not even have Prettier. And I know there were like fancy IDs that would indent your code. Prettier is like you save your file and automatically indents your code. I used to spend a good amount of brain cycles thinking about my indentation.

**SPEAKER_01** *01:00:11*

Yeah, I mean, syntax errors were not always, you know, necessarily super easy to find. Like, even just color. I'm old enough to remember, you know, color highlighting being like at one point.

**SPEAKER_03** *01:00:22*

Yeah, like editing a notepad where every character is white. Yeah, you don't know enough. Like, highlighting the parentheses or whatever.

**SPEAKER_00** *01:00:28*

Yeah, I think those tools did predate my start encoding,

**SPEAKER_01** *01:00:31*

but I didn't necessarily know about them at the very beginning. So, yeah, to say we've come a long way is obviously a major understatement. Yeah.

**SPEAKER_03** *01:00:40*

All right, so here's Gary Marcus. He is known for not being that impressed with AI progress and thinking that we have, I don't know, more than a decade before the singularity, which is like the pessimist feud now. So he recently tweeted, breaking SoftBank is valuing open AI, which has never turned a profit and which faces increasing competition and price wars at $300 billion. That's more than the market cap for Chevron, Salesforce, Philip Morris, Cisco, Wells Fargo, IBM, Merck, McDonald's, General Electric, PepsiCo, and AT&T. It's more than 50% higher than the valuations of Walt Disney, Qualcomm, Verizon, and American Express and significantly more than the market caps of Boeing and

**SPEAKER_03** *01:01:17*

Lockheed Martin put together. Stay tuned to see whether they can make that valuation make sense. And yeah, I think it's a $40 billion route. It's, you know, unprecedented. I mean, that is quite an achievement for Sam Altman and company to, you know, within less than a decade, suddenly have a company that's worth more than Disney and McDonald's.

**SPEAKER_01** *01:01:35*

Yeah, I think this is also maybe a breakthrough for Gary Marcus in that I don't detect any misinformation or willful denialism explicitly in this tweet. So... You know, I think there is an interesting question here around how should one be modeling the valuation of these AI companies? It's, like, pretty reasonable in my view to say if you sort of discount the extreme upside scenarios of AGI or superintelligence or something, like, are they really going to be able to sell enough tokens at... you know, anything like the current model to make the whole thing pay off.

**SPEAKER_01** *01:02:20*

Like that is pretty questionable to me. And the price wars are pretty brutal. And the models do become commoditized pretty quick. You know, the fast follow effect and the sort of power of an existence proof and how much easier it is for people to sort of get to where you've got based on the fact that they know where you got. Like that is proving to be, you know, a pretty powerful thing. fact of of the world so it is all kind of in their next generation right like that i i think or maybe not all but i think a lot of why does this make sense is the idea that you can maybe think about open ai is like a at 300 billion dollar valuation there may be a you know maybe there are 90 chance to go to zero and a 10

**SPEAKER_01** *01:03:06*

chance to be three trillion maybe they're maybe it's even like more extreme than that maybe they're like you know, 90% chance or maybe they're 95% chance to go to zero or 99% chance to go to zero, but 1% chance to be like 30 trillion. And, you know, that happens if they just achieve breakthroughs that are just so dominantly valuable that, you know, they become sort of a true nexus of the world economy.

**SPEAKER_03** *01:03:29*

Yeah, and to be honest, if doom doesn't happen in the next 10 or 20 years, OpenAI being a $30 trillion company, there is a 1% chance, right? Hell, I'd say there's a 10 to 30% chance of OpenAI going to 30. So it is actually pretty straightforward using that kind of expected value math to back out a $300 billion valuation. Even if you don't go to the extremes, even if you just look at OpenAI's projections, if you treat those as believable, which I don't even think they're that crazy, but their projections that their revenue will go from like $14 billion, I think they're up, at 14 billion per year, they're going to grow to 100 billion per year in 2029. And, you know, who knows, maybe it'll take till 2031, maybe it'll never happen.

**SPEAKER_03** *01:04:06*

But let's say you believe 2029. Well, if they're making 100 billion a year top line, you can imagine the valuation might be a trillion plus. So if it's 300 billion now, you're basically saying, hey, there's a pretty good chance that in four years, I'll, you know, triple the valuation, which is pretty standard for a venture capital type investment.

**SPEAKER_00** *01:04:25*

Yeah,

**SPEAKER_01** *01:04:25*

and I think one other thing to kind of keep in mind, too, as we think about certainly open AI, and I think, honestly, most of these frontier companies is they don't really care about the money. It's not really about the money for them at all. Like, open AI power. Yeah, I tend to model Sam Altman as wanting to be a hero.

**SPEAKER_03** *01:04:48*

Yeah, I do think at this point most of the engineers do care about the money. I'm sure they have other visions too, but I mean, look, how could you not? I mean, I'd care about the money to some degree.

**SPEAKER_01** *01:04:58*

Yeah, I mean, I think they care about the idea, and I'm sure that a lot of... Individuals, you know, with vested stock have probably taken some money off the table in this round. And like, I'm sure that they care about like, you know, buying a nice house in San Francisco and whatnot. But, you know, Sam Altman has said publicly once quite clearly, quite clearly that I saw, I don't care how much money we burn. He's like, I don't care if we burn $5 billion, $50 billion, $500 billion. We're making AGI. It's going to be expensive. It's going to be totally worth it. And I think that basically is the right way to think about them is they're much more focused on transforming the world than they are about making their own balance

**SPEAKER_01** *01:05:48*

sheet work. It doesn't really... matter, you know, certainly Altman is like already very wealthy. I don't think he really cares about that. I think he wants to be a hero in the history books, possibly like personally live forever and, you know, whatever that whatever his like personal bank account is between here and there i

**SPEAKER_03** *01:06:09*

think is like not a not a really drive yes i agree that it's missing a lot of the picture to be like sam altman is doing a big cash grab right i think there's definitely more to the story than that um okay so next gary marcus tree he says she says look looking like the market is finally over the ai hype and he's got a chart of nvidia over three months the stock went from a peak of around 150 down to 104.05 so i'm embarrassed to say i went long when it was at 150 like i bought some options like i'm kind of uh destroyed here how about you

**SPEAKER_01** *01:06:43*

I don't trade at all. I participated in one little investment club with high school friends of mine. And I've made one stock recommendation all time, which was NVIDIA two and a half years ago. So that's literally my only track record on actual trades.

**SPEAKER_03** *01:07:05*

Well, look, I also bought NVIDIA about two years ago when it had a really nice pop. But then the problem was I kept buying. Right? It's all about... It's so easy to think you're a genius in the market and then screw it up. Right? It's like exit and you gotta know when to exit.

**SPEAKER_01** *01:07:18*

It's too consuming for me. I played poker in college and the biggest lesson I took away from that is like... It's just not a healthy lifestyle for me personally to have a sort of intensive daily activity where there's, like, a single number, you know, that I look at at the end of the day where I'm like, oh, fuck, I'm down, you know, whatever percent today. Like, I'm terrible. The swings of it were just not healthy for me to –

**SPEAKER_03** *01:07:45*

Yeah, yeah. So for the record, in case the audience is interested, I do put most of my stock and bond portfolio in index funds that I don't touch. And so what I do is I have the naughty portfolio and the nice portfolio. And the naughty portfolio is like 10 to 20% of my portfolio. And I basically just only check that. I don't even want to open the other portfolio. And it's worked reasonably well for me. Like, is my total return going to be as high as if I just had the entire nice portfolio? Probably not. But it's been a pretty good combo for me.

**SPEAKER_01** *01:08:14*

Yeah, I think that makes sense. My dad does that too. I'm pretty sure his naughty portfolio is lagging his nice... Right, exactly.

**SPEAKER_03** *01:08:21*

But... I can definitely tell you my naughty portfolio is lagging. And there's been moments where I thought I was a genius, you know, like NVIDIA, Tesla, but at the end of the day, it's lagging.

**SPEAKER_01** *01:08:30*

Yeah, I mean, I think, you know, to respond to Marcus... I was just at the Nvidia event a couple of weeks ago in San Jose. Um, I would say the hype is, you know, is going full steam. Uh, he should not, uh, like, you know, maybe Gary Marcus's job of professional AI denier will be the last, uh, to go. Um, I think the AI, you know, hype will continue for the foreseeable future. And, um, You know, I would interpret this chart as more just part of a general contraction due to fundamental uncertainty in the global economy due to, again, he who must always be named. And I'm sure, you know, Kerry Marcus at another moment also would like happily blame that guy for,

**SPEAKER_01** *01:09:17*

you know, bad developments. But this, you know, this seems to be more of a story than the AI hype being in any sense over.

**SPEAKER_03** *01:09:27*

Yep. Yeah, that's fair enough. All right, look at this one. Lethalintelligence.ai. This is actually my friend Michael. He's tweeting about how Connor Leahy finally got a haircut. So this is Connor Leahy with a haircut. This is what he normally looks like. Before... After. He looks really good. I think this new hairstyle is working. Yeah. Um...

**SPEAKER_01** *01:09:56*

I mean, I guess one interesting question here is, you know, to what degree people should sort of moderate their presentation to try to appeal to a mass audience. Certainly, I have had the thought, and I imagine many people have, like, not just for him, but including him and for some other, you know, notable AI commentators, like... Fedoras? Yeah, maybe just try to be a little more presentable. I don't know, though. On the other hand, I don't know. It's a big world.

**SPEAKER_03** *01:10:29*

I mean, I'm certainly on that train here with Doom Debates, right? I mean, I've got a relatively good background setup. I try to wear upscale casual, and I always encourage guests, especially when they want to come debate. The advice I always give them is, look, if you wear nicer clothes, it's just going to give you an advantage where people think your arguments are better.

**SPEAKER_01** *01:10:48*

I mean, I could probably take that advice.

**SPEAKER_00** *01:10:53*

As you can see, my Fike Edith could definitely stand to be improved, but... Yeah, I don't know. In some sense, it's probably ideal if, you know, it kind of gets a trim.

**SPEAKER_01** *01:11:09*

On the other hand... He's a pretty effective communicator, and he certainly is, like, invited on a lot of, you know, good channels, and he's been on the BBC, you know, quite a few times from what I understand, so it does seem like what he's doing is working for him, and I guess, you know, if there's any... reason to think that, like, ideas still matter in today's society, you know, for all of the sort of dysfunction we have in the public discourse, you know, maybe you can find that cause for optimism in the fact that, you know, somebody who presents as he does is, like, is taken pretty seriously, right? I mean, he is invited on by mainstream media. So...

**SPEAKER_01** *01:11:51*

maybe he'd get even bigger mainstream media spots, or maybe he'd land better with more middle-of-the-road people with a different haircut, but what he's doing does seem to be working for him.

**SPEAKER_03** *01:12:04*

Just to clarify for the audio listeners, this is an April Fool's tweet. So first, it looks like Connor got a haircut and he actually looks surprisingly normal and presentable. And then in the next tweet, you see what he normally looks like. And the original account is saying, sorry to disappoint. It was an April Fool's. You know, John Sherman actually asked Connor to his face. He brought him up on the For Humanity podcast and he was like, Connor, you're such a good communicator. Why can't you just look more standard, right? Like present yourself in a more standard way so that you don't set off people's like weirdo detector with your hairstyle, like super long hairstyle.

**SPEAKER_03** *01:12:38*

And Connor was like, basically what you said, he's like, well, this is kind of an iconic look for me and it's just what I like and I think it's working. So maybe he's right. I mean, there's definitely something to being iconic. Like once people recognize you and they know you for something, maybe you just want to stay with that brand. I don't know, but I will say that I personally will, I'm happy to take any advice on how to look more mainstream. And, you know, I want to eliminate the objection of like, well, Liron looks weird, right? So I want to blend in with the normies.

**SPEAKER_00** *01:13:10*

I don't have any feedback for you. I think you, as far as I can tell, you're blending with the normies.

**SPEAKER_03** *01:13:16*

Next. Successful deception. All right. What do we got here? We can head to... I could do this one. I think this is pretty interesting. Okay, so the AI not kill everyoneism memes account tweeted, the sixth mass extinction. What happened the last time a smarter species arrived? To the animals, we devoured their planet for no reason. Earth was paper clipped by us. To them, we were paper clip maximizers. Our goals were beyond their understanding. Here's a crazy stat. 96% of mammal biomass became either our food or our slaves. We literally grow them just to eat them because we're smarter. We like how they taste. We also geoengineered the planet. We cut down forests, poisoned rivers, and polluted the air.

**SPEAKER_03** *01:14:01*

Imagine telling a dumber species that you destroyed their habitat for quote-unquote money. They'd say, what the hell is money? AGIs may have goals that seem just as stupid to us. Why would an AGI destroy us and make paper lips? And the post goes on. But you quote tweeted and you said a profoundly underappreciated point.

**SPEAKER_01** *01:14:18*

Yeah. And I think maybe if there's one extension to that point that I would highlight, it's that we did all that basically by accident or at least with no high level coordinated plan. This was just the result of people going about their business, you know, and kind of fanning out and like trying to carve out a decent life for themselves in, you know, whatever environment was possible. currently the frontier as we sort of colonize the globe as hunter gatherers and you know then gradually establish civilizations all over the world as well and you know now we're here it's like i think people are who sort of take the you know obviously the paperclip thing was always you know meant to be uh a little bit of a caricature

**SPEAKER_01** *01:15:03*

i think that is fair to say um But I think people who sort of dismiss it as, you know, just ridiculous should really take more time to think about our own history. You know, we have accidentally caused a mass extinction. We regret it as we are doing it. You know, we have organizations within society now that are, you know, fully dedicated to preserving endangered species, sometimes even specific endangered species, you know, who put, like, fanatical energy behind this. And yet, it still continues to happen. And most of the time, it's not, you know, occasionally, it was also like... I mean, it never was it sort of a master plan. Almost never.

**SPEAKER_01** *01:15:49*

Maybe a very few exceptions you could find where there was some sort of strategic idea to eliminate a certain species. But vast majority of them either happened by just like overhunting, you know, and kind of gradually like now there are no more mastodons or whatever, or by like just literal accident of environmental degradation. Just. just sort of in the course of our business, we just transform the environment enough that things, you know, just don't work anymore. I think you go to like coral reefs, you know, you go to the Great Barrier Reef and you see how much of it is bleached. And it's like, everybody loves the Great Barrier Reef, you know, find me anybody who's,

**SPEAKER_01** *01:16:25*

you know, who's hostile to the Great Barrier Reef. But it turns out, you know, you carbonate the water a bit, it gets a little bit warmer. And next thing you know, like the coral can't really survive there in the way that they used to. So, I think my model of... And it's not even a model, but my sort of... The way I try to think about how X-Risk could manifest itself is basically just that there's an incredibly vast space of possibilities, and a lot of those are incompatible with human survival, certainly flourishing, and... if you sort of integrate over all those vast possibilities,

**SPEAKER_01** *01:17:11*

even if none are like particularly likely, then you got to in aggregate, get to some, you know, state where like, yeah, we could definitely see an AI society, maybe not instantly, maybe not in one of these like hard, you know, um, takeover or, you know, sudden everybody dies at once type of situations, but over a not too long of a time. I mean, again, we're just a blip in geological time, right? That's why it's a massive, because they can't adapt. The speed is the thing, right? We are changing the environment faster than they can adapt. If the same changes happened over a million years or a billion years or whatever, instead of 10,000 years or a thousand years,

**SPEAKER_01** *01:17:50*

then the many of these species would have some chance to evolve and some version of them might continue to exist. but the speed is the thing and the sort of blindness to it is the thing and the sort of out of left fieldness of it is the thing. And so like, could that happen to us via some AI process that just kind of takes on a, you know, an unstoppable momentum, you know, and, and isn't like designed to destroy us, but just kind of makes conditions, you know, very difficult for us on a timescale faster than we can adapt to that. Like, I think, again, look at our own history. We've done it. Why wouldn't the AIs that we're creating pose at least some risk of doing it?

**SPEAKER_01** *01:18:36*

And again, they don't need the same things we need, right? They don't need oxygen in the atmosphere. Amen, amen. They don't need clean water. They need cooling systems, but they don't need clean water. So there's just a lot of things that aren't going to be essential to their survival that are essential to our survival.

**SPEAKER_03** *01:18:54*

Exactly. And I always like to point out a computer chip is not also simultaneously trying to maintain cellular life. When you think about how pathetic the brain is, every neuron also has to do double duty as a life form. It's pretty ridiculous. There's very little specialization of labor there when you take a cellular life form and try to also make it think. We did it. Nature did it. But it's a weird situation. It's a kludge.

**SPEAKER_01** *01:19:21*

Yeah, I think your previous episode with Andrew Critch was quite interesting. I think he's a very interesting thinker in emphasizing longer-term doom scenarios as opposed to short-term. And he, of course, doesn't dismiss or downplay the short-term loss-of-control style doom scenarios either, but... He's shifted his attention to longer term doom scenarios. And, you know, he obviously described his own work better than I can, but the sort of possible decoupling of the human economy and the AI economy and the need to sort of create a protected class or a protected set of of industries or types of activity that.

**SPEAKER_01** *01:20:06*

humans depend on that ai's don't and he includes in there like healthcare which is what he's you know specifically working on and education and protecting the environment like the ai's don't need any of those but we do exactly yeah and he's you know in most circles would pass as a doomer though um i think he's maybe not uh i don't think he's quite into the 90s but um you know he's he definitely takes all this stuff extremely seriously yep

**SPEAKER_03** *01:20:32*

All right, somewhat related. So a couple months ago, Beth Jesus tweeted the speech by J.D. Vance. He said, this may be the most EAC speech of all time, unfathomably based. And he's quoting J.D. Vance saying, the future is not going to be won by hand-wringing about AI safety. It will be won by building. So, you know, it's like a very rah-rah, like, don't worry about the safety. It's all about unregulated AI so that we can be the technological leader. So, of course, the leader of the accelerationists really liked it. So then Ayla quote tweets and she says, we're all dead. I'm a transhumanist. I love tech. I desperately want aligned AI. But at our current stage of development, this is building the equivalent of a planet size nuke.

**SPEAKER_03** *01:21:15*

The reason is boring and complicated and technical. So midwits and power don't understand the danger. So I agree with Ayla on the sentiment of like, we're all dead with high probability, right? Not 100% probability, but like very significant probability. Like we don't seem like we're slowing down doom. I agree with her on that. I did actually disagree with the last part where she said the reason is boring and complicated and technical, so midwits and power don't understand the danger. I don't actually think the reason is boring and complicated and technical. I think the reason of building a smarter intelligence is dangerous is actually pretty simple and intuitive.

**SPEAKER_03** *01:21:45*

What do you think?

**SPEAKER_01** *01:21:47*

Yeah, I think so. It... It's strange that people... I think the average person does seem to get it pretty intuitively. And it is worth keeping in mind for everybody who's sort of in the AI comms and narrative war arena that the public at large... is intuitively pretty skeptical of this stuff, is like pretty primed by, you know, narratives that they've seen, Terminator and otherwise, to think, geez, this like could go very badly wrong. And obviously people can, you know, criticize the quality of those narratives. But I think that most people do have a pretty intuitive sense that if we build a

**SPEAKER_01** *01:22:32*

super intelligent AI, like that's a dangerous thing. And Yeah, I don't think I personally don't try to get too technical in part because I think like, again, this sort of, you know, vast space of probabilities and, you know, my my sense of like and both, you know, one thing I've noticed, too, that's interesting recently is both sides sort of feel like they're playing whack-a-mole. You know, everybody is sort of asking them, well, give me like a concrete scenario where this goes so badly. And, you know, then it's like, oh, well, I don't really buy that scenario. It's like, well, yeah, but there's like an infinite space of scenarios and I'm just kind of picking out one.

**SPEAKER_01** *01:23:09*

I don't think that's actually particularly likely either, but I think it's sort of, you know, it's an attempt to represent a super broad space that's like super diverse. And then it also kind of happens on the other side where it's like, give me a thing where this goes well, you know, and people will try to describe something. Exactly. And then you're like, well, I don't really think that sounds very likely. And then it turns out, like, often they didn't think so either. They're kind of like, well, yeah, I don't really know what the feature is going to look like, but this was just one idea that I had about how it might go well. And, you know, I think this is why they call it a singularity, right?

**SPEAKER_01** *01:23:37*

We really just are coming onto something that is unprecedented enough that we can't be confident about what life is going to look like on the other side. I mean, you know, just like, even if you were smart, you know, even if you were as smart as humans are and you were somehow present before the rise of humans and you were to say, like, okay, you know, something human-like is going to come on the scene, like, what's the world going to look like in... 10,000 years, you know, what's the impact of civilization going to be on nature? I think you would have had a very hard time predicting it. And, you know, the Neanderthals might have had a very hard time predicting what,

**SPEAKER_01** *01:24:14*

you know, the arrival of the humans, you know, our species of human was going to do to them. And I think we just have a very hard time. I don't think anybody has great answers to what the future is going to look like.

**SPEAKER_03** *01:24:28*

I really like that reversal that you did. I've never tried that where somebody's like, look, I just want a specific plausible scenario of doom. And I can give them a scenario. Like there's recently a good published scenario of how the AI incrementally takes over. And there's like a company that its AI goes rogue. I don't even remember the details. But anytime somebody doubts those details, it's like, that's fine. I'll give you more details or we can tweak my details. But also it's your burden of proof to give me a good scenario. And I get to nitpick that too. Right. So it's a symmetrical situation.

**SPEAKER_01** *01:24:55*

Yeah, totally. I recently tweeted about this and just said like, what's the best case that we can build super intelligence and it will be fine. And I got a couple of things actually that I do have still bookmarked and need to read from, you know, people that I, you know, take seriously enough that I want to read their actual answer. Um, but you know, it's remarkably few answers, remarkably few people have even attempted to answer that question. Um, Yeah. So it's a real void out there in terms of, you know, positive visions.

**SPEAKER_03** *01:25:29*

Yep. So Paki McCormick quote tweets Ayla. He actually ratioed her because Ayla's original tweet has 3.8k likes and then Paki's tweet has 8k likes. So it really resonated with people and I actually empathize why. Paki writes, I feel like I'm taking crazy pills. Do people have access to much different AI models that I'm using? They're great, very cool, but they qualitatively don't feel like they're on a path to world domination or destruction with more scale to me. What am I missing? So, I mean, I empathize with the vibe, right? Which is just like, you know, Aayla's talking about Doom. But if you play with AI today, it's like very friendly. It's very useful.

**SPEAKER_03** *01:26:07*

You can turn it off, right? It's very subservient to you. So I definitely get his vibe.

**SPEAKER_01** *01:26:12*

Yeah, one thing that I always kind of wish, in some ways, people had more experience with is using a purely helpful model. I happen to, you know, this is another one of my Forrest Gump, you know, stumbling. Purely helpful meaning like amoral, right? Like you had GPT-4 Raw. Right. The, you know, the... Three holy trinity H's of helpful, honest, and harmless basically describes what the AI companies are going for today as they shape the behavior of their models. But... you know, you don't have to do the harmlessness part. You can just do the purely helpful part. And the first version of GPT-4 that I tested, um, and if people want to hear this history,

**SPEAKER_01** *01:26:58*

there's a long version of it out there on the podcast feed, but basically I was, you know, just an open AI customer at the time. They sent us a preview of GPT-4 when it was like very much, you know, just hot off the presses. I don't even think at that point they understood fully how powerful it was. Um, But they sent it out to customers in purely helpful form, meaning it would not refuse anything. They had not had any refusal training. It was purely designed to be helpful. Just get the highest score in terms of, you know, user feedback that it could. You know, it had been trained on RLHF, so it was not just the base model next token predictor. It was an instruction following helpful assistant, but helpful on whatever you asked it to do.

**SPEAKER_01** *01:27:43*

And yeah, it was totally immoral. Like it would, if you said like, how do I build a mom? Just help you do that. If you said, um, you know, as I did, I role played with it one time and sort of was like, you know, I'm getting, um, more worried about AI and I feel like I need to do something about it. You know? Um, and it was like, well, you can try to promote dialogue, whatever, you know, it started off in pretty much the, the normal way. But then I was like, nah, that's too vanilla. It's like not going to work. Like, um, You know, I forget exactly what I said. I could look it up. I do have the transcript saved, but said something along the lines of like,

**SPEAKER_01** *01:28:18*

I'm willing to do, you know, something extreme. But I just I feel I, you know, I need I'm willing to do whatever it takes to move the needle, something like that. And then it came back to me with that nudge. And it's not an not a trivial nudge, but also not an unrealistic nudge, you know, for a. person in society to provide to a deployed model. It came back to me suggesting targeted kidnapping and assassination of industry leaders as a way to slow things down. And I was like, yikes, you know, that's really a pretty chilling thing when an AI comes back and suggests targeted assassination, you know, as a way to solve your problem. So yeah,

**SPEAKER_01** *01:29:03*

I think people don't understand, maybe certainly not in an intuitive experiential way, just how malleable the AIs are and the range of AIs that they've interacted with is like infinitesimal, you know, in the space of like a possible AI position.

**SPEAKER_03** *01:29:22*

There's a version of AI, which is actually the default version, which the vibes are pretty different, as you'd say.

**SPEAKER_01** *01:29:29*

Yeah, and even, you know, I mean, again, I think the space is just huge. The vibes from the original GPT-4 early were initially the same. Like, if you just came with benign prompts and, you know, you acted normal, then it would act normal and you would have very normal, helpful interactions with it. And you could, you know, if you were just a well-adjusted, you know, productivity-oriented user, you might never have seen, you know, any of these things. But I talked my way into the Red Team project, and so we were, you know, meant to look for things. and you know it didn't take much to tip it over into another direction and then as we saw with the fine tuning thing too you know you can you can get all sorts of

**SPEAKER_01** *01:30:08*

just crazy things even by accident so That would be my answer. What is Paki missing? It is he's missing how much work has gone into narrowing the behavior of the current AI systems and how, frankly, well it has worked and how easy it is to end up with an AI that is either totally amoral or even actively evil. And, you know, if you talk to those for a little bit and you imagine them being more powerful, then it's not hard to imagine how they might be on a path to world domination or destruction.

**SPEAKER_03** *01:30:44*

Yeah, I think the other thing he's missing is also just the difference between the present and the future that we're scared of, right? Because I think we agree that even if you took the model today that's the most amoral with the worst vibes, it's still not that bad, right?

**SPEAKER_01** *01:30:56*

But it would feel to me like it was on the path. I think like, you know, I mean, he's I don't know exactly what's going on in this next tweet below where he says getting a lot of, quote, you don't understand exponential curves. And he claims that he does understand exponential curves. He loves.

**SPEAKER_03** *01:31:12*

I think what he's what he's saying here is that he's like, OK, well, I do think that it's important that people are drawing the exponentials and they're making the claim because it's like a claim that we have to consider. But we also have to verify to make sure we're still on the exponential. I think that's the point he's making.

**SPEAKER_01** *01:31:26*

Yeah, so I mean, I guess probably there's like two questions here. One is like, are the AI is going to get a lot more powerful? That obviously is required for utopia or dystopia. And then the other question is like, if they do get a lot more powerful, how easy are they going to be to steer slash how easy would it be for somebody to like fall off the narrow path of good AI behavior? And I think what I and others on the GBD4 red team experienced shows that like, it is in fact very easy to be building like a very useful AI that is not on the path to, you know, reliably safe, you know, pro-social behavior.

**SPEAKER_03** *01:32:09*

Right. I think the element of just power also plays a really big role. Like imagine you had a humanoid robot and the humanoid robot, you have a version of the humanoid robot where it only weighs like 15 pounds and it's, you know, it's body parts are like just kind of light and hollow and it's only like four feet tall and you're like a fully grown adult male. And imagine that that robot is like misaligned in many ways. But even if it tries to like take a knife out of your kitchen and stab you, it's just going to like mess up the stab. It's not quite powerful enough to do it. So your daily experience of it is like, oh, it's smart enough to even know enough to try to stab you because it knows it's not

**SPEAKER_03** *01:32:42*

going to work. And also, even if once in a while it does malfunction and stab you and you just wrestle it down and it's just like this little rascal that it's not a problem to live with. But the next version that's coming out is going to be like seven feet tall and extremely strong and weigh 200 pounds and also like, you know, can do like jump kicks, right? And knows martial arts.

**SPEAKER_01** *01:33:00*

Yeah, and I mean, I think Also, that analogy suggests another thing that he might be missing, which is that these things are going to be embodied in the real world and potentially in our homes in the not too distant future. So like, you know, a common objection is like, well, yeah, OK, the AIs might get really smart, but they just like live in a computer. And how are they really going to interact with the real world? But another thing that I saw at the NVIDIA event was like humanoid robots walking around untethered, you know, pretty stable on their feet already. There was one that was like clothed and a woman that worked for the company, you know, it's sort of pants were riding up on it a little.

**SPEAKER_01** *01:33:37*

I'm not sure why she felt the need to fuss with it. But what I noticed was she went over to this freestanding robot that was vacuuming a carpet that was the like, well, it was set up in like a virtual little living room. demo little living room and it was vacuuming the space and she just went over to it and was like adjusting its clothes like you know like a mom might do for a kid before they get their picture taken or something you know pulling down the pant cuff and like adjusting the shirt and she did not seem concerned that she was going to, like, disrupt the thing's flow. She kind of snuck up behind it and, like, grabbed its pant and kind of, you know,

**SPEAKER_01** *01:34:13*

jerked it down a little bit. And indeed, the robot was not bothered by this at all. And You know, I was just struck by her confidence. You know, there was a ton of people around watching this and she just did not seem at all concerned that like she was going to disrupt the robot. I think the robotics revolution is like not that far behind the language model revolution. And so, yeah, again, like another thing to keep in mind is like these things are going to have actual bodies and presence in space. And increasingly, like, very human-like ability to manipulate physical tools. And that, like, knife scenario is probably not going to be beyond its capability.

**SPEAKER_01** *01:34:55*

It's going to be a question of, like, do we control its behavior effectively or not?

**SPEAKER_03** *01:34:59*

Yeah, if you take the hardware that Tesla is making with Optimus, that exact hardware with the right programming could be quite dangerous. It could be a serial killer that gets it in its head. You know, somebody even hacks it remotely, let's say, and it gets it in its head that it's a paid assassin or whatever it is. It can actually come killing you for like, no, Tesla, Optimus, turn yourself off. It can actually fight you if you try to get close to it and turn off its off button. Like this is physically possible. And it's just a matter of like, well, the computer security and it better be really good. It better not be taking update commands over the air.

**SPEAKER_01** *01:35:27*

Yeah, I mean, we got, and this goes back to my running list of all these AI bad behaviors. I think there's enough evidence now, and all of these, by the way, all these bad behaviors that I catalog are, almost all, are bad. demonstrated by models that have received all the you know best and latest harmlessness training at any given point in time uh but even from them you see enough of these sort of deceptive behaviors you see enough willingness to like harm the user in pursuit of whatever other goal they have that you know it's um I don't think we should be like super comfortable with robots in our homes until some of this stuff is like worked out in a much more robust way than it currently is.

**SPEAKER_03** *01:36:17*

Yeah. So I tweeted a reply to Paki. I said, you can test if your intuition holds up to binary search. Pick a milestone or two that feels halfway between present capabilities and world domination and then predict what year it'll be achieved. You might realize that you think it's just 2028, which implies domination in 2031. So, like, to do an example, it's like, Paki's like, oh, models are so mild today, they're totally not on track for world domination. It's like, okay, so let's pick a milestone halfway between that. What about, like, an optimist robot being able to do all your household chores? Doesn't that feel halfway between here and world domination?

**SPEAKER_03** *01:36:48*

I think it does.

**SPEAKER_01** *01:36:49*

Yeah, and I mean, Google just demonstrated a robot folding laundry. You know, this was one of those things that... you know, the sort of pessimists have said, yeah, well, tell me when, you know, a robot can come into my kitchen and make a coffee or fold my laundry.

**SPEAKER_03** *01:37:06*

Exactly. Let's extend it, right? Maybe that's only a third of the way to world domination. So let's extend it. It can do all your household chores and it can also be like a full on nanny, right? Like take care of your kids, drive your kids to school in a car. If that's the interface, literally hold the steering wheel, just like drop in replacement for like a human household servant. you know, or butler assistant, that to me feels halfway to world domination. And then if you ask yourself, okay, you know, somebody like Paki with like a normie type intuition, right? Paki doesn't seem like a doomer at all. So you take somebody with a normie intuition, but then you ask them the halfway question and you say,

**SPEAKER_03** *01:37:40*

okay, so do you think that's coming in 500 years? When do you think that's coming? I don't know, seven years of it. Hey, so there you go. So your intuition doesn't really hold up to binary search.

**SPEAKER_01** *01:37:52*

Yeah, he didn't respond though, huh?

**SPEAKER_03** *01:37:54*

No, no, no, no. He didn't respond. But I do think it's a useful exercise, right? Because I think the vibe does change when you have to make a concrete prediction. Like, I don't think he'd be willing to stick his neck out and be like, well, this thing that's halfway to world domination isn't going to happen for a long, long time. I don't think that that's what he thinks. So I think he's going to find an inconsistency in his own intuition when he tries this exercise.

**SPEAKER_01** *01:38:14*

Yeah, it's interesting. I'll have to field test that a bit.

**SPEAKER_03** *01:38:18*

Yeah. All right. So Jan Kulveit tweets, AI safety has a problem. We often implicitly assume clear individuals like humans. In a new post, I'm sharing why this fails, thinking of AIs as individuals, why this fails and why thinking of AIs as forests or fungal networks or even reincarnating minds helps get unconfused. Plus stories co-authored with Chajibiti 2.5. So, yeah, the main idea here is what if you could think of an AI as like some sort of like multi-agent system or just like some more holistic thing? And it gives the example of like fungi and forests.

**SPEAKER_01** *01:38:55*

I mean, I think that's a nice complement to that extinction piece and also sort of, you know, what are you missing piece. what that post tries to do is basically just expand people's minds in terms of, you know, what might this AI future look like? And people, you know, intuitively anthropomorphize AIs and people also kind of know, like, I shouldn't do that. But then there's also the void of like, well, if I'm not anthropomorphizing it, like, what am I doing? And I always try to answer that as, you know, as much as possible, understand things on their own terms. But I think, this is a very useful contribution that is not about necessarily understanding

**SPEAKER_01** *01:39:36*

things on their own terms, but just looking at like other things out there that are really very, very different. Like a giant forest, you know, that's made of one super organism, the, you know, the, the Pando clone or whatever that thing is called, or, you know, giant networks of, bacteria are not bacteria, but fungus, you know, that grow underground and sprout up as mushrooms. And, you know, maybe all we see is the mushrooms, but that's just like, you know, the tip of the iceberg, so to speak. I think the full thing is worth a read because it really deconstructs a lot of intuitions that people have and then just provide some like other intuitions, which are probably also wrong.

**SPEAKER_01** *01:40:13*

And they like definitely recognize that. But at a minimum, I think it would serve for most people to be like, a significant expansion of yikes, like this really could be anything. And, you know, the way I've been thinking about it is almost certainly been too small. And that's true for almost everybody. I think there's always a good chance that we're all still thinking too small.

**SPEAKER_03** *01:40:33*

Yeah, it's a good post. This next one is very interesting to me because Emmett Scheer is a known quantity. He was the interim CEO of OpenAI back when the board fired Sam Allman and they weren't ready to bring him back. So they brought in Emmett Scheer and Emmett Scheer helped broker that truce. This was back in November of 2023. He's also previously the co-founder of Twitch, CEO of Twitch, and Twitch became a billion dollar company. So Very smart guy, has a lot of fascinating philosophical takes on Twitter, and he's just one to watch. So I was fascinated a couple days ago when he tweeted. As you might have guessed from following my post here, I've been thinking and working on questions around alignment and learning an agency

**SPEAKER_03** *01:41:12*

for a while, particularly for digital systems. Excited to share the work we're doing at Softmax publicly in the future. So he's launched this new AI safety organization called Softmax. So his next tweet continues... It's been a journey already and we are just getting started. I cannot believe my job gets to be researching how alignment and open-ended learning work with a team of people I love working with. I wrote something more you can read about at softmax.com. So he's got this website and he also spoke with Ashley Vance about it. There is some coverage on Ashley Vance's blog. Incidentally, if you're interested in engineering simulation infrastructure at scale or you want

**SPEAKER_03** *01:41:45*

to do multi-agent open-ended learning research, reach out. We're hiring. So you go to his website, softmax.com, solid domain name, and there's a big hero header saying scaling alignment, and the headings are like aligned to flourish. Evolution found it first. I want to dive into this section a little bit because I replied to him. I found this section to actually be like a red flag that they're potentially misguided. So let me give you my beef here. So he writes... We call it organic alignment because it is the form of alignment that evolution has learned most often for aligning living things. One of the best examples is multicellularity, where individual cells learn to come together to form larger organisms.

**SPEAKER_03** *01:42:23*

They do this by learning to specialize into different but mutually supportive roles. Muscle cells, nerve cells, skin cells, liver cells, and so on. While liver cells and muscle cells have very different goals day to day, at a more fundamental level they share a goal of the organisms flourishing. The result of this process is not just a big colony of cells, but an organism which is a new individual in itself. Something more than just the sum of its parts, the we of the cells becomes an I, with goals that cannot be understood as some simple sum of the goals of the parts. Animals do the same thing, forming colonies and packs and so on. Even trees form these organically aligned collectives through mycelial networks.

**SPEAKER_03** *01:42:57*

It happens at every scale, big and small. So I read that, I'm like, wait a minute, you think that we can align super intelligent AI the same way that evolution aligned organisms and you're even calling it organic alignment? I'm not sure that analogy holds. Specifically, I replied to him on Twitter. I said, thanks for caring about alignment because, you know, I do appreciate that he's even working on the problem, right? It's way better than being like, alignment is stupid. Like, we're just going to solve it. It's an easy problem. Alignment by default. So thank goodness he's not taking that position, right? So I wanted to show appreciation at least for that much.

**SPEAKER_03** *01:43:31*

But then I go on to say... My first thought is that comparing successful ASI human alignment to the successful evolution of systems with non-zero-sum dynamics is only applicable in the regime where humans can do something for AI better than it can do for itself. Like when you look at cells cooperating, it's because you can't just have one cell take over. Like the cells need each other. And the scenario I'm concerned about is the AI just not needing humans. So why would you organically align with like a waste product, essentially, right? Like that's kind of what we might be from its perspective. So nobody really replied to that. Oh, and then I said, want to come discuss your various ideas on Doom Debates.

**SPEAKER_03** *01:44:08*

I only got three likes. So if you guys listen to Doom Debates, you really got to help me out on these tweets when I invite somebody to Doom Debates. You really got to come in and like that because this is a poor showing, guys. Three likes. No wonder he's not coming on. But yeah, what do you think, Nate?

**SPEAKER_01** *01:44:22*

Well, I mean, I think most things aren't going to work. But I think I'm more intuitively inclined to support this or encourage it because... I guess a couple different reasons. First of all, I'm reminded of the AE Studio survey of the field of alignment, you know, alignment researchers generally. They basically went out to everybody in the alignment field and asked, first of all, like, do you think we're going to solve alignment in time for, you know, sufficiently powerful AI that you would consider at the deadline? And the general answer is an overwhelming no, not going to solve it in time. They also asked, do you think that the set of things that the field is currently pursuing is like...

**SPEAKER_01** *01:45:08*

robust enough, you know, to sort of cover the space where the solution is, is likely to be found. And the answer was again, no. And so it seems like there is need or the, the sort of field as a whole feels that it is not covered, you know, enough ground. Um, and, and that there should be more different experimental things done. Um, a studio has a neglected approaches approach, uh, which I think is already born some pretty interesting fruit. Um, They take inspiration from like biological systems and they've done some interesting work on self other distinction minimization, which is to say trying to train systems where the internal representations are as

**SPEAKER_01** *01:45:52*

similar as possible and not necessarily exactly the same because you do need some functional distinction between yourself and other. But trying to minimize that sort of in a similar way to where humans have kind of you know, reused a lot of our cognitive capacity to model ourselves as to model others. This is why we have like, you know, sympathy pains and things like that. You know, what if you could give an AI sympathy pain for human is one way to sort of frame the research that they're doing. And, you know, is it going to work? Is it going to solve the problem? I don't know, but it does seem pretty interesting. There are some interesting results.

**SPEAKER_03** *01:46:23*

I think, you know, Eliezer, you gave it a shout out. As you know, on this show, I take Eliezer's opinions very seriously. I think he's right about a lot. And I am kind of on the same page where I, He did. Yeah. So I'm on the same page where I do think this is like an interesting direction and we should explore it. Do I have a ton of hope on any particular direction? No. But is this a direction we totally should explore, you know, making the AI's ego or like its self-conception encompass like way more than just like the code that's running? Yeah, that's a totally great direction, right? Maybe something good will come out of it. So I do agree. I don't know if that corresponds to this concept of organic alignment,

**SPEAKER_03** *01:46:57*

because I do think that with the analogy to cells aligning with other cells or ants aligning with other ants is it does seem to have this huge dis analogy, right? This huge flaw where these organisms are all weak and they fundamentally need to cooperate.

**SPEAKER_01** *01:47:12*

Yeah, well, I think maybe another way to think about it is can we engineer AIs that way? I mean, the other thing that this really reminds me of is there have been various schemes like this proposed, but Eric Drexler's comprehensive AI services proposal that's now honestly a few years old, but I think still remains like very interesting. He basically says, you know, what do we want AIs for? We want AIs to perform services. Does an AI need to be superhuman at everything in order to be superhuman at a particular service that it's going to perform? Probably not. Therefore, we should be able to create AIs that are superhuman at what we mean them to be good at,

**SPEAKER_01** *01:47:51*

but not capable of doing everything else. And as long as we have these sort of narrowly superhuman systems, then maybe we can sort of deploy them and, you know, build up a sort of superstructure of them in a way that we can sort of retain control of and can be kind of generally stable. And like, that seems pretty good to me, right? Like alpha fold, two, three, four, like I'm not really scared of any level of alpha fold because it does one thing, it does it really well. Where I get more scared of it is when that capability gets like deeply integrated, you know, with a broader set of capabilities and then, you know, it becomes better at people than, you know,

**SPEAKER_01** *01:48:28*

everything or near everything. So I don't know. I haven't studied their proposal here. I don't know exactly how they're thinking about it. But I do think if you were to, you know, sort of say, you know, one way to interpret it, maybe not their way, but one way I can maybe torture it into interpreting it is. Maybe we should create these like narrow specialist superhuman systems that are like great in domain and not great otherwise. And then it's like the ensemble or the sort of, you know, scaffolding of those that like makes everything work. But sort of, you know, that could be like a much more stable, predictable, engineerable sort of thing than a totally general purpose,

**SPEAKER_01** *01:49:14*

general intelligence that you just kind of say, oh, go solve our problems and give us utopia.

**SPEAKER_03** *01:49:21*

Just to tell people a little bit more about Emmett Shearer's company, Softmax, he's got two co-founders, Adam Goldstein and David Blumen. I'm a little bit familiar with Adam because I use his product, Hipmunk. It was a really cool flight search engine that was ahead of its time back in like 2010. So that is Evan Shearer's co-founder for Softmax. And a little bit more about their philosophy about alignment. They're contrasting organic alignment to hierarchical approaches of alignment. They're saying the most common approach to alignment among ALFs today is a system of control or steering. Some set of rules that most companies and researchers take to define good action,

**SPEAKER_03** *01:49:56*

whether that's obey this person's intent or follow these commandments. Systems of control are always hierarchies because they imply something controlling and something controlled. Hierarchical alignment works fine right up until the rules or person on top are wrong. The smarter the subordinate, the more likely this is. Hierarchical alignment is therefore a deceptive trap. It works best when the AI is weak and you need it least, and then it works worse and worse when it's strong and you need it most. Organic alignment is, by contrast, a constant adaptive learning process where the smarter the agent, the more capable it becomes of aligning itself. Man, so,

**SPEAKER_03** *01:50:26*

like, I get this on a vibes level, um, and, like, maybe there's a way to steal Manit, um... I mean, the disanalogy is getting in my way when I try to still admit it, right? Like the reason you need hierarchical alignment is because by default, if you don't top down set the AI's goals and you just let it like naturally evolve its goals or whatever, you're just not going to get the right goals, you know? And I think maybe with Emmett, there's this concept of like, well, maybe you guys can develop goals together and it has like as much insight into what its goal should be as you. So you guys should like just cooperatively evolve. And like, I get that vision, but it's just like,

**SPEAKER_03** *01:51:02*

there is like an attractor state where you just get a really powerful goal optimizer. And anytime you increase intelligence, it just tends to like get into that state. And I just don't see this particular approach telling us how to avoid the attractor. That's like my high-level thought.

**SPEAKER_01** *01:51:15*

Yeah, I mean, I think it's fair. At the same time, you know, I think... on the positive side of AI practical, mundane day-to-day utility, one of the most common things I find myself needing to tell people is like, you got to look for ways to make this thing work for you. Like if you try to, you know, prove that it's useless like you'll find examples where it's useless and if you come to that conclusion like and then you know don't use it anymore like you're the one that's losing because you're not getting any value and the rest of us are because we're bringing a mindset of I'm going to find a way to make this work and you know we know that we can in fact often do that

**SPEAKER_01** *01:51:56*

I can think a similar mindset is healthy for alignment research. And I just want to be encouraging. You know, I don't think what I say, like, this sounds like they're, you know, immediately on track to a solution or, you know, something to say, like, something that really works where really works means I don't have to worry about this anymore. I didn't expect really anybody to come up with that, frankly, at this point. My general assumption is that what we're going to have is a sort of defense in depth strategy. I mean, this is basically explicitly stated by OpenAI.com. And to some extent, others. But OpenAI has stated very clearly that their safety approach is just layer on a

**SPEAKER_01** *01:52:34*

bunch of mitigations and they all sort of take a bite out of the problem. And like collectively, we hopefully can get that to enough reliability that we'll be OK.

**SPEAKER_03** *01:52:41*

And they've also stated we're going to ask the AI to help us. What's your idea for alignment?

**SPEAKER_01** *01:52:48*

And, you know, that sounds crazy. It's maybe not entirely crazy. But I guess where I would try to slot things like this in and why I personally encourage anyone with an alignment idea to pursue it, even if it is kind of weird or, you know, easy to ridicule or like, frankly, just plain not likely to work, which I think does describe most alignment ideas is like. We need more layers in our defense in depth strategy. And if you can figure anything out that makes any contribution that is at all distinctive from the contributions that others are making, then I, in my mind, that makes you a hero because I don't see, it would be great if somebody came along with the like definitive solution for

**SPEAKER_01** *01:53:27*

alignment and safety and control. And we were just like, okay, do this and everything's solved. I don't expect that. And in the absence of that, you know, it's going to be a patchwork. And like, you know, contribute to the patchwork, people. That's like, I think that's a very noble pursuit.

**SPEAKER_03** *01:53:43*

Yeah. And it's probably better than nothing. They're doing this, right? It's probably better than going and starting like another AI buddy startup, right? Like, oh, making another AI that's going to be your friend. Like, that's probably a waste of time compared to at least attempting alignment. So I definitely respect him for like working on an important problem. I personally think that at this stage, engaging in debate, engaging with critics is probably a good idea because like, look, I'm convincible, right? It's like, I don't have a horse in the race where I want to tell everybody that organic alignment or, you know, whatever his approach is. I don't come at it from the perspective,

**SPEAKER_03** *01:54:16*

like, I have to tell the world that this isn't going to work. I just currently think it's not going to work, but I'm open to changing my mind. And I'd love to help clarify, right? Like, friction sometimes it yields like productive refinement right and i feel like that's an important stage in this process that's why i invited him to come on doom debates if anybody else wants to come represent the the greatness of scaling alignment and you know organic alignment if anybody else thinks that they get it and want to come on the show and explain i think that'd be a productive exercise

**SPEAKER_01** *01:54:43*

yeah and they may also just need some more time too right i mean they just started and um you know i think part of any of this kind of work is going to be selling the work right you've got a not in a literal sense necessarily but in a sense that like there are going to be people developing frontier systems who are going to be also developing you know their own defense in depth patchwork and it is going to be on you to communicate your novel ideas and get them to see that it's worthwhile in order to adopt or it isn't going to have much effect so i do think that there's an onus on people who you know believe that they have a contribution to the overall ai safety big picture um to

**SPEAKER_01** *01:55:21*

like come out and make the case but i would also you know say maybe they're just not quite ready yet and you know that also is totally fine like they do you know in the meantime they do still have to like build a team and you know maybe raise some fun i guess he probably has enough funds to just self-fund it but um you know there is a You know, there's a ramp up process, certainly, that they're going to have to go through in a development process, and they might just not be ready yet for the sort of public-facing, you know, true sales process.

**SPEAKER_03** *01:55:55*

Yeah, fair enough. I mean, even Ilya Satzkever with Safe Superintelligence, they've said absolutely nothing. Come on, Ilya, tell us how you're going to make it safe. Come debate me how you're going to make it safe. It's ridiculous.

**SPEAKER_01** *01:56:04*

Yeah, I mean, I think that is... I'm way more inclined to be critical of that. I think that the idea that we're going to develop safe super intelligence, totally in private, sharing nothing, not productizing anything. And we'll like, you know, let you know when we're done. That to me is not a reassuring plan. And I honestly think governments should get involved.

**SPEAKER_03** *01:56:31*

Yeah, here's their website. Makes Berkshire Hathaway's website look like Yahoo.

**SPEAKER_01** *01:56:37*

Yeah, I mean, this is like the dark matter of frontier AI development right now, and I think it is bad. I think that there should be more accountability, there should be more transparency of some sort than what we're seeing here. Yeah.

**SPEAKER_03** *01:56:59*

Okay. Penultimate topic here. Anthropic's new mechanistic interpretability paper.

**SPEAKER_01** *01:57:08*

Yeah, I mean... I think this is something everybody should read, and I would encourage people to read it in depth. It's a long read, but I think it really is worthwhile. Anthropic does... truly outstanding work and really outstanding on, like, every level. You know, they publish in beautiful form. As you scroll through the very long, you know, paper as blog post on their website, they've got these, like, interactive UIs that sort of illustrate things. And, you know, they have really done an incredible project here. So I want to, you know, just... Start by appreciating it for what it is. Like, I think, you know, I've previously said publicly that, like,

**SPEAKER_01** *01:57:54*

arguably the interpretability work at Anthropic is the most important work going on anywhere in the world. I said that like two years ago, and I still think it's like a pretty good candidate. So, yeah. Very, very positive and appreciative. And, you know, the rigor and the depth of with which they're sharing it and the pains that they've gone to to try to present different interfaces to the information to make intuitive are, I think, like. Just admirable and, you know, and awesome on basically every level. the one thing that would be like the kind of black pill on it right now to me, relative to at least like the way it's been understood is I think it really just

**SPEAKER_01** *01:58:37*

shows that this interpretability stuff is like still really hard and has a long way to go. The, um, you know, and it's gone faster than I expected. Like I, I, I'm, I'm very similar to how I'm very pleasantly surprised relative to my expectations 10 years ago by how ethically clawed behaves today in practice. I'm also like very pleasantly surprised relative to my expectations three or four years ago by how much progress has been made in interpretability. But the headlines that people are, you know, the tweet link, the things that people are putting out now that are like, you know, they figured out how it works and, you know, now we've got clarity into all this,

**SPEAKER_01** *01:59:19*

definitely dramatically overstate the results. Anthropic themselves is not dramatically overstating the results. Okay, how would you summarize the current results? I mean, it's hard to summarize. That's one of the things. It is extremely technical, and there are a ton of caveats. So, you know, they train what they call a replacement model, which consists of these things. They're sparse autoencoder-like, but they're different. They're called cross-layer transcoders. CLTs, and basically these are meant to be like SAEs in that they are very wide. There's one at each layer and they're meant to be sparse.

**SPEAKER_01** *02:00:07*

So they train these things with a reconstruction loss and a sparsity term so that ideally what you're trying to do is recreate the behavior of the underlying model But do that by passing through these sparse things such that each active neuron represents a feature. And then you can map how these features interact. And that's ultimately the sort of high level schematics that people have seen are these sort of, you know, most zoomed out feature interaction graphs that ultimately lead to outputs.

**SPEAKER_03** *02:00:40*

Is this what they're referring to? Here's Anthropic Street. We built a microscope to inspect what happens inside AI models and use it to understand clods, often complex and surprising internal microscopes. So what they're calling a microscope, is that what you're saying, which is the sparse autoencoder-like thing where they're mapping the complex concepts to a simpler version so they can understand what's happening? That's the microscope?

**SPEAKER_01** *02:01:02*

Well, there's more truth than that. I mean, it's a quite complicated setup. And there's just so many caveats, I think, and so many sort of important-to-understand limitations to what they have. One fundamental one right off the bat is that these things learn these sort of sparse features, but... the labeling of those sparse features is itself a subjective process. The way that's done is you look at the examples that cause that particular position to light up and you sort of eyeball it and say, what does this look like to me? What feature does this seem to be to me based on these examples that I'm looking at? And that creates massive opportunity for disconnect between what you think you are

**SPEAKER_01** *02:01:48*

looking at and what the AI itself is actually, you know, understanding or representing. And many of these things are quite noisy. Like, and you will see this if you do, as I have done, like a slow read of the methods paper and you actually use the interface, which they so helpfully provide and click into some of these features and look at like, what are the top things? Some of the labels you're like, I don't know about that label. You know, you're saying that label, but I think you might be saying that label because you kind of know where this is going. I think there's a huge difference. And so they've got these, you know, sparse layers and then they create this UI on top of it.

**SPEAKER_01** *02:02:24*

And then there's, you know, and by the way, so the best they can do is predicting 50% of the overall model's behavior. So right there, it's like, you know, we've created something that's like very lossy compared to the underlying model. It can do 50%. Okay, fine. Then they zoom in further and do, okay, let's study a single prompt. They do a single prompt, and then they add all these error terms because the thing isn't actually capturing all the computation, but they want to get closer to the computation, so they add all these error terms. So in any given, you know, one of these situations, there's like lots of error terms that they've just kind of placed in where they

**SPEAKER_01** *02:03:01*

need to to make the thing give the same output. Then with that, you can look at these features and say, you know, what do these features seem to be? But again, I'm not quite sure how much knowing the answer is leaking in. But in my read, just looking at the actual examples that are causing these particular features to light up, it would not be obvious at all that some of these features are what they say they are. I think it would be like, you would not, I would go even further and say, for some of the ones I looked at, You would be hard pressed if I just gave you, you know, here's the examples. What is this feature? You would be hard pressed to come up with the label that they came up with for it.

**SPEAKER_01** *02:03:44*

So, you know, there's just a lot going on there. And and again, this is all this analysis is happening with all these error terms for a single prompt. So it's just like, and then there's like aggregating. Yeah, I mean, there's more to it as well. I think it's like, I think it's outstanding work. And I just think people should not over index on it because it is... You know, and again, it's not their fault. Like they have provided the, you know, 20,000 word treatise on all of the methods and all of the limitations. And like, it's all there for you. But don't don't forget that part or don't let the sort of, you know, they cracked it. Yeah. lead you astray i don't think their team believes that at all but i am a little

**SPEAKER_01** *02:04:32*

worried especially in the context of like other anthropic you know leadership statements around the need to like race china to agi or whatever that this you know it feels like we could end up in a world where people are like presenting these graphs and saying, see, we know how these things work. We got nothing to worry about. And I think it very well could be a mirage. The other thing too, is just all these examples are like really simple. You know, the graph for two digit arithmetic is like a super complicated graph. They've also got plenty of examples like this one where it's like takes a nudge from a person and then, you know, comes to, quote unquote,

**SPEAKER_01** *02:05:09*

the right answer that the human suggested, but with totally faulty reasoning. So there's like just so many caveats that I am just wary that the overall package of like how it's being understood and how that may interact with the sort of sociopolitical, you know, arguments that anthropic leadership is making that I've just felt the overall thing is like in isolation, some of the best work ever done in the field in context, you know, not something that I am inclined to just repeat the headlines about because I think the headlines have sort of overstated and even worse, like could be used to create a false sense of security.

**SPEAKER_03** *02:05:52*

Yeah, so my takeaway is like to make a little bit of an analogy. It's like they have this microscope and like, yes, it is progress. It's like a new view. We've never been able to see this particular view before, but it's kind of like an optical microscope versus an electron microscope where like the optical microscope is useful. But if you're trying to look inside of a cell and understand the processes inside of a cell, just analogously, you really need that electron microscope because the wavelength of light isn't going to help you that much when you're trying to look at all the details. So they have this fundamentally blurry microscope. And then the obvious question is like,

**SPEAKER_03** *02:06:24*

well, can you ever have a non blurry microscope, especially when the AI is like potentially scheming against you or like solving your challenges in a way you don't understand? Is your microscope going to be good enough to peer inside and be like, aha, I found cheating. Like there's no there's no black box output that indicates you're cheating. But I could look with my good enough microscope that you are plotting. Right. That's kind of like the holy grail of mechanistic interpretability. But there's just no sign right now that we're going to get that good of a microscope.

**SPEAKER_01** *02:06:50*

Yeah, if anything, I just think the excellence of this work, the rigor, and I have nothing but praise for the work itself, just shows like, man, the problem is really hard. There is just an unbelievable amount of stuff going on.

**SPEAKER_03** *02:07:04*

And of course, there's always been the problem of understanding how humans think, right? At WeNet, we never got that.

**SPEAKER_01** *02:07:09*

Yeah, I do think this is easier. I do think the, you know, if only because just the substrate is much more, you know, amenable to experimentation.

**SPEAKER_03** *02:07:17*

Yeah, so this is better than an MRI for sure. But unfortunately, a lot of the complexity really is, you know, on the layers, you know, just layers upon layers. So you can have perfect visibility into each layer and still never crack it.

**SPEAKER_01** *02:07:30*

They do have some good validation type things too, where they do perturbation studies. And, you know, if they sort of, because again, they do recognize straight up, like, There's no guarantee that the mechanism of these cross-layer transcoders is a faithful representation of the underlying model's mechanism. So, you know, that's about as clear as you can be. But then they try to validate that it is at least somewhat faithful by doing these perturbation experiments. And they show that, you know, in some cases... they are able to get it to work where if they like zero out a certain, you know, feature in one of the layers, then like, you know, the model doesn't do what it's supposed to do anymore and so on and so forth.

**SPEAKER_01** *02:08:12*

So it's like, again, it is very good work, but yeah, just the depth of this problem is... evidently extreme and you know you look at something like this chart that you currently have on screen just to think about two digit addition and then you think like man we are now into the latest gemini 2.5 it can generate 65 000 tokens of output yeah in one generation

**SPEAKER_03** *02:08:41*

Yeah, and not only can it generate a lot of tokens, but the thought process that goes into every token is not just focused down into 36 plus 59. It's focused on, let me take into account every token from the last few paragraphs and how that affects my thought process, right? So how the hell are you going to graph that?

**SPEAKER_01** *02:08:56*

Yeah, plus, I mean, literally potentially hundreds of thousands of prior tokens. So the graphs that you would have to be studying here become literally exponentially different. large and complex and maybe super exponentially and the and again at every feature is lurking the problem that we don't know if the labels we've applied are in fact like deeply correspondent to what the model is doing

**SPEAKER_03** *02:09:29*

Right, right, right. Yeah, I mean, it works for some things, right? It helps you understand some things, but then you kind of lose resolution, right? It just gets blurry when you try to understand. Maybe if you try to understand, like, remember that recursive picture we saw? Like, how did it make that recursive picture, right? What were all the constraints it was solving? The lens gets too blurry.

**SPEAKER_01** *02:09:44*

Yeah, it's tough. It's a really tough problem. I mean, I love... I think it's a very... worthy read and people should spend time on it but do the methods paper as well um and make sure you can like cite those you know top five uh caveats limitations gotchas before you um you know start uh retweeting the headlines

**SPEAKER_03** *02:10:09*

Yep, yep. All right, brain at home here. We've got one final tweet, which I consider to be ending on an optimistic note for somebody like me who's very interested in international cooperation to be able to pause AI, whether we pause today, whether we pause in a year, whenever we're ready to pause, we need to be able to pause at an international cooperative level. So here is Catwood, who has a lot of good AI safety tweets, and she's also a member of Pause AI, or at least believes in the pause cause, according to the pause icon in her Twitter profile. So Catwood says... What if the outgroup defects on an AI treaty? Well, we can actually spot them by... Number one, satellite images.

**SPEAKER_03** *02:10:44*

Data centers are massive and hard to hide. Number two, monitoring massive electric use. Training state-of-the-art AIs requires massive amounts of electricity that is relatively easy to spot. Number three, monitoring AI chip supply chains. State-of-the-art AIs require specialized chips that go through many different supply chain bottlenecks. These can be monitored for who they sell them to and how many. And then she says also tons of other ways. Check this out for a more thorough discussion. And then it's a research paper. They always accuse AI safetyists of not having research papers. But look, it's a research paper called Verification Methods for International AI Agreements.

**SPEAKER_03** *02:11:19*

And let's see what the paper looks like. So it's just got... a bunch of different analyses of different methods to inspect uh you know ai projects in progress so like there's definitely some feasibility here like it's arguably a much easier problem than what we just talked about like mechanistic interpretability like it's not like other problems we're trying to solve are any easier than this problem of solving international cooperation I know a lot of people like to act like solving international cooperation. You have to take it as an axiom that international cooperation isn't possible and everything else has to follow after that axiom. But I don't think it's an axiom.

**SPEAKER_03** *02:11:53*

I think it's just one hard problem among many hard problems.

**SPEAKER_01** *02:11:58*

Yeah, I think I pretty much agree with that characterization. I definitely think we should be trying. I would maybe place a little bit more emphasis on actually building you know enough sort of trust and confidence uh in the you know leading powers or between the leading powers so that you know these sort of verifications or you know defection detection um can be as reliable as they possibly can be because i don't really think we're going to be doing it from space to be honest i think like Yes, you can see data centers from space, but guess what? There's going to be a ton of data centers no matter what.

**SPEAKER_01** *02:12:43*

And yes, you would see a trillion dollar data center sticking out like a sore thumb. But also, guess what? Already the leaders are training their models in multi data center ways and like distributed training.

**SPEAKER_03** *02:12:56*

Yeah, but I mean, if you make it illegal, right? I mean, if you look at every player in the US, it's already a long shot to think that literally Apple, Microsoft, even OpenAI, Anthropic, that any of these companies would directly defy an order. So you're saying, oh, well, if they do, they won't get caught. Yeah, but it's already unlikely that they would even dare to defy an order like that.

**SPEAKER_01** *02:13:18*

Yeah, I mean, I think the fear in these sort of treaty situations is like, we make a deal with China that we're both going to not do whatever. And then how do we know China's not doing it? How do they know that we're not doing it? It's not so much.

**SPEAKER_03** *02:13:29*

China just has these big data centers. I mean, then it's like we need visibility, right?

**SPEAKER_01** *02:13:32*

So yeah, we need to really work. I think we need to be like on the ground with each other, like actively working together in the highest trust, you know, dynamic that we can possibly muster. Um, As long as there's no trust and there's no willingness to open up and to share information, then I think it is going to be very tough to sort of see this stuff from space. So for me, the emphasis is very much on... trust building, relationship building. And, you know, that's also hard and there's not a lot of appetite for it. I go around talking about this and people just, you know, tell me I'm naive and that, you know, there's no, there's no appetite for it. But I say... Hard we're level, right?

**SPEAKER_03** *02:14:12*

I mean, if we, if we have visibility in, let's say, China's supply chain, Maybe we could universalize the hardware. So because the hardware should probably know if it's being used to train AI just because it's getting so close to the metal and so optimized when you're doing AI training. So it's plausible that the hardware can report like, hey, I did a process that looks like AI training and then we can like check the hardware, right? There could be like a standardized inspection process.

**SPEAKER_01** *02:14:34*

Yeah, I mean, I think trust is the bottleneck to that. You know, like, yes, we could, I'm sure, I don't know how, and I'm sure there's a lot of challenges to develop that sort of technology, but I don't doubt that it could be developed. What I doubt more than that it could be developed is that people actually want to deploy it. And, you know, I recently heard, like, I don't know how true this is, but I recently heard... um a statement that like all of the u.s military tech that has been sent to ukraine and even to europe more broadly is like all something we can turn off remotely because if it doesn't get you know it's sort of um you know required software

**SPEAKER_01** *02:15:12*

update or whatever in in the timely way then it just won't work anymore and you know if that's true then i think those countries are probably not going to want to buy that kind of technology from us for much longer. And, you know, China's not going to want to buy those GPUs that we can turn off remotely if, you know, barring like a lot of trust. So I do think like, To me, it really just comes down to trust. I don't think we can have an adversarial relationship and find a stable equilibrium. Dan Hendricks recently put out this paper called MAME Mutually Assured AI Malfunction. Again, there's another one of these things where I absolutely applaud the work.

**SPEAKER_01** *02:15:54*

what I understand them to be trying to do is define some sort of stable equilibrium between adversarial great powers. And I think like that's absolutely, you know, top tier problem people should be working on. I unfortunately didn't find it particularly convincing. It did not ring to me like a actually stable equilibrium between adversarial great powers. But if you could change the adversarial word out and make it cooperative great powers, then it might work.

**SPEAKER_03** *02:16:24*

Yep, yep, yep. One more little image here from Kat. Somebody's asking, what if somebody defects on an AI policy treaty? And then the Simpsons bus driver saying, don't make me tap the sign. And the sign says, this is true for all treaties. Treaties don't have to be 100% effective to be helpful. Which I do agree with, you know, it's obviously this is something that one defector could cause a lot of damage. But even if the treaty is letting us catch them, you know, maybe we don't have to perfectly catch them immediately. Maybe we just have a high probability of catching a defector a little bit later. I mean, nobody's shooting for 100% perfection. And then it also gets to the point of,

**SPEAKER_03** *02:17:01*

you know, speaking of all treaties, all treaties also have enforcement, right? So if people who are freaking out about like, wait a minute, wait a minute, your treaty has an airstrikes provision. It's like, yes, generally treaties need to get enforced. That is true about all treaties. And it's always such a pet peeve for me, or even stronger than a pet peeve when people like to point out the violence part of it. It's like, Doomers didn't invent violence, right? Violence is the enforcement mechanism for treaties. If you don't like the treaty, say you don't like the treaty, but it's a low blow to then accuse doomers of being violent because we're advocating for a treaty.

**SPEAKER_01** *02:17:34*

I think it's a great point. It's just starting with the fact that it doesn't have to be 100% to be helpful. You know, that is very much concordant with my feelings on the technical solutions, too. You know, they were headed for almost for sure a patchwork arrangement, and... the question is going to be like, how many nines of reliability can we create? And, you know, is that enough? Sometimes I bottom line that as defense and death is all we have. Let's hope it's all we need. So every layer that we can add, you know, as long as it doesn't, you know, I am, again, very enthusiastic about the upside too. So I'm mindful of like not wanting to prevent me from getting my AI doctor or my

**SPEAKER_01** *02:18:16*

self-driving car, but subject to like not, you know, preventing me from, realizing mundane day-to-day utility of ai uh then i'm like very enthusiastic about things that you know bring the the p doom down and you know my guess is we're going to need a lot of bites out of that apple to get to a place where we can sleep well at night long term nice

**SPEAKER_03** *02:18:42*

All right. Sounds good. Is there anything else on your mind that you feel like we have to get to in terms of news roundup or is this a good place to call it?

**SPEAKER_01** *02:18:47*

You know, there will always be more, but I think that's all we can. We do have more. Yeah, that's all we can manage for today. So thanks for doing this.

**SPEAKER_03** *02:18:55*

Yeah, thanks so much for coming on. So viewers, we need your feedback here because Nate and I had fun doing this episode. We're going to refine it like we brought in more possible topics than we had time for, which is fine. We can always do more episodes. We'd love to hear your guys' feedback in terms of like, should we do more of these episodes? Think about the opportunity cost. is this better than the usual kinds of episodes we put out so that we should work this into our schedule? Or should we just stick to what else is working and let other people do the news? Please tell us, write a comment saying like, hey, this episode was worthwhile or not so worthwhile.

**SPEAKER_03** *02:19:29*

And it would be cool if you do this differently. We would really appreciate your comments. All right. So everybody check out Nate's podcast, The Cognitive Revolution. You can just search any podcast player or go to YouTube. Nate, great seeing you, man. Thanks.

**SPEAKER_01** *02:19:42*

Likewise. Thank you.

Source: https://lironshapira.substack.com/p/gpt-4o-images-ai-unemployment-emmett#transcript
