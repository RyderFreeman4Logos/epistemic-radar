# Summary

Ozzie Gooen 演示如何用 Guesstimate 和 Squiggle 表示预测的不确定性，并讨论让语言模型协助评估政策。面对 Liron 对人类逐渐失权的担忧，他以工厂排污为例，主张监管者也能用较简单、可控的 AI 监测企业行为。两人还辩论暂停研发的利弊。

Source: https://lironshapira.substack.com/p/ai-gives-humans-more-control-ozzie#transcript


---

# AI Could Give Humans MORE Control — Ozzie Gooen

Doom Debates · 2025-04-24

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_00** *00:00:08*

Welcome to Doom Debates! My guest today is Ozzy Gouin. He's actually somebody that I met all the way back in 2008 at the Singularity Summit, back when the Machine Intelligence Research Institute was called the Singularity Institute, and they would put on these big conferences. Ozzy and I have a lot of similar interests, so we are both in a lesser-owned community. He got his BS in engineering from Harvey Mudd College. He was formerly a research scholar at the Future of Humanity Institute, which was based in Oxford. He's worked at 80,000 hours. He's worked at several tech startups. And then in 2019, he founded the Quantified Uncertainty Research Institute,

**SPEAKER_00** *00:00:45*

Q-U-R-I, which you can pronounce query like a search query. It is a nonprofit researching forecasting and epistemics to improve the future of humanity. And it's released a number of software tools. Open source has released Squiggle and Guestimate and MetaForecast, which all help with advanced prediction modeling. Ozzy Kuhn, welcome to Doom Debates.

**SPEAKER_01** *00:01:05*

Yeah, happy to be here. Thanks for having me.

**SPEAKER_00** *00:01:08*

Yeah, it's really fun to have you on here. So the genesis of bringing Ozzy on is because he's basically like a rare gem that you guys probably aren't reading yet, but he writes a lot of really good Facebook posts constantly. So I have scrolled through everything he's ever posted on Facebook going back to January 2022, which is like one post every day. And I've brought up a lot of the good stuff to share with you guys today, and we'll talk through it. Sound good?

**SPEAKER_01** *00:01:33*

Yeah, sounds great.

**SPEAKER_00** *00:01:35*

So to kick things off, just give people a background of like, what are you all about? Like, what are your main passions? And from reading your posts, I'm getting that it's like predictions and probabilistic Bayesian modeling and proving society altruism. But how would you describe it?

**SPEAKER_01** *00:01:48*

Basically, we want people to be smarter about making important decisions. Around AI safety, that matters a lot because there's a lot of uncertainty about what exactly to do. As I'm sure you're aware, there's a lot of very bad discussion happening on both sides and a lot of confusion even among the smartest people right now. So there's a big question of can we make techniques and tools and ways of thinking that could help bring us all up a level and be able to reason about these things better?

**SPEAKER_00** *00:02:13*

Nice. Okay, yeah. So the common theme is like tools for thinking better, right? Correct. And that's actually a lot like what Eliezer Yudkowsky was writing about back when we were first in the less wrong community in that 2007-2008 era. So I think you and I are on the same page that he gave us a lot of these rationality tools that have been super useful.

**SPEAKER_01** *00:02:31*

Yeah, I think their early work was, some of that was fantastic. There was a lot more focus on rationality back then. There was CIFAR, for example, as one of the main organizations existed. And yeah, I think they did good work. I think in the last few years, that type of research hasn't gotten as much attention, even within this community. And I think that's kind of a pity, but I'm still excited about a lot of those paths.

**SPEAKER_00** *00:02:53*

Yeah, and just to give the viewers some context, so less wrong, you know, it has a lot of stuff about AI and superintelligence and what I call intellidynamics, but it also has a lot of stuff about how to think better and what it looks like to wrap your mind around the world, you know, epistemic rationality. And Eliezer Yudkowsky, when he first wrote this stuff, when he first wrote the sequences, he was basically thinking, man, I have to teach humans so much about how to think good if I want them to follow me to my conclusions about superintelligence. And I'm one of the people that I feel like this all worked on, and I think Ozzy is too. I think we agree that Eliezer has correctly laid down a lot of these really

**SPEAKER_00** *00:03:28*

powerful principles about how to think, like use probabilities, use Bayesian reasoning, use expected value calculations. So a lot of what we're seeing today with modern prediction markets and with Ozzy's tools, I think you can trace it back to Eliezer being somewhat ahead of his time, plucking these things out of the literature, being like, hey guys, we really need to use this kind of stuff to think. Is that a fair characterization? Yeah.

**SPEAKER_01** *00:03:49*

Yeah, I think that's a good place to begin. I would say that probably gives all the credit to Eliezer when there, of course, many, there's a long history of smart intellectuals, philosophers, and even people close to CFAR that have been, you know, pushing on more correct ways of thinking, pushing on pragmatism, pushing on like Bayesian statistics for example so there's like a lot of philosophies that we're drawing from but Eliezer in this case was like a very good cluster where he was able to create a community that shared a lot of the same intuitions about these things

**SPEAKER_00** *00:04:21*

I think it's very fair to characterize Eliezer, as a lot of people do, as a big synthesizer. How many of his ideas are that novel? I actually think some, but the minority. So a lot of what he's done is he's pulled together all of these threads. You can have a thread if you read Feynman. You can have a thread if you read E.T. Jaynes and all of these traditional rationalists, as he calls them. There's plenty of threads out there that precede Eliezer. If you look at my own education... i was in college doing like a general education requirement where they taught me a bunch of stuff about philosophy and they actually taught me bayesian reasoning they're like look here's bay's rule here's how it works here's how probability

**SPEAKER_00** *00:04:55*

works and i'm like okay cool cool and then i go and read eliezer and i'm like oh bayesian probability is like as real as it gets and when you're following bay's law when you're making a bayesian update you're actually doing a better version of the scientific method like even that connection which seems kind of obvious to me today at the time i'm like no wait This thing Bay's law is actually like very fundamental. This is like an important piece of the puzzle that even a super intelligence is going to put in its like knowledge bank and treat as like a very, you know, first order thing, you know.

**SPEAKER_01** *00:05:24*

Yeah, I'd agree. And I'd also flag that I think one of the main things he's done is I think a lot of people would say is like the less wrong community has been pretty fantastic. There are many authors at this point, some of who are well known and some of many of which aren't, who have like advanced this kind of analysis and like taken it in different ways, explored it. There's way more than any one person has done at this point. So it's been good to see, but there's still a lot more to do.

**SPEAKER_00** *00:05:50*

Yes, I agree that it has been more than Eliezer Yudkowsky.

**SPEAKER_01** *00:05:53*

That's fair.

**SPEAKER_00** *00:05:54*

How did you first get into the less wrong community and thinking about the AI future?

**SPEAKER_01** *00:05:59*

I had a friend in college in freshman year who told me about the Singularity Summit basically in one of my first few days of getting to college campus. And then very quickly, we created a club. This is at Harvey Mudd called AI and Future Tech in order to get to the top of the alphabetic rankings. And yeah, then we got to Singularity Summit, which is what introduced us at that point. So there's a small cluster of us who were interested in these techniques and ideas at that point. And we've kind of continued, at least different ones of us have kind of continued to different extents of carrying the interest.

**SPEAKER_00** *00:06:32*

All right. Before we continue any further, I got to get something very important out of the way.

**SPEAKER_02** *00:06:37*

P-Doom. P-Doom. What's your P-Doom? What's your P-Doom? What's your P-Doom?

**SPEAKER_00** *00:06:43*

Ozzy Goon, what is your P-Doom?

**SPEAKER_01** *00:06:46*

I think, you know, I'm very uncertain about this. Naively, I'd guess like 10 to 30%. All that said, it would also flag that I think as long as your estimate is anything over 0.1% or 1%, you should be very concerned about this topic. Arguably, 1% isn't that much different from 99% given the magnitude of the issue for a lot of our decisions.

**SPEAKER_00** *00:07:04*

I mean, I think 5 to 10% is when it really starts being decision relevant. Because even 1%, you can kind of sweep it under the rug. I mean, nuclear risk is kind of 1% a year.

**SPEAKER_01** *00:07:12*

And so for one thing, I think a lot of few people would probably say that nuclear has a 1% chance per year of killing everyone because I would quickly accumulate, right? I think even 1% chance of all of humanity dying, that's 8 billion people plus all of our descendants. That is like a very significant risk that I would not want to treat easily, right? So I think we should be very, very careful about all these like 1% risks if there are any. This is one that comes up.

**SPEAKER_00** *00:07:39*

OK, so this sounds obvious, but then would you sign the statement on AI risk, which says mitigating the risk of extinction from AI should be a global priority alongside other societal scale risks such as pandemics and nuclear war?

**SPEAKER_01** *00:07:51*

So I agree with that statement and I would sign the thing. I do think that you kind of simplify the statement sometimes because I don't know exactly. I'd like to understand the context of who's saying it so I could better know exactly what I'm agreeing to. That said, I agree with that statement and I'll probably sign the thing.

**SPEAKER_00** *00:08:08*

Great. Okay, so Ozzy, the reason I wanted to have you on the show is because you, with all of your various posts, are a really good example of high-quality discourse. Like, you're always super thoughtful, super charitable, super rational. I think we're going to see that on this show as we dive into the different things that you've written. But I wanted to bring you on because whenever I'm on Twitter having all these different arguments, I see a lot of low-quality discourse. For example, there was a recent tweet by Mike Solana, who's an investor at Founders Fund. He writes, "...something I am extremely allergic to, the aesthetic of thoughtfulness, a performatively calm,

**SPEAKER_00** *00:08:47*

rational, charitable tone with framing and language that evokes a sense someone who's trying to learn with you or innocently share which conceals an underlying partisanship." And then I reply to him, I'm like, wait, you're allergic to the characteristics of good discourse? How does someone open to learning from you and changing their mind have to act to not trigger the allergy? So for me, I'm like, he's basically saying, yeah, when somebody approaches you with like the ideal open mindset, like they actually want to learn from you and they're open to changing their mind. I hate that. That's like the fakest thing. I'm like, wait, what could I possibly do?

**SPEAKER_00** *00:09:17*

But over on Twitter, this tweet has 133,000 views, 1.7K likes. And you know, it's not like I ratioed him or anything. So like, how is this the state of discourse?

**SPEAKER_01** *00:09:28*

I think this is a good example of an incredibly mediocre tweet, although probably the main downside is not the fact that he wrote this one sentence, but the fact that it got so much attention. This is a type of two sentences that anyone could say and would typically get very little attention, because it's very hard to say much at all in two sentences. I think one of the things that this highlights is the fact that he's just not clear in what he's saying. So I think almost anyone would say that, like, sure, there are circumstances where someone could seem very polite and actually be very malicious in what they're actually doing. There are ways of doing that.

**SPEAKER_01** *00:10:01*

However, that doesn't mean that all politeness is bad. Right. And it's just very hard to know what he actually means by two sentences. Right. Like this is something that sounds like it's saying a lot and it's hard to know. So I think that some of, you know, really like good Western philosophy would say that the principle of clarity is very important. It's very important that like if you're going to say something kind of inflammatory, be very precise about what you mean. In this case, he's not precise at all.

**SPEAKER_00** *00:10:26*

In particular, he's not precise about how you're supposed to do it better. Because in my mind, he just named the best thing you could possibly do when you're trying to raise the quality of discourse. And he said, that's terrible. And it reminds me of in a witch hunt when they're like, aha, she did burn. That means she is a witch. Or she didn't burn. That means she is a witch. Wait, how is she supposed to not be a witch? That's what it reminds me of.

**SPEAKER_01** *00:10:45*

Well, I'd say that I would be very surprised if his actual stance was, I don't want anyone to have any of the good modes of debate. I don't want people at all to be polite. I don't think he's saying something that extreme. I think the problem is that we just don't know what he's saying, because it's only two sentences. Like, there's a whole lot of detail on what he may actually believe, and we just can't find this out.

**SPEAKER_00** *00:11:04*

Yep, yep, yep. Well, there's one commenter who thinks he knows what Mike is saying. His name's Kyochi Miyogo. And he replies to me, he says, just be a straight shooter instead of manipulative. So then I say, but the characteristics of communication that Mike named are the best playbook for being a straight shooter. And then Kyochi said, he's talking about the therapeutic approach to communication. It's how kindergarten teachers talk to their students. It's gentle parenting. It's not a proper form of exchange between free and equal adults. So I get where Mike's coming from, where he sees a rational person trying to be open to changing their mind, trying to facilitate a good discourse.

**SPEAKER_00** *00:11:39*

And in Mike's mind, it's kind of like somebody who's like opening a therapy book and like trying to be manipulative. And like, I get that there's a wrong way to do it. But it seems like Mike has like forgotten that there's also a right way to do it.

**SPEAKER_01** *00:11:49*

I think the thing I question is, why do you regard this tweet as so interesting?

**SPEAKER_00** *00:11:54*

Well, it's interesting because it's popular and it's saying something very important to me, which is how to go about having high quality discourse, which I think is something that our society really needs. It's something that Doom Debates is trying to promote. And Mike is basically describing it pretty well, pretty well what it looks like when somebody is engaging it and then saying that that's like the worst thing. Right. So to me, that's why it's triggering.

**SPEAKER_01** *00:12:12*

I understand that you're interpreting that aspect to be triggering. However, I think that his tweet does not deserve attention like that. It's very hard to know what he actually believes. He says it in a way that it could be inflammatory. We don't actually know. I think the correct response is just to ignore it.

**SPEAKER_00** *00:12:30*

Okay, I see what you're saying. And you're being very charitable because you don't have a lot of context about Mike. So I'm drawing in some other context. Sure. He does seem to go for low quality discourse moves pretty regularly. And by the way, there's a lot to like about Mike Solana. I enjoy a lot of his tweets. I think I follow him. I occasionally read his stuff like I kind of like him overall, but he does reach for low quality discourse moves pretty regularly. And that's why I feel pretty confident being like, I think he's doing low quality discourse now.

**SPEAKER_01** *00:12:54*

I would agree that it's low quality, just in a different way. I would say it's just low information density. He's just not saying much when he's saying this. My guess is he is being purposely inflammatory in a way that's kind of fun, because it does get more engagement. I would say, though, I would just not typically pay much attention to a lot of that type of discourse.

**SPEAKER_00** *00:13:12*

Well, you know, it's a segment that I like to do on Doom Debates is I like to get into the Twitter brawls. The thing is, when I'm on Twitter, I don't have the most popular account. So a lot of times I'll just be like a random reply guy. But then I go over the top, I do an end run where I bring it up on Doom Debates, and then they can't reply. So then I get the last word.

**SPEAKER_01** *00:13:29*

And some of that shows how Twitter kind of baits you to want to be participating in these dumb discussions, right? Because these are very dumb discussions. I don't think they deserve any of our time, basically, at that level. Like, if you want to have a good discussion, there are good discussions to be had about these topics. But this isn't it, right? This is like two sentences.

**SPEAKER_00** *00:13:47*

Do you consciously prefer to just do a lot of Facebook posts and not engage on Twitter?

**SPEAKER_01** *00:13:51*

Yes, definitely. I think that there are good ways to play the Twitter game, but I think it's very tough. And I think a whole lot of smart people get baited into these toxic environments and then quickly become highly ideological and just play the Twitter game of making hot takes against each other to get PR without actually getting to quality discussion.

**SPEAKER_00** *00:14:16*

Yep, very true. Okay, so moving on, let's talk about your current project. So you've got some very interesting software that you've been working on for years. So you're kind of a top master in the whole world on the art of having these tools to make these complex models that you then use to make predictions. That's really been your focus as I've seen over the years. So tell me about this stuff.

**SPEAKER_01** *00:14:39*

Yeah, so to give a high-level understanding, a lot of our work has been in probabilistic risk assessment, specifically Monte Carlo simulations. This is an existing industry. It's existed for a long time, but it is pretty niche. But it's definitely useful. So typically, probabilistic estimation was something reserved for enterprise settings or settings where you'd have very expensive decisions. Some of that was because the software was tough to use. I was a web engineer, so I was able to explore other types of ways of doing things. So I made Guestimate in about 2016 as an experiment to try to make a much simpler UI to do a lot of the same kind of analysis.

**SPEAKER_01** *00:15:13*

because I thought it could be used in many other ways. And I think it was able to catch on somewhat. We were able to get several thousands of users, and it was able to be useful from the EA crowd, which is a crowd I was most concerned about. Since then, we basically have done some more ambitious things. So the main one is Swiggle, which is a programming language for doing math with uncertainties. And once you have that, then the next question, of course, recently is like, how do we then use AI in order to automate the creation of Swiggle code? So can we automate cost-benefit analysis, basically, which is the main thing that we're often interested in this for?

**SPEAKER_00** *00:15:46*

All right, so we're going to move into some demos. We're going to see some of the software you've been building over the last few years. We'll start with Guestimate, which is kind of like an Excel spreadsheet, but the cells are able to have probability functions, basically. And then we'll go to your next tool, Squiggle, which is more like a whole programming language, like Wolfram Language or Mathematica or something, which lets people do even fancier stuff with probabilistic forecasting. And then we'll go to Squiggle AI, which lets the AI basically use Squiggle. So we'll go through all that stuff.

**SPEAKER_01** *00:16:17*

So yeah, we could begin with some simple examples that people have made. So you could see over here, someone is trying to figure out how much revenue a specific flower shop would bring. This was like one of the early days. And every variable is its own probability distribution. So I thought this was going to be a spreadsheet.

**SPEAKER_00** *00:16:35*

A guesstimate basically is a typist spreadsheet. I thought it was going to look like Excel, but it looks like it's not a grid of cells. It's just a bunch of cells that are connected to each other with arrows the same way that Excel cells can have dependencies, but you've basically just abandoned the idea that they're in a grid.

**SPEAKER_01** *00:16:49*

So it is a grid. It's just that we also show arrows between the items. So it definitely is a grid-like structure if you look at it.

**SPEAKER_00** *00:16:57*

Oh, that's interesting. So it's like imagine you took all the cells in a two-dimensional Excel spreadsheet and you made them just like bigger because each cell had like a little diagram of a probability distribution in it. And then also you explicitly use arrows to represent things instead of just using the equal sign to say that a cell is dependent on another cell. You can even visually represent the arrows. Yeah.

**SPEAKER_01** *00:17:16*

You're correct. We've changed the UI a bit in order to make it more obvious how to work with probability distributions in order to better represent the fact that we're really focused on Fermi estimates. Well, Excel is doing many things at once, so can't do as amazing a job at any one of them. In this case, a lot of them follow the same structure.

**SPEAKER_00** *00:17:34*

Within Excel, a cell is going to have like one number in it. But then in your spreadsheet, you've optimized it so that you get a number which is kind of like a single number representing a whole probability distribution. But then you can also see the shape of the distribution inside the cell.

**SPEAKER_01** *00:17:47*

Yeah, exactly. Each one of these is a probability distribution. There are a few ways to write that. We try to have a few different formats that are nice. And specifically what a probability distribution is in this case is it's 5,000 samples that have been randomly sampled from this distribution in question. And you could choose a kind of distribution. There are also other distributions you could write if you use the functional notation. And everything else works as you'd expect on it. So as long as you kind of get the idea that numbers have ranges now, and all the cells are now full distributions instead of just single numbers... then everything else kind of works as you'd expect.

**SPEAKER_01** *00:18:23*

So you can just type equals and then enter equations as you would with Excel. But now it'll work with the full distributions instead of just specific numbers. So it doesn't take much more complexity, but you get a lot of more benefit, arguably.

**SPEAKER_00** *00:18:35*

So in this particular spreadsheet, what's an example of a variable that is distributed pretty widely, and then as a result, it lets us predict a whole range of scenarios?

**SPEAKER_01** *00:18:44*

So, I mean, a lot of these are pretty wide. So in this case, this person is really unsure about customer spending by each person. So they're guessing that the mean is going to be somewhere between 10 and 90, which is a pretty big range. And based on that range and based on the other uncertainties, we're getting a revenue estimate of 140 to 1500, which is a wide range. But at the same time, it's not as wide as you could possibly imagine a range being. It still gives you some information about what you're working with.

**SPEAKER_00** *00:19:12*

So it's like, okay, customers could spend between $10 and $90. And as a result, here's what my bottom line might end up looking like, you know, after all these other factors get mixed in.

**SPEAKER_01** *00:19:21*

yeah that's um a good way of understanding the system like basically this is the same kind of basic estimation that people used to except um the inputs could now be

**SPEAKER_00** *00:19:30*

uncertain right right so i think it's common it's common for companies to open up excel and make a financial model and have all the cells depend on each other but at any given time the cell only shows one number so what they do is they just go into the cell and change the number and take a look change the number, take a look, or maybe they copy paste the entire sheet and they have multiple sheets representing different forecasts. But in your case, you're like, look, let's just try to do it all simultaneously. Let's just have the cell represent a range and then you can kind of see the shape of how changing it changes everything else.

**SPEAKER_01** *00:19:59*

Yeah, I think basically, like I said, there is an established field of doing this type of math. And this is the more correct way of doing it, arguably. So when you do it this way, you get a much better understanding of what the actual expectations of the results are. So it is better from the mathematical standpoint. In some cases, it can be more complicated. So the previous tooling has typically been focused on narrow industry decisions. And it's kind of telling that companies haven't taken use of these tools because arguably it's not that many people in finance are very well skilled in them. And the tooling does kind of suck. But it is like, I think, pretty obvious that, yeah.

**SPEAKER_00** *00:20:38*

It just, if you're running a small business though, realistically, is this really the killer use case? Because it seems like a small business, if you just show them, look, here's the bad medium and good projections for your company, isn't that already pretty good guidance for them? Yeah.

**SPEAKER_01** *00:20:52*

It's definitely a start. But it depends on how good of a job you want to do. And there's also a lot of nuance in the models that you start to appreciate as you do it. So a similar question you could ask is like, why do you have a system that deals with odd numbers? Like if it just had even numbers, in some cases, that's good enough for decision making. And you would be correct. But in some ways, you might as well have odd numbers. Odd numbers will help make the math a lot more elegant.

**SPEAKER_00** *00:21:17*

Yeah, yeah, yeah. You're basically saying, look, yes, you could do a crude version, but why doesn't everybody just grow up learning that this is the real way to do forecasting?

**SPEAKER_01** *00:21:25*

I would also flag that the lower and upper bounds, as typically done, are very crude and often deceiving. So depending on how you do the math, it's very possible that the lower and upper bounds in a system that doesn't do this will be wildly over, larger than they need to be. Or people will just put in very strange numbers. People won't agree on what the lower bound even means, for example. And if you're trying to do things seriously, that's a pretty dangerous thing. So for example, in effective altruism, we often are trying to determine like how much good will this intervention do? And if someone said, Oh, you know, here's my intervention, I've decided they could do between like $1,000 and $10 billion of good.

**SPEAKER_01** *00:22:04*

Those are my lower and upper bounds. I'm not going to tell you what that means. It came from my equation that's broken, but that's probably fine. Because, you know, why do we care about that? That really would not be acceptable. Right? It's much nicer if we could do it more correctly.

**SPEAKER_00** *00:22:18*

Yes. All right. So that's the flower shop example. Let's do an example of creating lots of value in production.

**SPEAKER_01** *00:22:25*

Here's one, for example, about like Syrian return E estimates from a 12 month period. I could view it with the variables and you could say, hey, depending on which country you're focused on, like we have a few different ways of estimating that. And then that all comes into like some number of like final refugees.

**SPEAKER_00** *00:22:42*

Okay, got it, got it. Yeah, this is, I think I'm getting this more so than the flower shop example, just because, you know, I run a small business myself. And I just don't see it as like a huge pain point for most small businesses, just because it's like, look, the financial model, it's already going to have error bounds anyway. So just being a little more precise, I don't see that necessarily as a killer app for most small businesses. But then when you show me like, look, Now you're a government and you're trying to predict how many refugees are going to return this year. And there's a lot of variables and you really do need a range because you're talking like plus or minus half a million.

**SPEAKER_00** *00:23:09*

So you really do need like the best planning you can or you're going to waste millions of dollars making the wrong preparations, right?

**SPEAKER_01** *00:23:16*

I would also say there's a lot you could start doing with this. So there's a sensitivity mode that shows for any variable in the end, where do the uncertainties come from? Because some of the inputs are going to be more uncertain than others, and some of those will wind up making the final variables more uncertain than others. So if you're trying to better understand the system, this kind of tells you what variables you should focus more on. It can be very easy for people to just estimate everything and then get caught up in the details or estimate the wrong things. Or very often what happens is that people spend a lot of time estimating things that are easy to measure.

**SPEAKER_01** *00:23:49*

but not actually that useful for the standpoint of getting more information about the final variable.

**SPEAKER_00** *00:23:53*

So yeah, for the people listening on audio, this is a very elegant looking visualization where you've got different countries, Bosnia, Afghanistan, Liberia, and you've got number of refugees per country, first year returnees, first year returnees. So is this a real example? Did somebody who's really in government use this to decide how millions of dollars of preparation budget are going to go?

**SPEAKER_01** *00:24:15*

I use this as one of the existing public ones that people made that was done. Like, I have no clue. My guess, not too many people are enthusiasts just about this thing. So maybe I do know that there are definitely some NGOs and like several effective altruist organizations that have used guesstimate. Within effective altruism, guesstimate is used a fair bit for doing expected value analysis. So typically, like how valuable was your org? For that, there are a lot of costs and benefits and you want to break all of those down. And then hypothetically, you could then give that expected value estimate to funders who could then like mess with the inputs, decide if the outputs are kind of where they want them to be and make decisions

**SPEAKER_01** *00:24:54*

about funding. Nice. All right.

**SPEAKER_00** *00:24:56*

So that is guesstimate. And then we can move on to squiggle.

**SPEAKER_01** *00:24:59*

Yeah, so Squiggle is a form that is kind of like Guestimate, but as a programming language. So Guestimate is more, you know, there's a UI where there are nodes and you draw them to each other. That doesn't work super well when you're adding a lot of complexity, when you're adding custom functions, when you're adding, when you want like modules to talk to other modules. In order to do things like that, programming as language is typically a better go-to. So we made something that it compiles to JavaScript, so it runs in the browser. We wanted to make a technical toolkit of Monte Carlo simulation tools and UIs that are all accessible in JavaScript. At the same time,

**SPEAKER_01** *00:25:34*

we wanted to have an easy language that people could see, read, and understand. So here's like a very simple example. If you go through our docs, you'll see a bunch that you could play with that all of them are interactive. So in this case, there's a classical question of how many piano tuners do you think there are in a specific area? Boston is one. So this is an example of how to make that into something more programmatic, right? One key difference of it from a regular programming language is that we treat probability distributions as a first class citizen.

**SPEAKER_02** *00:26:05*

Mm-hmm.

**SPEAKER_01** *00:26:05*

So now these are just one type of variable. And we make sure to, when using the functions on that variable, do the math correctly and try to do a good job showing you decent results, right?

**SPEAKER_00** *00:26:18*

Got it. OK, so it's like if somebody asks you to use Python to code up like a Monte Carlo simulation of a city that has a population that has a resulting amount of piano tuners, it's a lot of people know how to bust out Python and do it and have a bunch of numbers stored inside of variables. But you're saying, ah, you don't have to store a number inside the variable. You can store a special type of value, which is a probability range. And then you'll just get like smoother Monte Carlo type output.

**SPEAKER_01** *00:26:44*

Yeah, there's a lot of ways to do these types of things, and different ways come with different advantages and disadvantages, right? So there is an interesting ecosystem in Python, and someone actually, some people at Rethink Priorities made something called SquigglePy, which is kind of a library that takes some of the ideas of Squiggle and helps implement them in Python. Python does have a large toolkit of PyMC3 and other tools to do heavy Monte Carlo simulation work. But they typically have a different spin on it. Typically, the Python things are going to be more terse. The language is going to definitely not look as clean. And also, because it is Python, it's not going to be as integratable into web environments.

**SPEAKER_01** *00:27:21*

So if you want something that could be easily put onto prediction markets or easily shared with other people online, I think Python is typically a bit much.

**SPEAKER_00** *00:27:29*

Nice. And it looks like this interface is inspired by Brett Victor, right? Like that famous guy online who shows how you can like visualize concepts and like make programming languages more visual.

**SPEAKER_01** *00:27:39*

I think he's been a huge inspiration to this field.

**SPEAKER_00** *00:27:42*

Totally. Okay, cool. So that, yeah, so that is Squiggle. I can see it's quite powerful here and it embeds much like a playground. All right, what should we look at next?

**SPEAKER_01** *00:27:52*

So yeah, the next thing I'd focus on is just Squiggle AI. Once we have the language, the most next obvious thing to do was use LLMs to actually write the language. So for example, over here, I just wanted to give it like, hey, how much would universal basic income change labor supply in the US? And it's able to quickly put together a whole bunch of input assumptions, guess the parameters of those input assumptions, and then give some kind of analysis of the output.

**SPEAKER_00** *00:28:18*

Okay, okay, okay. All right. Yeah, I mean, this is pretty sweet, because as a human, it's kind of tedious to build these models. But now that you've developed this other tool, Squiggle, which can represent these complicated models, it's now just one more step to be like, okay, LLM, like, output a Squiggle model. So you can ask it a question, and you can get back this very nicely engineered probabilistic model.

**SPEAKER_01** *00:28:40*

Yeah, a lot of people are not very used to this type of modeling. But we found with Guestimate and with Swiggle that often the key intuitions and insights and heuristics when creating these models are not too hard to encode into LLMs. So LLMs are a very good partner to generate pretty strong expected value analyses for people. It's not quite there yet. There's definitely more work to do to match the top people. But I think we're getting to the point where cost-benefit analyses and firmly estimates made by LLMs can be a pretty useful part of the conversation.

**SPEAKER_00** *00:29:11*

So what applications does this have for super forecasting? Because don't you think super forecasters in their head, they have a model like this? So are they dumping it out in software? Are they keeping it in their head? What are they actually doing?

**SPEAKER_01** *00:29:24*

So, yeah, that's a great question. So super forecasters and super forecasters is a specific term from the super forecasting or the good judgment project. But what you probably care about is more like top forecasters on platforms like Metaculous and Manifold.

**SPEAKER_00** *00:29:40*

It's not it's not a real super forecaster unless it comes from the Philip Tetlock region of France.

**SPEAKER_01** *00:29:47*

I think they trademarked the name. And I'm trying to say it's only you can only call it a super forecaster if you pass their specific test.

**SPEAKER_00** *00:29:54*

All right, all right. So I'm going to start saying just top forecasters.

**SPEAKER_01** *00:29:57*

Yeah, I think that's a great term. Good forecasters use a wide variety of different tools. So they'll use different journal research tools. They'll use different ways of doing investigation. They'll call up people who are in the right places and just ask them questions. Another thing that they often do is they do cost-benefit analysis, or they'll do Fermi estimates. So a lot of them will use Excel. They'll use Google Sheets, and they'll use Guestimate. And some of them more recently have been using Swiggle. Nuno Simpere, who's a top forecaster, worked with us for a long time and continues to use these tools. There is a kind of separate question here, which is arguably one downside of forecasting is that they focus on verifiable

**SPEAKER_01** *00:30:38*

questions typically. So the forecasters will typically focus on like, will the GDP estimate be in 2027 according to a known entity? They won't forecast something like how much value will be produced by this project, because typically there's no super obvious way to verify that. Right. So I am very interested in like, how do we get to these less verifiable, but still important questions? Those are more on the evaluation side. And some of that is like something that this works well with.

**SPEAKER_00** *00:31:04*

Interesting. I wonder if there's also a way for somebody to get credit for having a really good model, even if they don't end up winning the prediction market or, you know what I'm saying? Like, yes, like imagine that the real outcome happens and it's something that they gave a pretty low probability to, but other people agree that they had a really good model, you know, like, shouldn't there be like a better scoring function?

**SPEAKER_01** *00:31:24*

So I think you'll – basically the way I'd phrase it is that prediction markets right now are very naive and basic compared to what we could imagine. They're definitely not the answer to all reasoning and all ways of coming out with correct knowledge. So prediction markets don't incentivize people to contribute data, for example. They're not like Wikipedia. Yeah, I think a more mature ecosystem would be something that just like, finds out like, you could just give it whatever information that you have. And then it'll just pay you in proportion to the value of the information. It could be like, here's a data set that no one seen before, or it could be here's a cost benefit analysis.

**SPEAKER_00** *00:31:57*

I think that with squiggle, you might have a piece of the puzzle here, because when I imagine the ideal manifold type prediction market site or the ideal poly market site, it wouldn't just be people saying a prediction or a probability from zero to 100. It would also be like uploading their squiggle and be like, oh, this is my squiggle. This is your squiggle. Oh, here's some information that made you update your squiggle. So I should get paid for that. Right. Isn't that more like the ideal knowledge extraction cooperation system?

**SPEAKER_01** *00:32:21*

Yeah, I think what you're describing is more where things should be going. Some of the prediction platforms have tried to start encouraging people to write good comments. But there just hasn't been all too much. The prediction market space is actually quite small. There's not that many tens of millions of dollars going into making engineers to create some of the even obvious tooling. But generally, there is a big space of how do we encourage people to provide useful information. And I think that's really where we should be going down. Yeah.

**SPEAKER_00** *00:32:47*

I'm glad you're focusing on this. I mean, it's clear there's a lot to do with extracting human knowledge better and getting more out of prediction markets. And yet, and yet prediction markets have just broken through as even a place that people check, you know, even for like the US presidential election. I remember on election day, my wife and her friends were like watching the TV news networks. And it was pretty clear Trump was like 95% chance of winning. And they're like, Oh, it's still close. It's still close. They're like, what are you talking about? Look at these prediction markets. Prediction markets have already broken through as a reliable news source that's

**SPEAKER_00** *00:33:16*

doing better than anything we've had before it, and yet it's still such early days. They're still tapping into such a small fraction of their potential.

**SPEAKER_01** *00:33:24*

Yeah, I think prediction markets, like they're basically at any point in time, a whole bunch of intellectual innovations that are somewhere in the line between like totally theoretical and like totally applied everywhere. And prediction markets is one of the more exciting ones that we have today. That is like doing an okay job, probably more exciting than some of the most obvious ones. And that's one reason why it's getting a lot of attention by this community. But it still has a long way to go. And we still have a lot more to do.

**SPEAKER_00** *00:33:47*

Isn't it a good point in favor of the rationality community now that prediction markets are getting more and more successful? Because it's like, look, we were all yelling this stuff since the 2000s, right? We were all saying, hey, we need prediction markets. Robin Hanson was the one leading the charge, but the less strong community was pretty much on board.

**SPEAKER_01** *00:34:03*

I think some of the rationalist and EA communities are very much into truth-seeking, as they would put it, and empiricism, rationality, Bayesianism. They're pretty sophisticated on this strand of thinking, but they also have specific choices about what they believe is actually a way of producing information in the world. Given that, I think they're doing a very good job. Of course, some other people would probably protest and say, the foundational way that you're coming up with knowledge isn't correct. But I think given the worldview that we're close to, I think that these communities have been like ahead of the curve. And that's one reason why I'm excited to work with them.

**SPEAKER_00** *00:34:37*

I often bring this up when I tout how good the rationalists are, because I'm like, look, we could have had prediction markets 20 or 30 years ago if people just knew better. Right. Like there was no fundamental. I mean, if we had the Internet, that's all it takes. The Internet's been around for more than two decades. We could have been doing this 20 years ago if the government regulators were on board, if more people were on board. And so I often bring up this example and I'm like, look, What else do we know that you don't? We as rationalists, what other insights have we had that we still have to drag society along to? I think there's quite a few insights like that.

**SPEAKER_01** *00:35:10*

Yeah, I mean, there's a lot here. I mean, generally, I'm very much on the board of... Yeah, I think that this community is pretty ahead of the curve with regarding to these traits. That said, I mean, this community also has, they're very much optimized for elite college students and the types of people who learning these would be easy to do. I would say that given how smart this community is, you'd think that they'd have an easier time convincing others. And So I think that it's not exactly that this community is hyper-competent. There are definitely some significant lacks. And I think that one of the reasons why I think I'd like to focus more on epistemic

**SPEAKER_01** *00:35:46*

tooling is I think that if people could become smarter and more reasonable, one thing that they could do is figure out how to make other people smarter and more reasonable. I think right now we're not exactly passing the par.

**SPEAKER_00** *00:35:55*

For me, it's just a very interesting observation because a lot of people, when they think about rationalists and they think about less wrong, a lot of people are like, oh yeah, that was like 1.0 and everybody's moved on. Now you've got post-rat, you've got the post-rationalists. Now you've got modern AI labs. They've figured out that AI just needs to predict tokens. So none of the old Eliezer Yadkowski predictions are relevant. A lot of people's mindset is like, oh yeah, we've passed by that old 1.0 rationalist community. Whereas my mindset is like, oh no, we are still in the process of dragging society to a place that we were decades ahead of. Like if you look at rationality in 2009, we knew about prediction markets.

**SPEAKER_00** *00:36:29*

We knew about IntelliDynamics, right? This thing about like, oh my God, GPT-03, it's making up ways to fake like it did the job. Yeah, we were talking about that in the 2000s, right? Like we knew about this stuff and there's actually more stuff that we know that the modern conversation still hasn't caught up to yet. Effective altruism, the fact that it's even controversial, it's getting more and more mainstream, but it's clearly the endgame. Society's not going to pull back from effective altruism, right? So it's like we figured out this stuff and we know it's correct. We know IntelliDynamics is correct. We know AIs are going to converge to maximize utility in some form.

**SPEAKER_00** *00:37:01*

We know this stuff and we're just slowly dragging society along and we're not done with the dragging yet.

**SPEAKER_01** *00:37:08*

So there's a lot there. I mean, I'm broadly in a very similar camp to you, in the sense that, like, I definitely agree much more with EA's stance. I don't have all too much... I don't spend much time listening to the post-rats and what some of the modern AI labs say about these greater topics, which kind of tells you what I feel about them. I think that... Oh, man. From my position, I'm not sure how amazing EA and LessWrong is, but I am pretty sure that other groups are less impressive. So I'd hope that like...

**SPEAKER_00** *00:37:39*

You know, they say that's what it feels like when you've truly mastered a skill, right? A lot of people are too humble to actually feel like the master, but they just notice that everybody else around them is strangely incompetent.

**SPEAKER_01** *00:37:49*

I'm very much hoping that 40 years from now, people will look back and say, all of us were very wrong if only we'd have realized these obvious things. I would hope that they'd say maybe EA's were less wrong than some of the other groups. I think we all have a long way to go. At the same time, I'd very much agree that... Yeah. Some of these groups, I'd say like the post-rats don't seem super on it to me. Like they just don't have many full-time people thinking and writing about these things. So I'm not sure how much to pay attention to that. And then the modern AI labs, I have a lot of respect for them when it comes to thinking about how to speed up AI,

**SPEAKER_01** *00:38:22*

right? I think for that type of issue, they probably use a lot of good techniques, but I'm thinking of anything outside of that. I think there is reason that almost anyone would be skeptical.

**SPEAKER_00** *00:38:33*

Now, speaking of improving society's set of prediction market tools, one tool that you've hacked together is MetaForecasts, right? Show us that.

**SPEAKER_01** *00:38:44*

It's pretty simple. Basically, it's just like an aggregator of the other forecasting platforms. So it both has the questions of a whole bunch of them, but it also has an API that a few others have used in order to create other better visualizations of what's going on with forecasting.

**SPEAKER_00** *00:39:00*

So the main platform this is aggregating is Manifold, Polymarket, and it looks like Smartgits. What else?

**SPEAKER_01** *00:39:05*

Yeah, you could see a full list over here. So it is going to include even hours like Foretold, Guestimate, et cetera. All that said, Manifold just has so many questions. It does tend to dominate sometimes.

**SPEAKER_00** *00:39:18*

Gotcha. Yeah, Manifold does have a lot of questions just because people don't have to put real money at stake, right?

**SPEAKER_01** *00:39:25*

That helps. Yeah.

**SPEAKER_00** *00:39:26*

So I noticed there's still quite a lot of prediction markets that you're aggregating over. So it's interesting. Like if I want to know the probability of some kind of peace deal in the Ukraine war, my next best alternative is I have to open Polymarket. I have to open all these other forecasting sites. And so typing in a meta forecast might actually be my most convenient option, right?

**SPEAKER_01** *00:39:42*

Yeah, I think basically there are a whole lot of forecasting platforms now. So often it makes sense to just do one search in an aggregation platform, like Metaforecast, to get a sense of what could be in all of the different forecasting platforms.

**SPEAKER_00** *00:39:57*

However, there's arbitrage going on, presumably, right? So I'm not going to get surprised and be like, oh my god, Polymarket has such a different analysis compared to Manifold, because somebody's already going to have both tabs open and buy one up and sell down one so that they're very similar prices, right?

**SPEAKER_01** *00:40:12*

So that would happen in cases where the markets are very similar to each other, when they're very liquid, and when there's a lot of money at stake. Often that's not the case. Often you don't get all three. So sometimes you do, and in those cases, you're right.

**SPEAKER_00** *00:40:24*

So it sounds like as humanity gets more mature with our prediction market technologies, maybe an aggregator will have less value because the individual sites will just already be on the ball.

**SPEAKER_01** *00:40:35*

So yeah, I think that there are a lot of questions about where is a forecasting infrastructure going to go in the medium to long term. Another key aspect, as I kind of mentioned, is that different forecasting platforms have different questions right now. So you still have that to consider. I think longer term, there's a big question about what AI is going to do with this. So it seems like AI forecasters are quickly getting to be as good as mediocre. human forecasters. So arguably, we really should be having websites where you could talk and engage with numerous AI forecasters. Some of the infrastructure is being done. I imagine there could be a lot more.

**SPEAKER_00** *00:41:10*

Yeah, and we're going to talk later about some of your views on AI for forecasting and AI for a number of social institutions. I think that's a big area that you thought a lot about. So let's come back to that. Let's just do your last demo here, Open Annotate.

**SPEAKER_01** *00:41:22*

Yeah, so this is a very brief thing, but I think it gives an idea of what the directions I'm working on around evaluation and how we could use LLMs to scale evaluation in ways that I think some people aren't thinking about. When people think of evaluation of articles, typically they imagine there's one evaluator or there's one set of evaluations that comes from one entity that can't itself be evaluated. And I think that's often an incorrect view of things. Given that we have LLMs and given that we have ways of understanding them, I think we might as well just throw more resources at the question, do things a whole lot of ways, eval to evals, et cetera.

**SPEAKER_01** *00:41:58*

Here's a case of just several different LLM agents all reviewing one of Sam Altman's essays. A lot of his essays are highly speculative and very questionable. But at the same time, they're written well. So here's an example where the clarity coach in the question does flag that this is a well-written essay.

**SPEAKER_00** *00:42:18*

So OpenAnnotate is a tool for humans to annotate humans or also for AI to annotate?

**SPEAKER_01** *00:42:23*

Right now it's just for LLMs to annotate.

**SPEAKER_00** *00:42:26*

Hmm.

**SPEAKER_02** *00:42:26*

Yeah.

**SPEAKER_00** *00:42:27*

So there's a lot of people asking LLMs to give them feedback on their writing as well as you like summarize other people's writing. So you're basically saying, well, why don't we just, when you're using your browser to browse the web and read all this stuff, why not just always have the LLM feedback there?

**SPEAKER_01** *00:42:41*

I'm saying a bunch of things. I'm saying that basically this type of thinking could lead to a very interesting set of features and functionality that I think deserves a lot more exploration. This is not only about it being a browser extension. It's also like, for example, in this case, we have all the articles come with a list of their evals In a table view, you could see what all the evals say about everything. So you could start finding biases in the evals. So the bias detector eval, ironically enough, is very negative compared to the EA impact evaluator.

**SPEAKER_00** *00:43:11*

Yeah, yeah, yeah. You know, I've never thought about that, but this makes so much sense. I mean, imagine just training your own agent. You could be like, look, I like detecting when it seems like people are biased. I just want you to always highlight that. I'm telling my agent... And then I have this agent looking over my shoulder as I'm reading the web, as I'm reading social media. It's like, hey, you wanted me to alert you of bias. Well, this person has written like a million articles about this. I'm detecting like a high probability of bias here. Or like, oh, this person is bringing up this argument that seems to have been debunked. So it's basically like whatever I want to have annotations about,

**SPEAKER_00** *00:43:41*

I could like have that automatically now with the power of LLMs.

**SPEAKER_01** *00:43:44*

Yeah, that's the idea. Basically, there's so many ways that could be valuable in order to have LLMs take text information and do useful things with it. I think it's worth a whole lot of exploration of just trying out a whole bunch of those ways, getting as much information as we can about what they would look like and how they would be used.

**SPEAKER_00** *00:44:02*

It's very interesting because everybody knows now when you write code, it's very rare to raw dog your code editor. I know I personally I'm using cursor. So as I'm typing code, I've got AI suggesting very useful auto completions of pretty big blocks of text. So everybody knows you don't really raw dog writing anymore. And it seems like reading is actually still pretty raw. Like I'm scrolling social media, I'm reading people's posts, and I don't have like an LLM assistant on the reading side of things.

**SPEAKER_01** *00:44:26*

Yeah, totally. And imagine like a more sophisticated world would look like one where anytime you read anything, you'll get highlights of all the problems that you'd be interested in about that thing. It also get information about like, what's all the important context to this document? What are the potential biases? What are the things not mentioned that really should be? There's a whole lot of extra information that's typically useful about any specific text that we typically totally leave out of the discussion right now.

**SPEAKER_00** *00:44:52*

Yeah. I'm willing to make a prediction that in the next two years, it'll be very common for people in our social circle to use some kind of LLM-based assistant to do their reading, their normal daily reading. And it's actually funny enough, I've been thinking of hacking together my own little product, not on the reading side, but on the listening side, because I have such a huge volume of podcasts and interviews that I like to listen to every day, but it's become way too overwhelming. I would love to just... slash it down to like the best third. But how do you get the best third? Well, I need the AI to help me. So I've been thinking about making the product on the listening side,

**SPEAKER_00** *00:45:27*

and you've been thinking about doing it on the reading side. And I think the world needs both.

**SPEAKER_01** *00:45:31*

There's a whole lot of like this obvious analysis. There's something called the Black Spatula Project. They found a scientific error that made a big splash around black spatulas. It was claimed that they were incredibly dangerous because of a miscalculation. Like people did some math on them, thought that like, hey, these black spatulas are going to create health hazards. Lots of people threw out their black spatulas because they were saying, oh, no, we need to panic. We need to freak out. But it comes out that this was just a mistake. And it was a mistake so simple that you could have caught it with an LLM if you were careful, arguably.

**SPEAKER_00** *00:46:00*

Yeah. Got it. Got it. Yeah. So the world is full of communications, you know, big white papers, policy papers, documents that the president is supposed to read. And these are all sprinkled with all kinds of errors. And normally the errors just slide. And now you're saying in the age of LLMs, we're going to get a lot more rigorous and there's not going to be careless errors.

**SPEAKER_01** *00:46:19*

Yes. Yeah. There's a huge space of like, there's also a huge spectrum between on one hand, you have articles with errors in them of many different types. On the other hand, you have analyses, like how much novel interesting information actually is in this article. And the more we're able to have that kind of analysis, the more people could hill climb on it. And hopefully, some of that could create positive alignment, where we have very strong evals for like, how valuable is information. And then other people are trying to provide information that's valuable. So very strong evals make strong writers.

**SPEAKER_00** *00:46:53*

Right. And so your tool is focusing on evaluating the writing, not just augmenting it for the reader. Right. All right. Let's talk about effective altruism. Are you an effective altruist?

**SPEAKER_01** *00:47:06*

So I'd say yes. That's the short answer.

**SPEAKER_00** *00:47:10*

I would say yes as well. It's kind of funny because a lot of people who get asked that question, EA, it's notorious for having people be like, well, I'm EA adjacent. It's like an epidemic of people saying that.

**SPEAKER_01** *00:47:20*

Yeah, I think post FTX specifically, that's been a thing. But there's also no very clear definition or line in the sand about exactly where EA ends and something else begins.

**SPEAKER_00** *00:47:30*

Right. You know, when the whole FTX thing happened, you know, Sam Bankman freed. He always talked about being an effective altruist. He donated to EA causes and then he turned out to be like an immoral criminal. And some people are like, he's not immoral, he's just doing what EA says. EA says that you just maximize expected value even if you screw people along the way, whereas most EAs like myself disagree that that's what EA says. So anyway, when that whole FTX thing happened, my attitude is like, well, obviously EA still makes a ton of sense. Just because this guy is a criminal and an asshole, that doesn't really change my passion for EA. What do you think about that?

**SPEAKER_01** *00:48:04*

I mean, I'm very much already in this camp, right? I already agree with you. So, of course, yeah, I'm inclined to not make too much of SPF as one specific individual. Personally, I think I spent a while trying to study what happened with SPF. I think that he comes across to me as a power-seeking Machiavellian in the same lines as many other people, like as Elizabeth Holmes, as Napoleon, as... There's like a long line of destructive power-seeking multilevelians. They had very different reasons for their behavior, but they were still able to use some moral reasoning to justify it.

**SPEAKER_00** *00:48:37*

Exactly. So when this happened, it's not like the EAs who were supporting him knew that he was a criminal, right? So when he turned over his cards, he's like, surprise, I'm using customer funds to make these investments. Like my balance sheet doesn't look like what you think it does. It's not like that piece of the puzzle now goes and reveals that EAs were immoral. Like it's just one guy who turned out to be a criminal. I think it's analogous to when Bertie Manoff revealed that he was doing a Ponzi scheme. it's not like everybody was supporting him is like, aha, capitalism is rotten because look at Bernie Madoff. It's like, wait, what? No, one guy just did a scam.

**SPEAKER_01** *00:49:11*

Yeah. There's a lot to unpack here. I do like nuance. So I'd probably say that, you know, I think everyone close to SPF could have probably done certain things to investigate more. I think it is true that people didn't know what was happening, but there could have been more caution and more care spent on it. Some of that is from the EA standpoint. Some of it's from the $8 billion of people who put their assets in their funds. I really hope that those people could have organized something. So I wouldn't exactly say that- Just to be clear,

**SPEAKER_00** *00:49:38*

you're saying the effective altruists around Sam Bankman-Fried could have done better due diligence than Sequoia, which is the number one well-established VC firm. You're saying, yeah, Sequoia failed at their due diligence completely. They had something up on their website lionizing Sam Bankman-Fried up until the day of the collapse. But these effective altruists around him, they should have just done better than that.

**SPEAKER_01** *00:50:02*

I also think Sequoia should have done better. Like, I think everyone failed close to it, right? Like, this was a failure of everyone.

**SPEAKER_00** *00:50:07*

Yeah, and I do agree with you that everybody failed, right? To me, it's just crazy. I just have a sense of perspective where when this failure happened, and I'm like, yeah, failures happen. Like, criminals happen. You know, Bernie Madoff... is nothing about capitalism right like the system under which bernie madoff operated taking people's money trying to invest it to make more money that system capitalism financialization that is a perfectly good net positive system just because one guy exploited it and people didn't catch him for years like for years some people were suspicious some people weren't he had a lot of high quality investors that he screwed over and to me it's like very analogous like yes some

**SPEAKER_00** *00:50:42*

people could have done better but like so what this has nothing to do with effective algorithm

**SPEAKER_01** *00:50:47*

I mean, I broadly agree. I think a lot of the people who dismiss EA because of SPF just really have not thought we're engaged much with the discussion. A lot of them would say things like, oh, SBF was a bad person. Therefore, I'm going to stop helping people. And I think that's just totally ridiculous. At the same time, I think you do have to be a bit careful sometimes on exactly what you point to in terms of like, I think it's kind of tempting to say EA is totally perfect. And I think EA could have probably done more to watch its own back because EA got really harmed from this whole thing. Like a lot of EAs got pissed off afterwards. It was like a huge mess.

**SPEAKER_01** *00:51:22*

um obviously no yeah so like i think a lot of people could have done more and we should learn a lot from it as a full community and um try to stop against bad actors in the future at the same time i don't think that like um spf changes my opinion that i want to try to help people in the world and i want to try to do it smartly which is a lot of like the core of what yeas care about

**SPEAKER_00** *00:51:43*

Exactly. There's a lot of people who are of the mind of like, look, this brand is irreparably tarnished. Like we need a new brand. We need to pivot to something else now. And I'm just like, look, at the end of the day, when I have some money left over and I want to do a good deed, I want to give it to people that I can efficiently help. I'm not going to go to a freaking puppy charity. I'm going to look at how I can use $100 to drastically improve somebody's health for the next 50 years of their life. I'm still interested in doing that. And I don't think that I need to call that something other than effective altruism.

**SPEAKER_01** *00:52:15*

Yeah. Sorry. I largely agree with you, as I often say. I'd say the brand of EA, I think, very arguably, the specific brand of the specific thing that we know as EA, I think is not that big of a deal. I think that EA doesn't have to promote itself all too much. And it doesn't like like the brand is not super great now because people just have negative associations for good reasons or bad. But there's a different question of like, you know, do we think that it's morally reasonable for people to still try to help people and still try to use math and smart reasoning when doing it? And I think I'm incredibly skeptical of people who say we should stop doing those

**SPEAKER_01** *00:52:51*

things in order to. Yeah, because of SPF for some reason.

**SPEAKER_00** *00:52:55*

Now, even this whole concept that the brand has so many negative associations, I even think that that is blown out of proportion. I can tell you right now, if I go ask my wife, what associations do you have with effective altruism? She'd be like, altruism? I think altruism is good. Like she won't even know what I'm talking about.

**SPEAKER_01** *00:53:13*

It's complicated. There's been a lot of discussion about this in the EA community. I think some people are on the end of like, no one knows what EA is yet. We still have to promote it. Other people are on the end that say some smart people on Twitter and some of the smart intellectual people do know. They just heard bad things about it for bad reasons or for their reasons. So that itself is a thing. All that said, again, I don't know how much this branding specifically really changes things. If we're trying to advocate for what we believe in, I think that's something that we could do without mentioning effective altruism. Often that's just going to get in the way for multiple reasons.

**SPEAKER_01** *00:53:46*

We just want people to be more altruistic, help the world more, and also to be more rational. And hopefully we don't get other takes that we're not sure about to be part of that equation. And I think those things could be done without the term effective altruism. I think there's a lot to it, but yeah.

**SPEAKER_00** *00:54:02*

One of the lessons that I actually learned from effective altruism and from Will McCaskill's first book, Doing Good Better, which I highly recommend, is even if you don't talk about effective altruism, just the idea that altruism could actually be good. Like the most obvious thing when you put it like that, but there's a lot of people walking around right now who have become so cynical to this idea of like, every charity is corrupt. It's just all overhead. And you never know, like you go do something. It just says it's as likely to backfire as it is to do good. And when you talk about effective altruism, you don't just learn that some charities are a hundred times more effective than

**SPEAKER_00** *00:54:36*

other charities. You also learn that we can pretty confidently say that some charities are in fact good. That altruism is not like this impossible problem. Like it is in fact possible to give somebody resources who you don't know and actually help them.

**SPEAKER_01** *00:54:51*

Yeah, I think from my point of view, anyone somewhat serious about the topic, if they've read at least one to three books about it, they'd realize that it's a nuanced issue. And out of the world of thousands and thousands and thousands of charities, there are at least some that are a pretty decent bet and have statistics. My guess is that almost none of these people that you're talking about have done this. And a lot of people kind of work on vibes. And a lot of those vibes are kind of based on what's convenient for those people. Like, it's amazing for you if you believe that charity is useless, because then you could justify not spending any money on charity.

**SPEAKER_01** *00:55:18*

That's awesome. I'd love spending no money on charity. But I don't know, like, yeah, I agree that like, this is kind of like, my representation is that this is kind of like an unserious point. That said, that doesn't mean that there aren't some more serious scholars who are critical of EA for other reasons. But those are other reasons. The common thing is pretty stupid. Or it's kind of justified for reasons are pretty obvious, I think.

**SPEAKER_00** *00:55:42*

All right. So adjacent topic here. A lot of us effective altruists are moved by many different utilitarian arguments. The idea of like, look, let's optimize some metric in the future and multiply the probability of the metric times the value of the metric, like number of lives saved or number of years of pain reduced, that kind of thing. One argument that people bust out against that kind of thinking is called the repugnant conclusion. They're like, look, if you take this to the max, you're going to end up with a world of like, okay, there's like 100 billion humans on Earth now, but they're all living like minimally okay lives. Like they're all just like eating gruel.

**SPEAKER_00** *00:56:17*

They're packed into like very tiny bedrooms, like almost like cages. And that's kind of like the repugnant conclusion. Like they would tell you like, yeah, my life is barely, barely worth living. And in your mind, you've written that you think the repugnant conclusion is actually fine. So why do you think that?

**SPEAKER_01** *00:56:33*

So this is a complex topic. I would say there are different levels of looking at it. I'd say one level to begin is I think it's easy to try to use theoretical examples that we barely understand in order to make important points in ways that are kind of dumb. So for example, I could imagine someone saying, hey, I'm a billionaire, and sure, I could help lots of people in the world, but there's this repugnant conclusion. And according to that, in this very theoretical constraint, in this incredibly theoretical world, It's possible to reach these weird settings. Therefore, I'm not going to donate anything. And that's ridiculous. That's insane. Like, I think you've kind of gone haywire with the way that you reason about things at

**SPEAKER_01** *00:57:09*

that point. I think any realistic take would say this is one example of many to have on one side of this debate. There are points for and against. In specifics, I think the repugnant conclusion typically isn't anything that concerns utilitarians at Ye's much. A lot of it is kind of saying, hey, it's up to you to decide how to value people. You could say what you think the zero point is at which someone is net valuable, like where you think that their life is net considerable and where it's below that. So yeah, you start making trade-offs based on where you put those values to people. And if you decided that at the end of that, you don't like what you see,

**SPEAKER_01** *00:57:45*

that probably tells you more about the specific way that you put value to people than it does actually the whole way of doing value in the first place. So it probably tells you that the bar just has to be raised a little bit and then you'll be happy.

**SPEAKER_00** *00:57:57*

I agree with you that it's ridiculous to use the repugnant conclusion as a reason why not to do charity today, just because we're so far away from that. So even if you agree, yes, it's a slippery slope, I don't like where the slope bottoms, it seems like we're really far up the slippery slope and we can afford to slide a little bit. But then my question for you is like, okay, fine, just in theory, purely in theory, don't you think the repugnant conclusion is pretty repugnant?

**SPEAKER_01** *00:58:20*

Again, to me, the repugnant conclusion is kind of chosen based on the utility function that you provide. You're the one who says, hey, this is what zero means to me. I have this specific amount where this person is experiencing zero utility. Once you give that calculation, then the repugnant conclusion is saying, oh, well, there are these examples where a lot of people are close to zero. So according to this thing that you came up with, cost effectiveness optimization means that there are some scenarios where you'll have a lot of people above that zero standpoint that you specifically gave. But it's your choice. If you don't like that outcome, if you look at that and say,

**SPEAKER_01** *00:58:54*

hey, the result of my simple function to maximize utility created a whole bunch of people who are just above my zero point, and this specific thing feels wrong to me, then I'd be curious. Maybe you just have to change that zero point a bit to a point where you find the results reasonable and you also find the inputs reasonable.

**SPEAKER_00** *00:59:13*

I actually think that's a pretty good insight. So if I'm trying to say, look how repugnant it is that the optimal world with the most people living in it with the optimal allocation of resources is to give everybody a minimal amount of resources so that they have to eat like the bare minimum nutritional food that's the most efficient to produce. And if I'm saying all this stuff and I'm like, I don't like that, then you're saying like, well, why don't you just change your definition of what's actually minimal to then be a little bit better until you do like it because you're the one who's coming up with the definition.

**SPEAKER_01** *00:59:39*

Yeah, like you're the one in charge of this threshold. So if you decide that at the end of it, things at the threshold create negative value, and you're like, oh, this produces negative value, then that's a pretty good sign that you just set the threshold wrong. Like it's your threshold, right?

**SPEAKER_00** *00:59:53*

So it's kind of the slippery slope, and you're saying, okay, you don't have to ride the slippery slope all the way to the basement underground. You can always just say where the floor is using your own utility function.

**SPEAKER_01** *01:00:03*

Yeah. And there are a lot of these cases where when you actually get to specific examples, like just say we have 1,000 people in the real world making $20,000 a day or 10,000 making 1,000 a day, depending on how the math works out. It's kind of up to you to say which one seems better. At some point, I'd imagine a lot of people would stop, but stopping just means that the numbers work out. It doesn't mean that the whole idea of optimizing and trying to help people based on this type of math is wrong.

**SPEAKER_00** *01:00:30*

Yeah. And when we also talk about the repugnant conclusion and another observation is it's not like the cheapest things that you could give somebody, like the things that are the most resource efficient to give per conscious being. It's not like the cheapest has to be the worst. For example, like if you're giving somebody like the cheapest music to listen to, it can still be like really great music.

**SPEAKER_01** *01:00:49*

Oh, yeah. Yeah. Yeah, there's a lot of, I think, a lot of what seem like basic lives to some people, I think, are actually better than they may expect. When you look at the happiness curves and stuff, a lot of people seem to kind of enjoy their life even when they're poor. But all that is kind of aside to the main question of, like, this is a very specific theoretical experiment or, you know, thought example, that even getting aside of the empirics of what people think, you don't need that to say, basically, that... The basics of optimizing for utility are a pretty clean thing, pretty hard to argue against based on these very, very narrow scenarios.

**SPEAKER_00** *01:01:29*

Right. Okay, yeah, you have actually updated me significantly to feel like the repugnant conclusion is less of a big deal than I thought before. So bring on the number of conscious entities enjoying life. I think we will be able to give them enough resources per entity.

**SPEAKER_01** *01:01:45*

And again, I don't know how much the specific empirics plays out into it, because I imagine that in a lot of the specific decisions, we're going to be playing with things with quite a bit over baseline happiness. I will flag that there are some philosophical discussions tangential to this issue, and there are some smart people. with, you know, kind of deep philosophical takes that would argue points of it. So I think that there is like, this isn't exactly an open-shut type thing, but I think a lot of those arguments are going to be things that a lot of the public listening to this doesn't care about and isn't going to be focused on. But you should know that there is like a greater debate for specific aspects of this.

**SPEAKER_00** *01:02:24*

Cool. All right, let's go back to one of your biggest focus areas, which is thinking about the future of how to use AI for all these different use cases and improve society. So we did talk about what you call AI for evaluations. When we talked about open annotate, you're saying, hey, I could evaluate like the bias in your writing and other properties of your writing and give you a score. What are other types of things that could be automatically evaluated using AI systems? Yeah.

**SPEAKER_01** *01:02:52*

I mean, hypothetically, there's just like everything in the world that can be evaluated, should be evaluated, including like how good is evaluation? If you think that the evaluation is net negative, that itself is a type of evaluation. So you could do the eval saying that this other eval is gonna be bad and then just not do or publicize that eval. But practically speaking, I mean, like we should be evaluating like how valuable are all the projects? How valuable is all work going to things? A lot of this is really like commons goods and coordination questions that could be dramatically improved if we're able to get at all the different pieces. There's a whole lot that you could talk about in terms of how to optimize every

**SPEAKER_01** *01:03:25*

aspect of the world. Because I think almost all of it can be improved based on just better reasoning. And one way to play out that reasoning is in these evals. All that said, in terms of the things that your audience cares about and I care about, some of the big questions here about what to do about AI, what to do about AI labs, and what to do about AI arguments. Hypothetically, I imagine what we want to do is we want to have very good evals for what's expected value of doing the specific experiment. or releasing this AI in the wild, or doing the safety measure. Arguably, if we're able to be in the point where we could do great cost-effectiveness analysis that's done by LLMs,

**SPEAKER_01** *01:04:00*

then policymakers could just require that AI labs do this and just make sure that they don't do things that will go against it. That'll be a much more nuanced, sophisticated take than any crude measure like, oh, you can't go above this GPU bound or something.

**SPEAKER_00** *01:04:15*

As one example. Right. So just like helping argue for the right policy is basically how the AI could help?

**SPEAKER_01** *01:04:22*

I mean, also recommending policies. Generally, we want like AIs to be overseeing the key decision making and then to be flagging like which decisions seem net valuable to society and which one's net detrimental. And then the ones that are the riskiest should be flagged, like super duper flagged. And then that should go to policymakers and other systems. Right.

**SPEAKER_00** *01:04:43*

Yeah, you've got a larger vision, basically AI for governance, right? And one of the places where you've written about, like for starters, entry level is you could use AIs to help humans govern other humans.

**SPEAKER_01** *01:04:54*

Yeah. I mean, I think humans are mediocre at governing other humans. We just have coordination failures that really break down after some threshold. And LLMs are able to do a lot of the work that governance typically is, where a lot of governance work includes reviewing a whole lot of things, making sure the incentives are correctly. A lot of this detailed work could be done using intelligence. So arguably, we have some very, very powerful tools at our disposal. And this is both oversee humans and AIs.

**SPEAKER_00** *01:05:22*

So when I think about AI is getting smarter and smarter, and you'll find this even in OpenAI's language, it's like soon we're going to have AI that's going to be a drop-in replacement for a human worker and also a human manager and also a human CEO. So when I imagine this kind of acceleration where this is headed... I imagine the AI just starting to treat humans like a resource, almost ironically, like the way we treat computers, right? I just like bark orders at my computer, right? My computer is just my slave. I use it as a tool. So I imagine pretty soon you're going to have these AI CEOs that are like, you know, Elon Musk times 100, right? Which are like just barking orders at the humans, like...

**SPEAKER_00** *01:05:57*

manhandling the human basically like here you wear this headset and i'm just going to bark instructions at you and you just do the minimal thinking until i can give you the next instruction but it's going to be the ai manhandling the human and specifically it's going to be like look you have a body you have hands i need you to like go do this manual task for you like go be my plumber okay great now come back and like the next time i need a pair of meat hands i'll let you know but until then i'm just good here in cyberspace like That's how I imagine the tables turning pretty soon when I think about AIs ordering humans around. But you're saying, no, no, no, let's not think about that.

**SPEAKER_00** *01:06:26*

Let's just think about AIs helping coordinate human society.

**SPEAKER_01** *01:06:30*

I think there are a lot of things to think about. I think that trying to think through how AIs will manage the future of Tesla is a useful endeavor. However, I also think that AIs will help us manage Tesla. AIs will help us write regulations that could influence where Tesla is. Arguably, one of the main challenges that we have working with big companies is that it's very hard to police them. Some of that is because we're just not smart enough right now. But if we were much smarter and if we could oversee things much more, arguably we could create great incentives for companies, for example. And then that could lead to a much better world.

**SPEAKER_00** *01:07:02*

What do you think is a particular interesting case right now where the bottleneck for getting more out of a company is because it doesn't have good regulatory incentives? Does an example come to mind?

**SPEAKER_01** *01:07:12*

I mean, social media is one example where a lot of people have kind of given up on even trying to set good incentives over there because they think it's just too complicated for the government to be involved in.

**SPEAKER_00** *01:07:20*

I mean, I remember Zuck went on Joe Rogan and he asked a very fair question to me when Joe Rogan was bringing up like all the controversies around privacy and regulation and lawsuits. And Zuck was like, okay. If you were in my situation, how would you do this? Like, what do you think is a good policy? And Joe, this had absolutely nothing to say, which I actually understand. Like, I actually tend to think that Zuck is doing a reasonably good job, which I feel like is a controversial opinion. But in your view, you think maybe there's like a better policy that he should have been doing? And like, maybe I could point that out? What do you think?

**SPEAKER_01** *01:07:51*

I mean, I think that social media is incredibly powerful, right? It could create a lot of positive or negative externalities. A lot of people are spending a lot of time on it. You're changing a lot of incentives. So I think that right now, social media is very much optimized to make money for social media. That is optimized to create engagement, to create bait, and so on. There aren't that many incentives in the system to actually make sure that people wind up more accurate about the world or more happy, especially if that comes at the cost of them using social media. They just don't have that incentive. So arguably, a lot of government's job is to help make that incentive happen.

**SPEAKER_01** *01:08:29*

And there are ways of doing that with enough information. Yeah.

**SPEAKER_00** *01:08:32*

So maybe the way you're imagining it, it's kind of like GDP, but more for like happiness and quality of life. And then we like measure companies on how they're increasing that.

**SPEAKER_01** *01:08:42*

Yeah, there's a lot we could do here. In one world, you could imagine we have like a small agent, an AI agent that represents the United States' interest. That is, I'm watching every single decision that Facebook is making. Maybe a lot of these decisions don't even come from the humans involved because humans are very complex to deal with. They have secret motivations, all of that stuff. What if Facebook had an AI CEO, but this is an AI that was heavily evaled and understood by the US government, for example. So no, it's not going to do anything sneaky. We could observe its decision processes and make sure it doesn't do anything illegal as part of the decision process,

**SPEAKER_01** *01:09:19*

which is very easy for humans to do. So we could have a huge amount more control over this from the standpoint of the government or the collective interest. And similarly, I would say that the government has a lot of problems. I think that we should be trying to automate them. We should try to be overseeing them a whole lot more as well.

**SPEAKER_00** *01:09:34*

Okay. I mean, so I personally don't find this super compelling in the short term to be like, oh, we're going to make Facebook deal better with privacy because we'll have this new metric. I feel like that is a little bit of a reach in my opinion. But I think there may be a lot more applications just in terms of enforcing policies that are pretty clear. I mean, a lot of people are saying that President Trump is pushing the boundaries on a lot of regulations. So that's one area to look at. Yeah. It's possibly not him. I mean, possibly we could also be looking at like the IRS doing their job better, although the tax code can be pretty unclear. But there may just be places where it would be better if policies were actually enforced more.

**SPEAKER_00** *01:10:13*

And maybe I can help with that.

**SPEAKER_01** *01:10:16*

Yeah, I mean, there's just like so much within government. This is like a huge thing. I would also find that with Facebook, I'd agree that based on the way that timelines are going, I don't know if this will actually happen before crazy AI stuff happens. Arguably, the most important thing that EAs are focused on is making sure that the AI transition goes well within this. How do we make sure?

**SPEAKER_00** *01:10:32*

Right, exactly.

**SPEAKER_01** *01:10:34*

Yeah, the governments are making good decisions over there, right?

**SPEAKER_00** *01:10:38*

That's right. Yeah. Because we're having this brainstorm of like all this stuff would be cool. But realistically, if it's going to have an impact, the biggest impact you probably have is just this question of like managing the transition, how to not have like an AI takeover. So the kind of policies of like, oh, can we implement a policy on like when AI chips have to be shut off because it's too dangerous to continue? So like maybe AI can help with the pause AI type of policy.

**SPEAKER_01** *01:10:59*

Yeah, I think that's, yeah. All that said, if you are interested in the government in general, there has been talk about using prediction markets within the government. But generally, LLM agents, they're not going to be as... It's possible to make LLM systems that are more understandable, interpretable, and evaluatable than humans are. So having them at high levels of government for some kinds of decision-making can be a good thing if done very well. There's a much higher ceiling to what we could expect from LLM systems and human systems in terms of trustworthiness and other things like that.

**SPEAKER_00** *01:11:34*

They could make binding commitments in terms of what they promise to do. It's not just a promise. It meets these kind of audits in my code. I can prove that my code has this property where I'm not going to go do something else once I'm in office.

**SPEAKER_01** *01:11:47*

They could also know more information than a lot of people are allowed to. So you could have two LLMs representing two governments or two government entities who know a lot of secrets, who make a negotiation and then destroy themselves. Or these agents will be lost. So you don't have to worry about those secrets being leaked, but you're still able to have negotiation parties using those secrets.

**SPEAKER_00** *01:12:06*

Right. OK, let's go back to the policy regarding AI capabilities increase. So I am part of the pause AI organization. I think that we're playing with fire here. We've already gone too far compared to what a sane species would be doing. You have recently come to think that the pause AI position is kind of an expensive proposal and we need to be looking at, you know, more detailed proposals of, you know, combinations of actions that aren't as drastic as pausing AI. So maybe you can elaborate on that.

**SPEAKER_01** *01:12:33*

Oh, man. Yeah. I mean, there's a lot to this, I can say, for everything. AI policy regulation is a huge topic. Lots of people are working on it. And generally, a few of those proposals are just pause AI, right? Like a lot of the proposals are specific things that the government should do in order to best regulate AI, oversee it. You could slow down very specific aspects of it. So, for example, if we think that... I think it's very likely that the actual risks come from a subset of what's going on. So, for example, Microsoft or like Apple creating AI systems to... overlook your iPhone is not going to provide a dramatic risk. But OpenAI making the next training run,

**SPEAKER_01** *01:13:10*

if it's going to be heavily agentic and have an unnatural amount of power, that's where risks really may start happening more. So the first thing is just to really identify where that risk is and then really try to oversee that stuff first. And then if you really need to, really slow parts of that down.

**SPEAKER_00** *01:13:29*

Yeah, because in your recent Facebook post, you're saying, look, we can't just say Paseya because now we're wiping a trillion dollars off the stock market, which means a lot of people's lives get worse. So we really have to try to use a finer scalpel here. So where do you think we should focus on first?

**SPEAKER_01** *01:13:46*

I mean, I think that I'm not a I don't spend my time doing AI policy. There are several organizations that do. So I think Miri just released one policy report from a high level view. It looked pretty reasonable to me. There's even like the AI 2027 report that came out recently that goes on other aspects of it. And in general, there's been a whole lot of policy work. So to be honest, I'd probably kind of start there just naively where there's like a whole bunch of specifics. That said, some things I'm particularly enthusiastic about are things that use AI to help regulate AI. So for example, using AI is to audit AI organizations to make sure that nothing shady is happening.

**SPEAKER_01** *01:14:24*

I mean, there's some very basic things. Like we do want a lot of transparency about what's going on. We want to make sure that we could stop things when we need to.

**SPEAKER_00** *01:14:34*

Yeah. I mean, I feel like the kill switch is a pretty important piece for me. And it's been described as, look, every time a GPU gets shipped, the gpu it has to be part of a system that receives radio signals from an international organization with like you know matches like a public key that's known to be in the centralized organization which you know centralization is distasteful but at the end of the day i do think that we as a species need to at least have an off button like this is kind of like our last hope like there's a i think many of us agree there's a good chance that things are going to spiral out of control rapidly And it would be nice if we can set up some kind of move to prepare for that because

**SPEAKER_00** *01:15:12*

it seems like it's likely coming. So that's I tend to be sympathetic toward like hardware level off button type proposals.

**SPEAKER_01** *01:15:19*

Well, so there's a lot going on here. I think it's totally fine to have an off switch for a GPU that's easy to press. But we don't press it. That's different from arguing that we should stop all AI development now. I'm saying we don't need to exactly stop all AI development now, because AI is a gigantic thing. There are many parts of it, et cetera. And I'm just nervous about what this could do. But I think that they're implementing the technologies to make sure that GPUs are more accessible by state actors. That seems good to me. I think that this is a very unilateralist thing at the end. once um sorry as ai developers start doing more scary things especially at the

**SPEAKER_01** *01:15:54*

extremes this is something that really the whole the whole global community should be freaking out about and wanting to oversee and have some voice in and right now that's not happening so i'm very happy to like help push that along and then help for them to have the decision what to do which probably means um quite a bit more oversight and like some regulation especially at the scariest parts of this

**SPEAKER_00** *01:16:14*

Right, right, right. Okay, so I think your opinion is basically like, don't stop the frontier AI companies from training their next AI model that's going to be a little bit more powerful than their Bremis model. Don't put a pause on that now, but it probably is worth getting ready to potentially pause them soon.

**SPEAKER_01** *01:16:36*

So more specifically, there could definitely be specific narrow pauses I'd be fine with. So if you say, look, the top four companies just can't do model training runs with more GPUs than they have been before, but they can do other kinds of AI work, that wouldn't scream crazy to me. That's a kind of limited thing, and I'd expect that to do maybe $100 billion damage in terms of the short-term economic impact. The thing I'm a bit more worried about are these much bigger proposals. No AI developer at all could do anything for the next three years. I think that would just be kind of silly compared to more using a scalpel and using more sophisticated measures.

**SPEAKER_01** *01:17:12*

Yeah.

**SPEAKER_00** *01:17:12*

Fair enough. I mean, as a positive eye advocate, it's not like there's a particular policy that I love. I mean, for me, it's very much rock and hard place. And people love to come and bring up the rock, in my analogy. They'll have to be like, you want international coordination? That's impossible. International coordination is impossible. China cooperating with us? That's impossible. And I'm like, okay, you say that's impossible. I can use that same word impossible to talk about safe AI in a 10 year timeframe. To me, that seems impossible. So it doesn't really help the discussion to just point the finger at one thing and be like, that's impossible when all the options are impossible.

**SPEAKER_00** *01:17:41*

So you just have to pick the least impossible option. That's like the nature of the discussion, right?

**SPEAKER_01** *01:17:46*

So you said a few things there. I think that a lot of the people sympathetic to pause AI agree with a lot of what I believe. I think there's a lot of overlap in that, like, we all think that we want regulation. We want to make sure that there's like some kinds of international oversight. um the specific thing that you said about like you know it being impossible so we can't focus on it because other things are impossible too i mean i think that there's lots to do that is very possible um some of this you know congress congressional members are some of them are sympathetic to these things um and also i don't know like if it's impossible i don't want to be focusing on it that's not

**SPEAKER_01** *01:18:19*

exactly an argument for it right now

**SPEAKER_00** *01:18:21*

I mean, the argument would just be that the U.S. can coordinate to think that this is a good policy. But when you also try to rope in China, not to mention Russia and whatever other countries are not super friendly to us and have AI capabilities, once you try to tell all these countries to cooperate, the incentive is too big for one country to be plotting how to break out or to be afraid that the other countries are plotting against it and therefore plotting how to break out. That's the argument of why it's impossible.

**SPEAKER_01** *01:18:49*

I mean, again, that stuff, a lot of that I don't disagree with, and I don't think we need to do a very ham-fisted version of pausing AI in order to get a lot of the benefits to address your issues. I think that we could get through a lot of that.

**SPEAKER_00** *01:19:01*

But if only the US started regulating its own AI nationally, that wouldn't do very much if China's full speed ahead, right?

**SPEAKER_01** *01:19:08*

Wait, so what is your pause AI proposal exactly? Yeah,

**SPEAKER_00** *01:19:13*

my pause AI proposal is have international regulation to the point where everybody who's getting a powerful data center anywhere to train the next most powerful AI model has to have this connection to the centralized pause system. And, you know, to be honest, it's a vague proposal. I mean, I don't see myself as like a competent, competent policy person on this front. I'm just trying to say, hey, how do we not get killed in like the most obvious way, which is like they scale up the iModel, the developer presses enter, it does some task and the task blows up. Like that's how I'm imagining is like the dumbest and still pretty likely way to die.

**SPEAKER_01** *01:19:48*

So what you've described sounded like one kind of specific strategy that you could go with. I could imagine another 100 equally sensible proposals. To me, that would sound fine. My guess is that any one of them has an unlikely chance of being the absolute best proposal. So I'm kind of saying that my guess is that this one is not the top one.

**SPEAKER_00** *01:20:08*

Yeah, but anytime you name a proposal that's in the same ballpark as my proposal, doesn't it require international cooperation? You can't just be like, oh, well, the US is doing it with its data centers. That's not going to do the job.

**SPEAKER_01** *01:20:18*

So, okay, so this brings up other issues. We were talking about, like, should we pause AI? Now we're talking about, should we try to aim for international cooperation, I think?

**SPEAKER_00** *01:20:25*

Wait, but isn't it kind of the same question? Because I don't think anybody's saying, this one country should pause its AI. Like, that'll be a big help. I don't think anybody's saying that.

**SPEAKER_01** *01:20:34*

For one thing, there definitely are. I think that some of the less wrong crowd, I think, would say we should just pause.

**SPEAKER_00** *01:20:40*

Maybe they're saying it from the perspective of leading from the front. So they're saying, like, this is one strategic way to get an international pause is we start doing it and we tell China, you better follow us in the next year or we're going to reverse and all hell is going to break loose. That is one way to do a first move when you're going for cooperation.

**SPEAKER_01** *01:20:56*

Okay, so now we've kind of shifted the discussion from the concrete issues to what are a few people and less wrong thinking.

**SPEAKER_00** *01:21:02*

I just don't understand why you're bringing up this idea of somebody making a proposal to just pause AI in one country. I think everybody who makes that proposal knows that it's part of a larger international plan. So what are we talking about here?

**SPEAKER_01** *01:21:13*

This is a good question, and it's hard to frame the debate given that. All that said, I would say just some quick things. One, I think that I'm probably more sympathetic to just pausing the US's efforts, or mostly slowing them down. Because I think there are reasons to say that while an international agreement would be great, and while we also would like to strive for that, It is also the case that slowing down the US probably makes things safer in general. And this is slowing down the US for the scariest parts of the US, not all of the US.

**SPEAKER_00** *01:21:42*

What if we slow down the US for six months and now China's latest model is ahead of the US's latest model? What do you do at that point?

**SPEAKER_01** *01:21:48*

So I think you're correct to point out that there is a tension here, that if the US does slow down, that doesn't totally solve the issue because other countries will be able to pick up from that. But I don't think that completely means that there's no value in doing it. I think that us slowing down more will take way fresher from China. China has shown that they're able to copy our advances very quickly.

**SPEAKER_00** *01:22:11*

So even the argument you're making now is from this holistic perspective of, hey, if I were dictator of the world, I would order the international community to coordinate on a pause. So you're tactically saying that the US should pause as one way to facilitate this.

**SPEAKER_01** *01:22:24*

And one aspect is that, sorry, figuring out what to do about AI policy is complex. Many proposals, many questions here. I think for the specific question of like, is it reasonable for, if we only have access to what the US does, would we decide to slow some of this down? I think I'm more sympathetic to, I'd say like, yes, I think that's, some of that is pretty reasonable. I'd only want to slow down, hopefully the scary stuff, not like the much boring stuff. more boring stuff. But I think that for that very specific point in this gigantic topic, I'd agree on that side.

**SPEAKER_00** *01:22:59*

Okay. So yeah, that's roughly, I think, what we have to say on the policy side. Now, one point that you bring up in your writing, which I agree with, is that people focus a lot on the details of LLMs when they talk about safety, which are details that you and I think are kind of transient, like they represent this kind of intermediate state on the way to developing more and more powerful AIs and you made an analogy it's kind of like transistors like when transistors were just coming out imagine trying to make a policy about how to regulate computers that was based on the details of 1960 transistors like oh you better not let them run too hot or like we we can do things where we make them run

**SPEAKER_00** *01:23:34*

too hot and then they'll stop working and it's just modern transistors just don't behave the same way so maybe expand on that of how regulation is too like LLM

**SPEAKER_01** *01:23:43*

specific yeah so in that case I was actually thinking a bit less about regulation and more about the specific safety work that's being done now. So right now, there is a pretty significant cluster of researchers who are trying to make sure that AI is safe by technical methods. So it's like technical AI safety. So they're trying to use software engineering in order to figure out what they could best do. And I think that's a challenge. I think that a lot of them have recognized it as a challenge. But one of the big problems is that it's very hard to know how much all of this work is going to generalize. Because there's a streetlight effect. This is something that other people have talked about, too.

**SPEAKER_01** *01:24:21*

John Wentworth is one person who's particularly angry about this on LessWrong. But there is a big challenge that a lot of the most obvious things that we could study about LLM safety today might not be what we need in order to actually make sure that AI is safe tomorrow, right?

**SPEAKER_00** *01:24:37*

Yeah, I think the distinction you're making about like, oh, we made a little progress in interpretability of this particular LLM. Like, look, look, we found out how it added these two numbers. It represented the numbers like this. And then it used this linear algebra to simulate addition. Like they come out with these little insights about like figuring out little pieces of what the LLM did. And then it gets to a distinction that I've made before between AI engineering on one side. And then on the other side, you have what I call intellidynamics, which is the end game. It's the study of what super intelligences do or just what sufficiently smart intelligences do.

**SPEAKER_00** *01:25:10*

That's very different from the study of how a particular current implementation of intelligence is working.

**SPEAKER_01** *01:25:17*

Yeah, I think this is an active debate, an active question. Different proposals are going to claim that they're able to generalize to different extents for things in the future.

**SPEAKER_00** *01:25:27*

Would you agree that mechanistic interpretability seems like it's in a regime where the generalization is just pretty low compared to what's needed?

**SPEAKER_01** *01:25:36*

So some of this is an empirical question. So one big question here is when are we going to have the AI scariness that we're worried about? If we have serious AI scariness next year, it's probably going to happen from something like the current paradigm. So understanding the current paradigm in detail is probably going to help us with it. However, if the AI scariness happens in 20 years, then there's probably going to be a few revolutions by then.

**SPEAKER_00** *01:25:58*

Yeah, well, you know, if the AI scariness does happen next year, that just means that we didn't even need the full level of scariness. Because for me, the full level of scariness is when you become a super intelligent optimizer. So when you can just get outcomes in our universe way better than humans can, you're a true super intelligent. It sounds like LLMs can do a lot of chaos even without being in this really obvious way super intelligent goal optimizer regime. It seems like, well, they could just cause chaos because they could just be good enough to, like, hack computers and, like, make some people way more powerful and, like, destroy our sense-making apparatus,

**SPEAKER_00** *01:26:29*

right? So now there's, like, so many deepfakes everywhere, you have no idea who you're talking to. So it's kind of funny. It seems like there's, like, ways to fail that are, like, so undignified that you don't even need a full superintelligence to fail that way.

**SPEAKER_01** *01:26:41*

Um... So... Basically, I think that there are many risk cases or error analyses. There are many different profiles of situations that will be disastrous that you could come up with. The main one that a lot of the AI safety community is focused on is there is one superintelligence that takes over from everyone. even its own owners. And yeah, basically most of it is going to be in this one, maybe a few. And this is like one kind of narrow, discrete event that happens. This is very different from others. So the one that you described is different. There's also like maybe humans will use AIs that are aligned with those humans, but that humans will want to do evil things with it.

**SPEAKER_01** *01:27:23*

with them. Another one is that maybe the AIs will hurt epistemics and coordination abilities. All of these I see is pretty different from each other. And I think all of them are pretty uncertain. You could say, hey, there's a lot of shit that's going to be weird. We don't know how it's going to go. So these are important risks to consider. But I think that I'd probably put the probabilities of these different things as being serious risks, very different from one another.

**SPEAKER_00** *01:27:49*

Yeah, yeah. Okay. But to your earlier point, just to recap, you're saying, well, maybe the mechanistic interpretability we're doing on LLMs will be helpful if LLMs just become their own big threat without changing their behavior or their characteristics too much from today. And then, of course, it still leaves the problem that it's not like today's mechanistic interpretability is that far along. Most researchers, I've heard it claimed otherwise by people who seem extremely dumb making this claim. I've heard it claimed otherwise, but it seems like most of the mechanistic interpretability researchers will volunteer that they're a long way away from actually interpreting like a full LLM

**SPEAKER_00** *01:28:21*

output and where it all came from.

**SPEAKER_01** *01:28:25*

Yeah, there's a lot to that. So I think you're right that basically the case for mechanistic interpretability focuses on some very specific risk scenarios and others, right? It's very useful if you're worried about an AI taking over. It's not so useful if you're worried about a human using an AI to do bad things.

**SPEAKER_00** *01:28:43*

Yeah, that's also true. That's another point, right? But I was just saying, even mechanistic interpretability doesn't even work that well today, and it seems like it's many years away from working well.

**SPEAKER_01** *01:28:50*

And yeah, so that's another point. There's a lot to this. I think that right now, a lot of the current AI safety efforts are not... It is tough. It's a new field. It's expensive. But yeah, they're not going as amazingly as we could have hoped. All that said, I don't think it's quite as simple as it's totally useless. I think that even with a limited amount of information, that could still wind up being very valuable to oversee and control a system. So for example, if I had someone working for me that I didn't totally trust, And I was able to see into their brain a little bit, but not like exactly. I didn't totally understand how their brain worked. I could still imagine that being pretty useful to me.

**SPEAKER_00** *01:29:31*

Yeah, of course. But the value is limited enough. I mean, it's like saying like, if my five year old had a little bit of visibility to my brain, it's like it'd be so easy for me to just like still trick him.

**SPEAKER_01** *01:29:42*

I mean, yeah, at that point, you just get into, like, how much visibility is it? How much help do you expect this to be? Right. And some of that is in the lyrics of, like, what the research is like right now. I think it's not been going amazingly, but I think there's been some progress. Yeah, I would say control is one thing that's probably been getting more attention recently. So Redwood Research has been doing a whole lot on the control agenda, which is a bit different from this. And I think people are more enthusiastic about. Yeah.

**SPEAKER_00** *01:30:09*

Yep, yep, yep. All right, let's get into some miscellaneous topics from your posts. A bit of a palate cleanser, really, just like a random, lighthearted topic that you've posted about. Say, you've posted about status quo bias. I'll read a selection here. You wrote, imagine you have a popular public community center where people can work quietly, use free computers and internet, and host local events. Then someone comes along and recommends, you know what would be really great? What if we remove 60% of the seating and replace it with books that basically no one will ever read? Sounds pretty wacky, but for some reason the public libraries I go to seem to devote most floor space to bookshelves.

**SPEAKER_00** *01:30:44*

So I totally agree. I think we gotta cut our losses here with this idea of libraries with stacks of books. What do you think?

**SPEAKER_01** *01:30:51*

Yeah. I mean, I think the status quo bias is huge, like from the standpoint of a lot of rational reasoners looking at the world from a new lens. They would come to the consensus that a whole lot of the way that we do a lot of things is kind of just antiquated. But yeah, it's just going to take a lot of people don't see it. A lot of people will argue against it when you start trying to bring that into conversation. So it's tough.

**SPEAKER_00** *01:31:12*

Yeah. I've written about status quo bias myself. The thing about status quo bias is compared to all the other biases where you can just learn how to label them. The only way to label somebody suffering from status quo bias is for you yourself to be a visionary. So the only reason that you, Ozzy, realizes that libraries are suffering from status quo bias is because you're the visionary who can see that what a library really is, is a community center. And what it really should be is like more space to hang out and socialize and, you know, maybe have private quiet areas to make phone calls. And like all of these things are in the true ideal nature of a library.

**SPEAKER_00** *01:31:46*

And then the books are screwing it up. But you can't just point to a library and say status quo bias unless you can first have that vision.

**SPEAKER_01** *01:31:52*

Yeah, I'd agree that there's a kind of analysis that you need to do in order to understand that this historic thing is there for reasons that no longer are optimal. This kind of cost-benefit analysis is something that arguably we could have LLMs do for us in the future. So it might be very possible that a few years from now, we'll be able to flag all the cases like this, and then quickly, hopefully move to a better world because of it.

**SPEAKER_00** *01:32:17*

Right. I mean, when you're doing super intelligent goal optimization, you're not going to suffer from status quo bias. Status quo bias actually is pretty unique to the human brain. I mean, it is a computational saving to just assume that the way you process something like your mental conception of a library is going to remain stable. But I think that pretty quickly when you get super intelligent and you look at a library, you pretty naturally as a super intelligent brain see it in terms of its component parts and aren't attached to this abstraction of like, oh, it's a library. So therefore it's had books like traditional libraries. I think that's going to fall away pretty quickly.

**SPEAKER_01** *01:32:49*

Yeah, I would flag that there is, I think, a Burkean conservatism. So there is definitely lines of researchers who would say that things that have been done and seem to work well, that gives them some credence that it's not totally a mistake outside of what you'd expect from a cost-effectiveness analysis or something like that. But generally, when you do a cost-effectiveness analysis of many types, it won't bring in status quo bias into it all that much, right? So there are a lot of kinds of analyses you could do that will remove the biases that you're concerned about. to help us make the corresponding decisions. We don't need a super advanced AI for a lot of this.

**SPEAKER_01** *01:33:22*

I think a lot of this could be done with contemporary AI as in pretty basic types of analysis.

**SPEAKER_00** *01:33:28*

Yep. All right. Another classic Aussie post here. You're talking about the ideal coffee mix. So Aussie writes, I had the idea to drink decaf coffee with caffeine powder. That way you decouple coffee from caffeine and you can be very precise with your caffeine dose. Claude says that this is a bad idea, though, because apparently caffeine powders can be dangerous. It apparently is difficult to get exact or consistent doses from powders. Pills or tablets still works. Seems like one option. This is all probably overthinking it, but it might be worth a bit more thought. I kind of appreciate that it seems very counterintuitive at first, but very sensible in some reflection,

**SPEAKER_00** *01:34:01*

and I suspect controversial. Yeah, so when I read that, I was like, wow, this guy is on a higher level than me because I drink coffee pretty regularly, and I've never thought of purposely separating out the decaf and the caffeine.

**SPEAKER_01** *01:34:15*

I mean, yeah, I basically apply some of these kinds of analysis to a lot of things and try to find things like this in part to flag them. I would flag, though, that I think it kind of highlights that I'm excited about what AI systems that help us reason would wind up concluding on. Maybe it'll be the case that people who take their advice will live bizarre lifestyles in five years that go against all of our common conventions and will look insane to us. But actually, when you start doing the math, it actually comes out to be pretty sensible.

**SPEAKER_00** *01:34:45*

So this does bring me to a related question though. Do you consider yourself an Aspie?

**SPEAKER_01** *01:34:51*

I don't think so. I think that like, sorry, some of that is like a specific scientific diagnosis that I don't think I've done. Yeah, my impression that I wouldn't classify in that specific thing. That said, I mean, I'm very close to a lot of people in that. Sorry, a lot of people in this community are very high in this. And I think the traits might be kind of similar of things that we care about. I'm not sure.

**SPEAKER_00** *01:35:12*

I generally diagnose myself as an Aspie. You know, I haven't seen a medical provider for it. I just haven't seen the need to do that. But just reflecting back on my own life and how my brain works seems like I'm pretty clearly an Asperger's type myself. And then talking to you, you know, I do get the same impression, but obviously, you know, you're online better than I do.

**SPEAKER_01** *01:35:32*

Yeah, I'm not sure how much more to make of it. I would say, I think that there's another thing called highly sensitive individuals, which are kind of like a different cluster of people who just focus a lot on the small details, so-called. So I think that might be, that's like a much bigger percentage of the population.

**SPEAKER_00** *01:35:48*

So you're detail-oriented. You have the knack for like computer programming and like mathematical analysis. You think about deconstructing things logically based on their component parts, but in your mind, you're still like very neurotypical.

**SPEAKER_01** *01:36:02*

That's one way to phrase it. There's also a difference between what your genetics are and what you were born as and what you kind of decided after a lot of thinking. I'd like to think that hopefully someone could be the kind of person that uses cost-benefit analysis to realize that they should do a lot of cost-benefit analysis and winds up concluding that the correct way to be a person, at least maybe in one type of setup, is to kind of be very detail-oriented and very focused on these things. I'm not sure how much of it actually comes from one's genetic personality or anything.

**SPEAKER_00** *01:36:32*

Yeah, fair enough. And the other thing, I don't even know the statistical association, but I associate Aspies with being more introverted. And would you say that describes you?

**SPEAKER_01** *01:36:42*

So here's one way of looking at it. I would be kind of curious sometimes about what's expected value of me interacting with people. So I've done different analyses of that. And I think often the analyses are not as great as I want. I think people in this same age, you could listen to podcasts at 2 or 3x speed. You could watch other stuff very quickly. Yeah, I think people talking to other people is often pretty overrated.

**SPEAKER_00** *01:37:07*

But I think the fact that you're saying that I think to me indicates that you're an introvert because I think that if you were an extrovert, it would be like a terminal value where it's like, what's the point of talking to people? Because fundamental to your mental ontology, you're getting value. I think that's what life would be like if you were an extrovert.

**SPEAKER_01** *01:37:25*

Yeah. Yeah, it's complicated. I know that extroverts get more energy from talking to people. I definitely do enjoy talking to people to get some amount of energy. I do it to release. That's why I'm sometimes confused about what I should say to those people. Right, right, right.

**SPEAKER_00** *01:37:42*

Okay. All right. Well, that's enough on that topic. Let's talk about another topic that you bring up pretty regularly. Billionaires in EA, because I think you make a very excellent point. So you focus on Dustin Moskovitz, who's the most prominent billionaire EA. I guess runner up, though, would also be Jan Tallinn, right? Those are kind of like the top two.

**SPEAKER_02** *01:38:01*

Yep.

**SPEAKER_00** *01:38:03*

And, you know, for the listeners, so Dustin Moskovitz was the co-founder of Facebook. He was Mark Zuckerberg's roommate. He made tens of billions from his Facebook stock. He also founded a successful company called Asana, which also reached a valuation of billions. Not sure what it's technically worth today, but clearly an impressive founder in his own right and very enlightened on effective altruism and philanthropy. He runs open philanthropy, right? Yeah.

**SPEAKER_01** *01:38:28*

So Dustin Moskovitz runs Good Ventures, which funds open philanthropy.

**SPEAKER_00** *01:38:32*

Got it, got it. Wow. So that's even higher level in the org chart here than open philanthropy. And okay, tell me more about that.

**SPEAKER_01** *01:38:37*

And to be specific, Dustin Moskovitz runs it with his wife, Kiri Tuna. I don't know. I think she spends a lot more time with it than he does, in part because he's been busy with Asana. Right. I'm not sure what to focus on. I would say that I think EA has been very lucky to have these two people basically start funding.

**SPEAKER_00** *01:38:54*

the space and jan tollen was the co-founder of skype or technically the first engineer and he made millions from the sale of skype which was uh eventually sold and resold for billions um i don't think he got quite that big of an exit but then he also was very very early to crypto so i don't have the exact number but it's very plausible that his winnings from that could be a billion plus yeah um

**SPEAKER_01** *01:39:19*

Yeah, I don't know exactly what either of the net worths are. But like, yeah, I think Dustin Moskovitz, you're talking probably more like 20 to 30 billion. Jan, maybe, yeah, probably somewhere between 500 million and like 3 billion or something like that.

**SPEAKER_00** *01:39:33*

Exactly. So we're definitely talking hundreds of millions. And also he was the first major investor in Anthropic. So if you just look at on paper, his stake in Anthropic today, that's at least single digit billions, could very easily be double digit billions at this point. So I don't think the guy is going to go hungry is what I'm saying. But also so he has, you know, the Future of Life Institute, I think is his main thing. But he funds a lot of other rationalists and effective altruists and futurist causes. And I've actually met him a few times and he's definitely a good guy. I'm a big fan of both of these people, because as you point out, compared to their billionaire peers,

**SPEAKER_00** *01:40:11*

they're really head and shoulders above. Right. They're kind of like the only people who are really like in the game.

**SPEAKER_01** *01:40:18*

So I'd say definitely in this game, right? These are some of the only people who have tried to actively focus on topics that effective altruists care about. There are definitely people like Bill Gates who would give a lot of money to charity, but to other charities typically. But the vast majority of billionaires just give nothing to anyone.

**SPEAKER_00** *01:40:34*

I think Bill Gates definitely gets honorable mention because his institute, the Gates Foundation, they really were in the same track as Effective Ultras. They're like, look, we have all this money. We want to spend it to do good. And they didn't have like the full EA framework around it, but they had their own version of the framework. And that deserves a lot of respect for even getting that far.

**SPEAKER_01** *01:40:54*

Yeah. Yeah. There's a lot of questions about how to deal with these billionaires who have given a whole lot of their assets to good causes. I think they deserve a lot of respect, but at the same time, of course, not perfect people. And I think there are a lot of great people who just don't have the money to donate. At the same time, I think one main interest is why aren't so many of these other people donating? There are 2,700 other billionaires. Most of them are giving very small amounts of their wealth, maybe under 5%.

**SPEAKER_00** *01:41:27*

It's insane. As you point out in a recent post, as you point out, the vast majority of EA funding comes from a subset of Dustin Moskovitz's net worth, which great for Dustin Moskovitz, but where the hell is everybody else? This is so pathetic for our species.

**SPEAKER_01** *01:41:42*

Yeah, I think it's pretty bad. I think the first bad thing is just that a lot of people just don't donate to anywhere, right? Like the average donation rates are often less than 5% in the U.S. And the U.S. is more than other countries and arguably has been going down in the last 20 years in terms of average rate. um but yeah i think it looks it looks pretty bad like people just aren't donating much and when they are donating it's often not to the best places um so and you

**SPEAKER_00** *01:42:05*

also point out even from a purely selfish perspective you could spend 50 billion if you're somebody like a mike bloomberg right is it seems like a nice guy certainly an old guy he's like 80s or something right he's spending 50 billion dollars he's got the 50 billion dollars if he spent it on ai guidance or life extension that could wind up being very valuable just from a selfish perspective

**SPEAKER_01** *01:42:24*

Yeah, I imagine that a lot of billionaires probably should not be super happy with the current political climate. Like this just seems like something that I would not want if I were almost anyone in the US. So it is kind of strange that they've just spent so little effort or time trying to make sure that the US is more stable or that the global world is more stable and good.

**SPEAKER_00** *01:42:43*

If we actually try to ask ourselves, look, okay, okay, that's our perspective, but let's try to walk in their shoes, right? What is their perspective? But you've written, from what I can tell, the main benefit many of these people get from most of their wealth is to be on the top of the Forbes list. Is that really the best that we can empathize with them? Like, is there some other missing piece here of what they're trying to do?

**SPEAKER_01** *01:43:01*

So, yeah. So ultimately, there is this big question, which is like they have many billions. They're spending very little of it, both on poverty, both on charity and on themselves. They're not spending on themselves either. What's going to probably happen is that they're going to pass down the vast majority of it to their kids who are going to be rich people for a while and pass down most of it to their kids. Right. so this money is just not getting spent so there's a big question like why is not the money not spent um a few reasons that come to mind one is like often the people who are in positions of power are people who only care about being in positions of

**SPEAKER_01** *01:43:30*

power and nothing else they just like love power for its own sake so in this case we basically have wealth hoarders who are there because they just hoard wealth right and it's really hard to expect someone who was in the crazy position to have all this wealth because they were so good at hoarding it to then suddenly stop and change their mind These people have some weird compulsion, some weird psychology that puts them in that position. There's also a different way of looking at it, which is look in the specific social circles that these people are in. It seems to be more of a cool thing to do. Maybe people are going to value you a bit higher if your net worth is $80 billion

**SPEAKER_01** *01:44:02*

instead of only $60 billion. For these specific social scenes, you could try to empathize with them and say, hey, these people probably have a lot of hurt in their lives. All people have hurt in their lives. So they're probably not the most mentally stable or super happy people. They may, you know, cry at night over the idea of potential loss. That's something that may just kind of irrationally freaking them out. So they just decide not to do anything kind of useful with their money. Yeah, there are definitely ways to say like, hey, these aren't. These are people we're dealing with, not monsters. Right, right, right.

**SPEAKER_00** *01:44:34*

So, you know, we are just speculating, right? Like, we don't know for sure what's going on inside the heads of the Forbes top 100. And I think you pointed out, Duskin Motzkowicz is actually only number 110. So I don't think we've got anybody in the Forbes top 100 who's seriously donating to effective altruist causes. And you've just speculated. We don't know for sure. So if any billionaire is listening to the show and wants to come and tell us their side of the story of, like, what they think they're doing with their money, you guys are all invited. Anybody on the, if your net worth is a billion plus, you're automatically invited on Doom Debates to come and tell us what's going on.

**SPEAKER_01** *01:45:07*

Yeah, I'd be curious. I think my quick guess is that what a lot of these people think is not super surprising. Like the world has had a long history of lots of rich people throughout the ages not spending money. So, and they're not incredibly abnormal people in other ways. We kind of, like people are people. At the same time, I think it's very useful to learn more about them and to like maybe figure out how to continue to engage with this topic and try to encourage some of them to do better things.

**SPEAKER_00** *01:45:33*

Now, you've also written an optimistic spin, so I'll read what you wrote. Ironically, this is one reason I continue to be hopeful about the future of the world. If AI safety required $100 billion to go well, there are multiple individuals who could drop that money within a year, if it seemed obvious enough. It's weird that it's taking them so long to do anything, and I think this should be shameful in many dimensions. stupidity as well as selfishness, but it just takes a few to do big things. If AI and the stock market continue to do well, the rich will get richer and in theory should have much more disposable income, which could be positive if they ever decide to spend it.

**SPEAKER_00** *01:46:05*

In fairness, one catch is that some of these people have their wealth tied up in vehicles that give them control, and they could only get it this way, and others have wealth tied up in non-liquid assets, but I think this is only partially an excuse. Yeah, I agree. It's only partially an excuse. I mean, Elon Musk could buy Twitter for God's sake.

**SPEAKER_01** *01:46:22*

Yeah. I think like one way of looking at it is it may be like $10 trillion of assets that people seem to not know what to do with that are basically sitting in the stock market for the next generation to give to the next generation. The question is, like, why? What do we need to convince these people? Arguably, if we're able to get AI that's able... I think it might be very fair that these people just have very little education in some of these topics, little understanding of these topics. And maybe some of that, like, you know, there's probably a fair bit of healthy skepticism about anything that we would put forward as a good intervention for them. That said,

**SPEAKER_01** *01:46:55*

if we're able to have AIs that are both able to better reason about these things and better able to like put forward specific proposals for them to fund and hypothetically help convince them in the areas where that would be an honest and genuine thing to do. I think hypothetically, yeah, there's a lot of money there that could be moved very quickly if there are kind of clear wins for it. I'd also flag that all the money that we're talking about in the AI safety space probably represents less than $3 billion or something, especially from the non-government actors so far. And then maybe we're talking about $10 billion that's semi-pledged for AI safety right now.

**SPEAKER_01** *01:47:34*

Among philanthropists, that's nothing in the scheme of things like one more billionaire. You know, Elon Musk may be at 350 billion. Lots of people with at least 100 billion or at least 50. Almost any of them could dramatically change the specific equation. And of course, it could have changed lots of other philanthropic efforts that are pretty valuable. So I don't know why this is not being done. But yeah.

**SPEAKER_00** *01:47:55*

Yeah, and if anybody wants to give me 50 or even just 10 million to promote doom debates, you can just email me. My email's on the site. Let's hit on what my recent guest was talking about. So my recent guest was David Duvino, and he's the co-author of a paper called Gradual Disempowerment, where he says, hey, AI is not going to just rapidly be super intelligent and disempower everybody in a day and do it through necessarily like... nanotechnology or crazy sci-fi it might just slowly choke off the economy as we willingly hand power to firms that are more and more composed out of ai and then humans are just here in the corner having nothing to contribute and slowly like

**SPEAKER_00** *01:48:31*

losing our land not really passing our wealth to the next generation successfully that's like the flavor of gradual disempowerment do you see that as a mainline scenario of how the future is going to go

**SPEAKER_01** *01:48:42*

I think that, like a lot of things, it's a possibility. AI in general creates a lot of uncertainty. A lot of change will happen. So it's hard to know for sure. That said, I think that there are a lot of reasons to be skeptical of this type of outcome. And I think that there are definitely a lot of ways that things would go where the world is gradually empowered. Right. So some thought experiments. One that I was doing is you may say, hey, it's very easy for someone with a lot of intelligence to control someone without much intelligence, even if that person has a lot more power than them. And I'd flag the babies of rich people. So rich people have generally been very good at keeping their power despite being

**SPEAKER_01** *01:49:18*

very dumb a lot of the time. There's just a lot of rich people who are very dumb but still maintain power. In this specific world, we're very good at keeping power rich.

**SPEAKER_00** *01:49:27*

One thing you can do to maintain power is just not spend your money, right? Because society just lets you keep it and pay you interest. So as long as you don't proactively waste it, you can keep it to the next generation.

**SPEAKER_01** *01:49:36*

And these communities typically have defenses against people trying to aggressively come at them with reasons to give up their money. Sometimes for not the best results, but sometimes very reasonably so. So it is very possible to be a very dumb, rich person today and still be very well kept away from those smart intellectuals who are trying to get your money.

**SPEAKER_00** *01:49:58*

I think a lot of people agree that if you can get AIs to follow laws and respect property, that could be a big help because we could just be these rich people who are dumb, who are weak, who have nothing to contribute, and yet that the AIs are still paying dividends to. But I think the problem with gradual disempowerment is even if we have a situation like that, it still seems like there's a lot of forces that are aligned on still getting us crammed in smaller and smaller locations. So even if we think like, oh yeah, the economy works for us, But the AI is still going to be tending to like chip away at our resources for various reasons. I mean, I think it's an open problem,

**SPEAKER_00** *01:50:33*

like how robust we can build our little niche of like, you know, owning things without contributing any value. But it seems precarious.

**SPEAKER_01** *01:50:41*

Again, so I think some of this comes to like the concrete cases of how this happens and what will go wrong and can we generalize those. One example that I've heard is we could kind of equate this to hyper capitalism, that we know that capitalism creates companies which are kind of negative expected value for the world. And when those companies try to optimize, it's detrimental to humanity. So if we were to try to imagine those companies optimizing a whole lot more, we could expect that to be a lot more detrimental to humanity. And I think that that could be a fair justification if you think that the companies are the only thing that are going to improve.

**SPEAKER_01** *01:51:11*

But if you think that our ability to regulate them and oversee them will also improve, then we might be able to make sure that the incentives are aligned so that they don't do anything that would create negative externalities, which is a lot of where I see a lot of this damage coming from.

**SPEAKER_00** *01:51:26*

So you're saying that the toy model is like, imagine a factory farm that likes to pollute the water nearby. And if you think that a super intelligent factory farm would get away with more pollution, then that's a bad sign for humanity.

**SPEAKER_01** *01:51:40*

But I'm saying that, like, yeah, we should be able to use AIs that are very controllable to, like, just watch the amount of pollution. And in this case, it's a factory of harm, so that's something I don't want to exist for other reasons.

**SPEAKER_00** *01:51:50*

Yeah, yeah, that's already its own problem.

**SPEAKER_01** *01:51:52*

Just a regular factory, not a factory of harm. A regular factory creates pollution. Yeah, I'm saying that, like, we'll be able to use pretty dumb and controllable AIs in order to just oversee the system and to, like, warn us if anything, impending problems are happening in advance. Right. And then to, like, make sure the factory has good incentives. Right.

**SPEAKER_00** *01:52:06*

It sounds like this is like a key research direction for people who aren't worried about like the Eliezer Yudkowsky style foom. I am worried about that. But for people who are only worried about like gradual disempowerment, like humans getting pushed out, maybe there is research in terms of like, how do we just make like really robust controllability where like, even if the humans have nothing to contribute, like the AIs definitely don't get ideas on how they can like repurpose things. the retirement community of humans to like make their companies have more profit to then pay the other AIs because there's like a whole hierarchy of like AIs owning AIs which technically reports back up to the humans but the AIs also keep starting

**SPEAKER_00** *01:52:38*

other companies so it gets tricky so anyway like somebody who could manage that kind of mess like maybe that's like a good research area

**SPEAKER_01** *01:52:44*

Yeah, I think that some of this comes back to an epistemic agenda, which is to say if we could use AI as to tell us what's good and what's bad all the time with very high reliability, that gives us a very powerful tool in the arsenal, right? So that's one route to make sure that we become more empowered and not less over time. And then there are other ways that we could use that or just directly help coordination using AI, governance using AI, in order to very much set ourselves on a very positive trajectory instead of a negative one. It'll also be, of course, useful for monitoring all the AI companies and all of that stuff as well.

**SPEAKER_00** *01:53:18*

Now, when you talk about your PDoom being 30%, what's most of the 30% going to? What kind of scenario?

**SPEAKER_01** *01:53:27*

I mean, some of this does get into the specifics of how we expect failures to happen in AI takeover. So the main thing that I'm worried about, I'm not that worried about humans destroying the world because there just aren't that many humans who actually want to destroy the world and stuff like that. um but this is like one set of questioning i'm not that worried about gradual disempowerment because i think that we have a lot of tools in the toolkit to become more empowered the main thing i could imagine going wrong is like one ai really takes over the whole world from us and i think that this is a pretty specific scenario specific things would need to happen for it um and i find a lot of that

**SPEAKER_01** *01:54:01*

chain a bit unlikely gotcha

**SPEAKER_00** *01:54:05*

All right. So bring it at home here. Let's just do one last little quick hit here. You've pointed out in your Facebook posts that big audience live talks suck because it's like so many people crammed into a room, one guy talking at everybody, and you can't really like fast forward or anything. So you're not really optimizing on getting information. You're not really optimizing on social interaction. So therefore they suck, right?

**SPEAKER_01** *01:54:31*

So I think that they're typically very overrated, right? I'd say that this is like an example of status quo bias. Arguably, there are still reasons why they make sense for some people on some occasions. But I think a lot of the ones I've seen don't seem to be justified compared to like, for example, putting out a video or a Google Doc and having people gravitate to that.

**SPEAKER_00** *01:54:50*

Yeah, I definitely agree. And I think college and universities are like the worst offender. Like the idea that you would show up to class today to listen to a lecture that you can't pause and it's performed by like some random professor on a freaking blackboard. Unless the professor has won an award for being in like the top 1% of lectures. What the hell are they doing competing with YouTube? It's insane.

**SPEAKER_01** *01:55:09*

And even if they are one of the best 1% lecturers, then they should be making awesome videos that many, many people in the world can watch.

**SPEAKER_00** *01:55:14*

Right, exactly, right?

**SPEAKER_01** *01:55:15*

Yeah, what are they doing? Yeah.

**SPEAKER_00** *01:55:17*

Right. I don't even try to do Doom Debates live, for God's sake. It helps when you can produce it and edit it.

**SPEAKER_01** *01:55:23*

Arguably, some people have weird psychologies where, for whatever reason, they could only pay attention to someone when their person is talking to them. But I think other than things like that, it seems very questionable. Yeah.

**SPEAKER_00** *01:55:35*

Right. So let's use the segue to talk about how great Light Haven is, which is the campus in Berkeley owned by a light cone infrastructure, which is the same organization that maintains less wrong. So Lighthaven is this amazing space that has like all these nooks where like a few small groups can gather and it does have like mini lecture rooms, but we're talking about like much smaller, more intimate types of lectures. So we both agree that Lighthaven is like one of the greatest spaces, conference spaces in the world, right?

**SPEAKER_01** *01:56:05*

Yeah, I would say I think not too many conferences try that hard to optimize for this type of conference situation. They have, and I think they've done a good job at it.

**SPEAKER_00** *01:56:13*

Exactly right. There's very little competition in terms of people who actually try. Instead of just going through the motions like, well, if it's a conference, this is what people expect a conference to look at. Whereas Lighthaven is like, how do we actually make the conference the most substantive and give the people there the most enrichment? Okay, so I'm saying all this stuff because this is just an unsponsored, unofficial advertisement that I think you and I both want to make to people listening to Doom Debates that there's this thing called Less Online. Go to less.online to learn about it. You and I are both going to be there on May 30th and May 31st and June 1st of this year.

**SPEAKER_00** *01:56:46*

We've both been there last year. We're both really happy with it, and we just want to get the word out.

**SPEAKER_01** *01:56:51*

To be more specific, I wasn't there last year. I'll probably go this year. I went to the forecasting one, which was right after by a Manifold, so Manifest. Right, right, right.

**SPEAKER_00** *01:57:01*

Yeah, exactly. So it's the same venue as actually doing a second conference Manifest, which if you go to less.online, you'll see information about Manifest too. You and I have both been to Manifest in previous years, and that's where I remember seeing you. But it's all very similar. If you guys go check out Manifest and you like that, then I encourage you to go there because both Manifest and Less Online are are really, really good. Just if you want to hang out with me, I'm currently only planning to go to less.online because that's already three days.

**SPEAKER_01** *01:57:24*

Yeah, that makes sense. I'll probably be at Manifest, probably at Less Online, but not as sure. But in general, I do recommend it for people that are interested in this area.

**SPEAKER_00** *01:57:34*

Okay, so besides that, I just wanted to bring up that Aussies Institute, Query, the Quantified Uncertainty Research Institute, is accepting donations for 2025, 2026. I think you're targeting about a 200k budget to fund all your different software projects and your new research, is that right?

**SPEAKER_01** *01:57:52*

Yeah, that's broadly accurate.

**SPEAKER_00** *01:57:55*

Nice. And how can people donate?

**SPEAKER_01** *01:57:57*

Yeah, basically, the first step is probably just contact us. If you go to the career website, that's quantifiedincertainty.org. You'll find information about the organization, go to about. Yeah, send us a message. First step might be happy to just like, you know, just chatting or something like that, trying to understand your expectations and like what you'd like to see. But you could also just donate directly. We have donation information on the website as well.

**SPEAKER_00** *01:58:21*

Nice. And what if people want to follow you and get more of your content on a regular basis?

**SPEAKER_01** *01:58:25*

So yeah, great question. So I post a lot on, we have a newsletter on the website. You could use that. If you're on the EA forum or less wrong, I do post a fair bit there. Also, you could follow me on Facebook where I do a fair bit of like medium to long, sorry, somewhat like articles about like 500 to a thousand words or so.

**SPEAKER_00** *01:58:46*

Sweet. All right. Yeah. So I'm glad that we were able to make this Doom Debates happen because like I was saying before, I think you're kind of an underrated voice. I've known you for a while. I think that your ideas are high quality. You're making all these contributions to the discourse. So I hope more people enjoyed this conversation and give you a follow.

**SPEAKER_01** *01:59:03*

Yeah. Thanks so much. And I'm happy to be here.

Source: https://lironshapira.substack.com/p/ai-gives-humans-more-control-ozzie#transcript
