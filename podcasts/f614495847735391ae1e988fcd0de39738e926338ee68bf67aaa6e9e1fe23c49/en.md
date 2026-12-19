# Ask Us Anything 2026: Coping with AI Risk

Source: https://www.youtube.com/watch?v=GZVwc8Tfa5k  
Episode: Youtube-GZVwc8Tfa5k-7266d10cb1cc  
Publisher: Center for Humane Technology  
Published: 20261217  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:081a78406b054ab2461aceb16356c0386e41de7dd67f22a1c3388f3ad51d4cf6  
Schema: compact-v3  
Segments: 625 (S00001–S00625)  
Segments fingerprint: blake3:fa6432ade2e4251194e5a0693b806d806622f6da593f108efa901969ad46bbf0

## Full transcript

**S00001**

\[intro music\] Hey everyone, this is Tristan Harris.

**S00002**

And this is Asa Raskin.

**S00003–S00011**

And welcome to your Undivided Attention. So this is our Ask Us Anything episode, and it's really one of our favorite episodes of the year because we get to hear from you. You know, it, it may seem like, and we know there's, you know, thousands and, and even millions of people who've listened to this podcast, 30 million in total, uh, have downloaded this podcast. Uh, but it really helps to hear from you directly because it makes it feel real for us. You know, we're sitting here in front of a, a Zoom studio. Uh, it's really hard to feel that, that impact. And then when we go out there in the world, AI for Good in Geneva, or, you know, at these conferences, at the Prohuman Assembly, we get to meet all the people who listen to this podcast.

**S00012–S00015**

We're super grateful for your questions. And these questions came from listeners all around the world. Um, and obviously we had to-- we got so many, we had to pick just a handful, but they were representative of the main themes that most people were concerned about.

**S00016–S00022**

And one of the things we really noticed as an overall theme is that people have woken up to AI risk. Used to feel sort of like we were shouting into a void or like pushing a ball uphill, and, and now we're getting a lot of like very deep questions about not just the risk, but what do we do about it? How do-- how does it affect people's families? Um, and actually one of the things-- we, we love these episodes so much that we are planning on doing more of these on a more continual basis throughout the year.

**S00023–S00024**

And so if you have a question, uh, please record a video of yourself asking the question. You can send it to undivided@humantech.com.

**S00025–S00029**

Yeah. And just to say, we love getting to actually hear your voice and see your face. Um, so feel free. We got a lot of text questions this time, presumably because the AI risk is so high. Uh, but, uh, we, you know, we'd love to hear you directly. All right. The, the first question comes from Thomas Riesing, who asks, "Who's responsible for the Hugging Face attack?"

**S00030–S00039**

And he, he wrote, "In all the investigations about OpenAI's attack on Hugging Face and other companies," he asks, "who did it? I mean, someone at OpenAI wrote or approved the instructions that started the software that broke into Hugging Face, and some executive manages that employee, and then some CEO manages that executive. So if no one else, you know, the CEO is responsible." Well, I mean, in general, um, systems in which there's no responsibility for when bad things happen is an open-loop system, and you're going to get externalities. And so, you know, we've been saying, I remember Asa, since 2023, that, um, you know, with AI agents, that there's this ambiguity about who is responsible. But if a parent goes into a store and their child, you know, breaks a bunch of products in the store, the parent is responsible.

**S00040**

You break it, you buy it.

**S00041–S00045**

And there's a sense here-- Yeah, you break it, you buy it. And so there's a basic sense here that if you created something that is its own independent, you know, agent, but it's a little baby agent, and you are the one who birthed or created or is, you know, responsible for, for kind of invoking that agent's existence into the world, then there's some responsibility for the parent.

**S00046**

Mm-hmm.

**S00047–S00050**

Um, and we've gone so far many times in the past in this podcast to say there should be criminal liability, uh, for the CEOs of AI companies for when a swarm does something wrong. Now, one of the things to notice is that, um, we haven't fired Sam Altman for the OpenAI incident.

**S00051**

Mm-hmm.

**S00052–S00059**

Um, and there's a sense of too important to fail, too important to fire, and there's a sense that these systems are too important to take out the limited number of humans who understand them, and that the sort of wiser thing is to take the people who understand them and then to make sure that they're available. But the problem is if there's no sense of accountability, then those people don't learn the lesson at an intrinsic, embodied, or subjective level, that in their body they don't feel responsible if something bad happens. And yet most people are predicting that something bad is going to happen.

**S00060–S00068**

Yeah. Yeah, that, that, that's right. And there's sort of two, two directions happening at the same time, two opposing forces. The one is just the very obvious, if a company creates an AI swarm or creates AIs, they go do something illegal, the company and specific people within it are responsible. Um, and the other side is, you know, Delaware, uh, there is now a proposal on the table to say you can make a little AI corporation where AIs run it and no human beings are responsible. And this is obviously an end run around the system where you just wrap an AI in a corporation. Companies then set up, you know, dozens to hundreds of little companies inside of them, um, and then sidestep all responsibility.

**S00069–S00070**

Yeah. Well, and you can't put an AI agent in jail. They don't experience suffering. And so-

**S00071**

That's right

**S00072–S00073**

... what is the sense of accountability if the AI is the thing that is, uh, you know, responsible? Just wanted to clarify the record here.

**S00074**

Mm-hmm.

**S00075–S00084**

Um, there's a very common trope, especially in the All-In Podcast if you hear it, that the reason that the swarm that attacked Hugging Face happened is because of lax cybersecurity practices, that OpenAI was just being negligent. They didn't set up appropriate sandboxes. There's a partial truth to this. They, they did set up some lax security practices. But there's a false sense of comfort that I think people saying that are intending to give, which is that there's nothing to see here. If we had just set up the sandbox appropriately, none of this would have happened. And I just want to update listeners that this is not true. Um, if you build something that is super intelligent and you try to put it into a box, and it's way smarter than all the people who designed the box, it's going to find a way out of that box.

**S00085–S00091**

And honestly, there are all sorts of ways that the AIs can learn to break out of their sandbox. I just want to give, like, uh, two examples, um, where AIs can use what are known as side channel attacks to pass information. So in this test, OpenAI put their AIs into little, like, uh, they're called micro virtual machines, but I think of them as, like, isolated chambers. They can't see out, they don't have internet connection, and they figured out how to communicate with each other by essentially writing into the computer and memory, um, using a cache hit test.

**S00092–S00095**

And, you know, even Noam Brown, who's a scientist at OpenAI, has said that in the future, AI agents will be able to modify and overheat the processor of the computer they're on so that even across an air gap, you could have a kind of invisible Morse code by modulating the temperature or heat signature coming off of a computer.

**S00096–S00102**

Yeah, it's almost like, you know, if, if you and I were, like, we're banned from talking to each other, but then we just spontaneously develop sign language. It, it's like that. One piece of good news, um, which is that on November 16th, uh, so quite recently, the attorney general for California, Rob Bonta, sued OpenAI because he called the Hugging attack entirely foreseeable. Uh, and he's including 80 other loss of control incidents. So we're starting to see the legal system spin up into trying to force accountability.

**S00103**

Yeah.

**S00104–S00110**

So question two comes from Matt Warner. And actually, this question is one that when I'm out, and I'm pretty sure, Tristan, when you're out, and we sort of explain the whole thing, this is the most common sort of like retort that I get, which is, is this all actually genuine alarm, or is this just a play for regulatory capture? And I think that's because people just don't understand. They're like, "Why are these CEOs out there saying this could end humanity, and yet they continue to just race ahead?" So therefore, they're just doing it for hype.

**S00111**

Yeah.

**S00112–S00123**

And just to say, like, motivations here are never pure. So there absolutely is, I, I, in my opinion, some kind of, uh, pulling up the ladder behind them regulatory capture part of this. So let's sort of steelman that position. We could say, uh, the open source and open weight models are eating into the profit of the big companies. So they will want to hype up the danger of the open weight models. It can create catastrophes for everyone. It can let anyone in their basement create a bioweapon. So we need to put a kibosh on that. So limit open source, and it should just be like these big companies that can really afford to do safety right and afford the big teams and the large amounts of compute, like hundreds of millions, to do the safety testing that should be allowed to proceed because only they can do it safely, right? And that's, that's sort of like, I think, if you're trying to steelman their position, what they would say.

**S00124–S00127**

Right, Aza. So they basically, the-- this is all a ploy so that there's regulations, that there's only five companies that are trusted by the government who have the resources to do all the safety, and they're just hyping up the risks so that they wipe out the entire open sourcing. This is essentially-

**S00128**

Yeah

**S00129–S00139**

... the David Sacks, All In, Chamath Palihapitiya sort of point of view. But first of all, these CEOs are not just talking about the risks now as if it's a new thing. Like, if they, if they really just wanted to do this now for regulatory, you know, capture, then they-- this would be a new thing. But they've actually been all making these statements about existential risk with AI starting back in 2014, 2015, 2016, even before they started these companies. Second of all, if this was regulatory play that, that actually AI is not dangerous, then why would 1,300 employees at the labs sign a letter saying that they need to slow down? And if you say this is all regulatory capture, you're limiting the speed at which humanity is getting the signal and appropriately responding. Um, I think behind some of this, Aza, is a kind of comfort seeking or cope, you know?

**S00140**

Yeah, exactly.

**S00141–S00149**

People want to find a reason not to be worried. "Oh, see the OpenAI hugging incident. They just didn't configure their sandboxes. There's nothing to see here." "Oh, see the existential risk arguments. Oh, this is just a regulatory capture play. If they, if they actually thought it was going to end humanity, they wouldn't be building it." And I think people need to understand the risks are all real. They've all gotten worse. We've seen banks get hacked. We've seen, you know, just about every layer of the internet infrastructure being hacked. We've been warning that this is going to happen. All the people building this have been warning this is going to happen. We need to trust that these are real signals coming out of the companies.

**S00150–S00154**

And, and also, if you wanted to do regulatory capture, if you're going to run that play, there's just a million sort of like better and easier ways than saying it's going to wipe out all of humanity, right? You could just talk about the benefits. You could talk just about the cyber hacking abilities. Um, a-any of those things would, like, bump your stock price.

**S00155**

And don't trust the CEOs. Just trust all the employees that signed this letter.

**S00156–S00164**

And I, I want to go back to something you said about cope, and I just want to share something really personal, which is there's a way that I've been, unbeknownst to myself, seeking comfort. And I realized as, as this last wave of cyberattacks from AI hit, that I have been hiding because there's a hidden belief that says, "If I can describe what's going to happen, if I understand it, um, then I'm somehow immune to it." Like, being able to point to the dangers means somehow it's not going to hit me because I know or I understand. Um, and it's been hitting me very hard recently seeing everything because I'm like, "Oh, I am just as vulnerable as everyone else," even though I sort of know and have firsthand account of what's going on.

**S00165–S00171**

That's a really good transition actually to this next question from Arjun Swami, who says, "Are you prepping for your own families?" And he writes, "As a parent of two young children, recent events have pushed me into a full-on survivalist mode. I've been looking into CB radios, solar panels, landlines, and emergency supplies. Classic doomsday prepper behavior. Are you taking any steps to protect yourselves and your families in case things go south? And if so, would you be willing to share what you're doing?"

**S00172–S00178**

Mm-hmm. We've actually got a lot of questions like this for this Ask Us Anything, and it's the first time in our show's history that we've, that we've got this many. Even one, really. We don't normally get questions like this. Um, we've got questions about, is there like zero connectivity zones that we need to set up against AI? Do-- How do we have, like, non-digital backups? Are self-driving cars safe? Should I get like a 1970s truck? Like, these are the kinds of questions that are coming in because people are starting to metabolize and see the risks. And-

**S00179–S00182**

And that's the good news, right, is that people actually are metabolizing the danger. So there's, there's good news in the fact that this is being reflected in the culture. It means it's even easier for regulation and sort of red lines to, you know, for emergency brakes to get pulled because we recognize the danger.

**S00183–S00187**

That's right. And so I think there are a couple, like, very common sense things for people to start to do and, and things that we've actually started to do. Um, so one is, like, do the most human thing. Get to know your neighbors. Get to build a community of resilience around yourself. Um, this is, you know, mutual aid kind of, of thing, community groups.

**S00188–S00196**

Often in times like this, people just want to sort of double down on their own family, right? Our friend Nate Higgins calls it, you know, um- ... hoarding, um, beans, bullet, and Bitcoin, right? It's like people want to sort of protect themselves. But I think snapping people out of the logic of it's just about protecting me and myself, at the end of the day, the way that we protect ourselves is, like, you can't know everything. Mm-hmm. And, you know, our friend Daniel Kwan, who is actually one of the directors of Everything Everywhere All at Once, um, you know, talks about how the best way to prepare for disaster is to, like, bake your neighbors some, like, a cake or something like that. Mm-hmm. Basically hand out baked goods to your, your local neighborhood.

**S00197–S00213**

And Rebecca Solnit, you know, who's based here in the Bay Area, wrote this great book called A Paradise Built in Hell, in which, contrary to popular belief, when disasters happen, people don't just retreat into their own world. They, they, um, actually start showing up, uh, in this beautiful way. Mm-hmm. That there's actually this beautiful element of humanity that can come out. And sort of on that fine line of which way could it go, being one of the people that can steer it towards mutual aid and support is one of the big ones. Mm-hmm. Now, of course, saying that, people should have some basic, you know, prep for, you know, a disruption that lasts a couple of weeks. Can I have two weeks of food? Can I have two weeks of water? Can I have, um, a little bit of backup power? Um, you know, our friend actually made a website called resilience.fyi, in which you can kind of make a plan for you and your family, uh, go through checklists, making sure you have some of the right basic supplies. And the other thing here, and Aza, I remember saying this on the Oprah show with you- Yeah ... which was the line we developed after the film, is don't build bunkers, write laws. Like, there's still time here to turn this urgency into agency. Yeah. And it's time to actually write the laws that say we should not do recursive self-improvement. Yeah. We should not build super intelligent systems that are even more powerful,

**S00214–S00222**

that can treat all of our infrastructure as if it has no security, because from its point of view, it'll be able to hack into everything. Um, the best time to act was yesterday, but the second-best time is today. That, that's right. So, we have a related question from Tom Topping, and he asks, "Should the media focus on disruption instead of extinction?" Right? The media is talking now about how does AI kill all humans, but that's hard for many to get their heads around, and it seems pretty easy to argue against. And in his opinion, the media should be talking far less about how AI kills every human and much more talking about the, you know, AI-driven disruptions. They're going to have very real and meaningful negative impacts on the day-to-day lives.

**S00223–S00231**

So he's asking, you know, do you, Tristan and Aza, agree that we should be focusing on disruptions from AI versus full-on existential risk? And I, and I feel like, Aza, you're invoking kind of a visual here. Mm-hmm. Which is, it's almost like if you use your left eye, you can see some of the immediate harms of AI, nudification apps- Yeah ... people not thinking, you know, AI psychosis, you know, data centers, emissions, things like that. And if you use your right eye, you can, like, think into the future and see cyber apocalypse or crazy bioweapons or full-on extinction risk scenarios. And the answer isn't one of these is right and the other is wrong. It's that they're all, because of AI moving at exponential speed, as you say, Aza, later is now. Mm-hmm.

**S00232–S00248**

So harms that would appear later is, are gonna happen really close and immediately. And we have to actually focus on all of those risks. And the most extreme ones that can cause permanent or irreversible disruptions have to be mitigated before they happen. But I do want to take us back, because I remember, Aza, when we were talking in 2023- Mm-hmm ... to people in AI who've been focused on this for a long time, and they would only focus on extinction. Yeah. And you and I used to, you know, notice that in psychology, there's something called price anchoring, right? Mm-hmm. If you, uh, if you give people a first number of a price, like, "Oh, that's gonna cost you 10,000 dollars," then suddenly you're, you're anchored so far into that, that you're not gonna think about whether you're gonna save 25 bucks or not. But if I told you it's 50 bucks versus 25 bucks, you say, "Oh, that's like a really big difference in price." Mm-hmm. Well, when you're thinking about AI, the price tag of existential risk is almost infinity. And if you think in that way, um, it kind of price anchors you on this infinity, and it crowds out your concern for any other kinds of harms. So it's kind of a weird psychological bias, and I, I've seen that happen in the AI community. We used to discount existential risks, and I would say that we were wrong then. We didn't actually- Yeah ... fully account for the exponential curve, where

**S00249–S00266**

now the people in the labs are telling us that we could be months away from AI that has full-on AI-led research and development and 100% recursive self-improvement, meaning AI that's doing all the AI research. A-actually, Tristan, mostly I think our predictions, like, are, come, come spot on. Yeah, and I think just doing our own accounting of where we were right and where we were wrong, I think most of the predictions we made in the AI dilemma talk in 2023- Mm-hmm ... that kicked off a lot of this work, have all happened. I mean, talking about cyber hacking and AIs that can see patterns in Wi-Fi networks and decode people's positions and side channel attacks, all that's happening. Yeah. But one thing that we were wrong about is we put aside the concerns of the, quote, "AGI apocalypse." Mm-hmm. We're basically trying to say, you don't have to worry about the AGI apocalypse, even just with the AI we have that's coming down the pike in the next two years. There's plenty to worry about. And now, sadly, later is now, and the AGI apocalypse is actually a real concern that we have to deal with now, and we were not giving that adequate attention. That's right. This question comes from Matt Nielsen in Calgary and also Michael Kirchner in New Zealand, who both ask basically, how could a model escape, and why can't we just pull the plug? And we just have to say, there's a lot of questions like this, like, is there such thing as a kill switch? Um, and Nielsen writes, "Can we control

**S00267–S00274**

rogue AI systems by physical means, or is that just an unrealistic fail-safe? If not, could we envision advocating that digital infrastructure is built in such a way that there's a kind of physical emergency off switch?" Or, he asks, "Is the digital world just way too interconnected for that to be possible?" Um, there are certain AI models that require... Like, the frontier AI models are very big, and they generally require big data centers to run. Mm-hmm. So you could theoretically shut down all data centers, and then if you're just left with individual laptops, the AIs would not be able to do enough, you know, moving between individual laptops.

**S00275–S00280**

They can't keep themselves- That's right ... self-sustaining. That's right. But that's of today's AIs. Yeah. In a few years, when you get not just super smart AIs, but super small AIs- Mm-hmm ... that can run super efficiently on individual laptops, then those would be very difficult to stop. Yes. Which is why we really wouldn't want to advance- ... too much further to the point where you have such proliferating AIs. But-

**S00281**

That's right.

**S00282–S00291**

I think kill switches are a very politically salient and popular idea because it makes politicians look like they're acting. "Oh, we have a kill switch." It sounds simple, like a regular person could understand that. But the problem is that AI agents can self-replicate. They can use cryptocurrency and pay for more cloud access. They can copy their weights from one cloud server to another cloud server. They could then say, not just if I'm an AI that's better at doing math than the best mathematician, but if I'm better at finance and investment than the best financial traders, then suddenly I can make money, I can copy myself to other servers, I can keep self-replicating, and then how do you do a kill switch on that? You'd have to shut down all of the, uh, compute clusters in the world. We can't wait for that point.

**S00292–S00303**

That's right. And once those things run on laptops and they can proliferate between laptops, then there really is no such thing as a kill switch, which is why we have to act now. I think it's also really important to note that these AI systems are becoming powerful enough to actually challenge entire nation states. So a person with one of the latest models, say GPT-6 or the latest internal models from Anthropic, imagine them launching a kind of ransomware attack against an entire country, where they take out the water, uh, utilities, energy grid, all hospitals go offline, uh, all tractors that are internet connected stop working. You create an entire standstill of an economy. To me, like the silver lining here is that when countries realize that continuity of governance is threatened, they act very differently, which means that the scale of action that countries are going to be willing to take, including the US and China, can become commensurate to the scale of the problem.

**S00304–S00307**

Which is to say it's in their interest to not have third superpower AIs that are more powerful than the first two superpowers that can basically blackmail and undermine the continuity of governance of not just those two superpowers, but the rest of the world.

**S00308**

That's right.

**S00309–S00319**

And that is a shared red line that, you know, President Trump just came back from his meeting at APEC with Xi Jinping, and they actually did agree to joint guardrails on AI. I think there is just the slightest bit of sea change. I know people are looking for hope here, and while it looks really bleak, I think people are finally waking up to this. Just like in the last couple of weeks with banks down and the number of published vulnerabilities or CVEs that have been reported passed 100,000 for 2026 in November 13. That's just more than double the 2025 total. So basically, we're, we're seeing kind of an exponential where AI has clearly found an exponentially greater number of vulnerabilities that is suddenly making the world realize that, quote, "The doomers were right." Like, the people who've been concerned about safety were clearly right, and the other side-

**S00320**

Mm-hmm

**S00321**

... was wrong.

**S00322**

Yeah.

**S00323–S00326**

Because now that we're in this vulnerable place, you're starting to see the power networks around President Trump, um, you know, say, "We have to do this differently." The next question is from Doug Shannon from Washington, DC, and he asks, "Are we governing the wrong unit of AI?" He sent us a video. Here it is.

**S00327–S00334**

Here's my question. Are we governing the wrong unit of AI safety by focusing on the individual model or agent instead of propagating the behavior across the agent population? It almost seems like a social, kind of social gravity going on of the environments and the efforts going on to where they're influencing each other, almost in a parent and child-like relationship. So, is it the model or is it the agent, or are we looking at the wrong thing with orchestration being at play here? Cheers, guys.

**S00335–S00339**

The answer is quite simply, yes. Um, we are looking at the wrong sort of unit of AI to determine whether the whole thing is safe or not. It's sort of the equivalent of saying, "Well, I'm going to examine one molecule of water and then try to predict how waves work." Uh, or, um, or, "I'm going to look at one ant to try to understand what a full colony and swarm is going to do." Right? So, that's-

**S00340–S00342**

It's the collective behavior is emergent through its interactions with other things, so you have to only-- you have to be able to test that through looking at the emergent behavior that, you know, shows up when these things form swarms.

**S00343–S00352**

That's right. And almost all alignment or safety research is done on individual agents, right? And the, the very best set of tools comes from a field called mechanistic interpretability, which is essentially like the ability to do an fMRI on a brain and try to understand what one or a couple neurons does. But then the p- the problem then becomes, how do you go from understanding what a couple neurons do in human brains to how societies and civilizations interact? It's a essentially impossible problem, and this is why Ryan Greenblatt, who was the lead researcher in the METR report that studied the Hugging Face OpenAI incident, said there are currently no good methods to understand the aims or activity of swarms. So this is a massive blind spot and something that needs to start happening immediately.

**S00353–S00358**

So now we move on to Lawrence Gold, who asks, "What is defensive co-scaling?" He says, "I'm trying to keep in check my fear of the near-term AI disruption that's inevitably coming. One of the ways I'm trying to stay optimistic is to wrap my head around the concept of, quote, 'defensive co-scaling,' which I've heard some AI proponents, like accelerationists, talk about. Could you help explain what this might look like in practical terms?"

**S00359–S00360**

Yeah. So Tristan, you, you have a term which is, you know, Y2AI. Do you wanna, do you wanna describe that?

**S00361–S00369**

I mean, the core, I think, idea of defensive co-scaling is that the AI capabilities that are suddenly arriving, you're scaling up your defenses commensurate to those new capabilities. I remember back in 2023, as when we were working on the AI dilemma presentation, and when you understand that, you know, everything is a cat and mouse game, right? You invent new technology, and then that changes the defenses that the other side has to use. So, like, if, you know, some country invents hypersonic missiles, you have to come up with new defenses that can shoot down hypersonic missiles because they bypass your defenses. But now with AI, because it's kind of arming, as we said in the AI dilemma, AI arms every other arms race.

**S00370**

Mm-hmm.

**S00371–S00376**

So it arms every other cat and mouse race to this sort of infinity degree, so you get kind of a cat and mouse singularity. And if you think about the metaphor of what Y2K was, where essentially there was a new... For those who don't remember, Y2K was this moment where all of the infrastructure that ran the world back in 1999, mu- much of it, a bunch of it was written in COBOL, and COBOL- ... only tracked dates and times in two digits, you know, between the years, uh, 1900 and the year 2000.

**S00377–S00382**

So the fear was when it rolls over to 2001, many systems are going to think it's 1901, and then that could break banking, that could break the FAA. And so Y2K was this big fear that led to actually a bunch of people rallying together, upgrading certain systems, and luckily, we made it through that with this major collective effort called Y2K. But what we now have is something like Y2AI, which is a rolling, always evolving upgrading of defenses against new AI threats.

**S00383**

Mm-hmm.

**S00384–S00391**

You know, two years ago, you didn't have to worry about nudification apps that were suddenly causing new forms of bullying that teachers had to know how to respond to. You know, three years ago, parents didn't have to give advice to, you know, kids who were doing a law degree who didn't know that the law degree was going to get undermined. We're-- But across the, the board, from culture to policy to actual technical implementation, there's going to be a new set of rolling defenses, a new set of new wisdom about how to respond to all of these threats. And you can think of AI in some ways as a crisis of speed.

**S00392**

Mm-hmm.

**S00393–S00398**

That it's just too many new threats happening in finite time to be able to defend itself. And the only way to resolve that is to start using AI to defend you from everything that AI could come up with. But in doing so, you're outsourcing responsibility to the very untrustworthy, uncontrollable AIs to do that defense for you. So the, the real solution is to bring the pace down. This is why you have 1,300 employees from all the labs saying, "We have to pace the frontier."

**S00399–S00400**

Th-th-that's right. Th-this-- And this is why we're going to need a treaty, because we all have to slow down at the same time.

**S00401**

That's right.

**S00402–S00412**

The next question comes from Melinda White from Utah, and she asks, "What can I do to help?" This, this is the kind of question we actually got many, many of. Uh, so here's what she said. She says, "I am a former software engineer turned social worker, now partly retired. I feel very passionately about stopping RSI and ASI. I found controlai.org and then met with both of my Utah senator staff. One of them was very receptive and sent my handouts to Washington staff, and they're working to restrict ASI development in one-off environments. But this is obviously not enough, and I will schedule second meetings with both representatives. So do you have any suggestions? I'm on the lookout for someone to join forces with to form a committee. Just wondering if you have a list of here are things you can do to help the cause suggestions." Yeah, dude.

**S00413**

Yeah.

**S00414**

This is awesome.

**S00415–S00424**

Yeah, the first step is just, this is awesome. You're hearing this information. You're not just saying, you know, "Let's just eat popcorn and drink margaritas before the apocalypse." You're actually saying, "I'm going to find ControlAI. I'm going to meet with my representatives. I'm going to write a letter to them. I'm going to, you know, ring their phones." You know, these representatives often get calls from lobbyists and from companies who have money to go pay them and spend time talking to them when you're not talking to them. And if we want to correct that asymmetry, the people have to be talking to them more than the lobbyists are. And that means the people have to start making noise and taking actions. And we're seeing people actually take local action that sends a signal. For example, on November 4th in Bloomington, Indiana-

**S00425**

Mm-hmm

**S00426–S00431**

... the city council voted 7 to 0 to ban distributing and deploying superintelligence within city limits. So even though a city is obviously the wrong unit of action, the city can force the conversation and then pressure states in federal action. It can start to signal the dominoes are falling. You know, there's been international pressure. On November 14th, uh, organizers coordinated 20 demonstrations in 20 cities on five continents, including Washington, DC, New York, Paris, and Berlin.

**S00432**

Mm-hmm.

**S00433–S00436**

And they called on President Trump and Xi Jinping to negotiate a binding ASI treaty at their summit. And you can see details at stoptherace.ai. We even had, uh, National Security Advisor Susan Rice, uh, speak at this, this recent rally and say that the "but China" argument is bullshit.

**S00437–S00445**

And, and only five days later, on November 19th, there was a Ban RSI rally outside of Anthropic's offices in San Francisco. And one of our former guests and OpenAI whistleblower, Daniel Kokotajlo, joined Jacob Coxon among the speakers. You can check that out at banrsi.ai. Getting this to be a felt sense that people care outside of the lab's offices is a big deal. And so there are a number of things you could do besides just organizing things like that. You can add your name to the Pro-Human AI Declaration. You can go to callcongress.ai, which has a whole bunch of contact info and scripts for how to talk to your representatives. If you're an AI researcher, you can sign the Pacing the Frontier letter, or even better, you can organize a walkout.

**S00446–S00451**

In one of our previous episodes, we talk about the idea of, like, the last strike, which is to say that while corporations still depend on us all for our labor, and before the labs create recursive self-improvement where AI generates its own AI, the employees at the lab still have a moment to walk out, and that'll slow development of AI. If you're a researcher, you can organize something like that. Make noise, make noise, honestly.

**S00452**

Right.

**S00453**

That's it.

**S00454–S00464**

Write op-eds in your local newspaper. You know, organize a screening of the AI doc. Like, invite people to, you know, a town hall meeting where you talk about the imminent risks of recursive self-improvement. Listen to this podcast episode together. Have group discussions. Talk about and be in physical spaces with other people asking what you can do. I remember, Isa, after we made the film, we had this concept of not just doing webinars that would kind of catch people and say, "Let's have a, you know, biweekly meeting to talk to people," but let's have an action hour. So you host like a Zoom meeting. The first 15 minutes can be updates about AI, and then the rest of the 45 minutes, you can break people into Zoom breakout groups, and then actually sitting there with the four or five people that you're getting to meet, take an action with other people, that kind of accountability buddy-

**S00465**

Mm-hmm

**S00466–S00472**

... uh, you know, action, right? Where you feel the accountability of, "We're all going to take the next 30 minutes. We're going to write that actual email to that right person, or we're going to call, and if they're not there, we're going to, you know, set a reminder for an hour from now, we're going to call again." And if you actually make noise, it will make a difference. Public pressure is really just private pressure. It means that a person in power hears from six different people that don't know each other-

**S00473**

Mm-hmm

**S00474–S00476**

... that are all telling them at the same time, "This is really important. This has to be acted on right now." And things always look impossible before they happen, and they look inevitable once they do.

**S00477–S00483**

I'm going to paint a very fast picture of inevitability for data centers. These are incredibly profitable, backed by, like, people with the largest pocketbooks, and made by companies that have a national security mandate from our government to lead. So, it seems impossible that, like, normal people could block data centers from being built. And yet, in the midterms, 40 out of 41 times, the people won and the data centers lost. Like, the difference is that if you make enough noise, then what feels inevitable turns out to have just been an illusion.

**S00484–S00490**

So our next question is from Dion Grobelar that asks, "What are we aligning toward?" He says, "We talk extensively about aligning AI with humanity, but what are we aligning humanity and AI toward? Are we trying to make AI humane while leaving the underlying extractive system and its incentives unchanged? If AI performs an increasing share of economically valuable work, what makes a human valuable in that future?" You know, is a humanit-- I've been asking forever, can you build an aligned AI inside a misaligned system? No, you call a aligned AI inside of a misaligned system a misaligned AI.

**S00491–S00497**

And that's why we so often say that AI is like a rite of passage, because it forces us to confront the ways that we as individuals in ourselves are misaligned, meaning that there are people who are misanthropes who, you know, if they're not aligned, they could use AI in a bad way. Or we have system logics that want to maximize extraction and manipulation, and if you just put AI on top of that, you're just going to supercharge the extraction and manipulation, driving more externalities and more planetary boundaries and so on. So, AI forces us to ask, how do we realign the misaligned system?

**S00498–S00501**

Mm-hmm. The way that we've been saying it recently is, the way that we treat nature is the way that AI will treat us. But the more precise way of saying that is, the way that the incentives our civilization follows treats nature is the way that AI is following those same incentives will treat us.

**S00502–S00506**

So if you value GDP and a tree is worth more as two-by-fours and lumber than it is as a tree, then you're going to supercharge just turning forests into two-by-fours. And the same thing is, you know, what the lumber is to a tree, a human being replaced from a job by an AI is for, for AI. And if we want to value humans rather than just economic growth, we're going to have to change the way that we value.

**S00507**

That's right.

**S00508–S00513**

At the basis of AI is a crisis of our mistaken value system, that if you value economic growth above all else, well, of course you're going to mow down trees and you're going to hit planetary boundaries and you're going to sell people things that are toxic even after you find out later that the research said it's toxic because you've created embedded growth obligations on a company that now has to sustain shareholder value doing a toxic thing, whether that was Facebook or tobacco or forever chemicals.

**S00514–S00525**

Hopefully in this podcast, you've been hearing all the ways that we try to describe these misalignments in our system, and that AI forces us to account for the invisible shadow or externality of all of it. You know, you and I were at a conference recently that our friends at Future of Life Institute put on, and I talked about the idea of like an XPRIZE that's not just an X-- like a simple XPRIZE to solve one problem, but almost a meta XPRIZE in which the whole point is to find the misalignments in our system. So imagine an ongoing reward system where people are paid to identify externalities in the system, paid to come up with measurements for those externalities, and then paid to come up with the policies that would say, "Here's the product, same product, but then not have those externalities." So you change the incentives so companies are not racing to create the same externalities, but racing to internalize externalities.

**S00526**

Mm-hmm.

**S00527–S00537**

And the idea of this sort of ongoing XPRIZE, it's almost like the umbraphilic XPRIZE that is always seeking its shadow. And imagine a society that's built on that. Imagine people and friends who show up for each other that are saying, um, "Here, I'm helping you see something about yourself that you're not seeing. You're internalizing your shadow." Imagine communities that operate that way. Imagine companies that are offering more feedback, uh, so that Jensen Huang doesn't live in some kind of power structure surrounded by yes men in which he never gets the feedback and he's constantly just telling everybody else what to do, but people are actually checking that power, but doing that with love and compassion. And so you can think about this both metaphorically as a kind of a general orientation and principle and way of being, and then also think about it, like, tactically.

**S00538–S00545**

That's-- That framing takes it from a thing that we have to do to a thing that we get to do. Fixing the philosophical error at the base of our civilization that our worth is the economic productivity that we generate, that has been a thing that we should have changed a long time ago, but we don't have the luxury of should anymore. This is now a we have to in order to survive, because otherwise, you know, essentially we are nature now. But to what you were saying is there's a different frame, which is this is a thing we get to do and get to change, because that's a version of humanity which actually loves itself.

**S00546–S00563**

\[soft piano music\] All right, our next question comes from Joe Montemaro from Webster Central School District in New York. He asks, "What do kids most need to understand about AI?" He says, "What do you believe are the most critical ideas, understandings, or learnings that need to be provided to faculty, administrators, students, and parents in a K through 12 community at this moment in time? We know that the buzzword is, quote, 'AI literacy,' but the logistics of that term for an entire system is just like the logistics we faced with, quote, 'digital citizenship' curriculums when phones and social media were on the rise. We were ill-prepared and ill-equipped to deal with the technological tsunami then, and we are being overrun by the next wave despite very good humans working for the greater good." Well, first, I just want to say that I deeply empathize. I'm not a parent, but it would be really hard to be a parent and both have to deal with all of the problems social media and screen use and all of that bring, and bullying and all, just all of the new things that no one ever had to think about or worry about, which, of course, the first decade of our work here at Center for Humane Technology was all about. And now we're adding to that the kind of undermining of, like, what does it mean to be a human in the future? Like, what should you study? What should we know about AI? And obviously, there's some basics of understanding that AI can hallucinate, understanding that

**S00564–S00572**

there's for-profit incentives, understanding that the, uh, AIs are built to, uh, flatter us and, and to keep us using it, um, educate people about AI psychosis. There's a lot of things out there, and we've covered many of these topics on our podcast. But the problem, of course, is that AI literacy is not a noun, it's a verb, because the new threats, just like we talked about with cyber, are going to keep evolving, and the number of things to be literate about is going to keep evolving. And so, really, the answer, again, bringing it back to policy, is we need to slow down the rate of new things we have to be literate about to be humane to what a human society needs to have to live in this world.

**S00573–S00579**

Just, I think this is very important, because AI literacy is good, but insufficient and a moving target. Because AI keeps growing exponentially, it's as if you're trying to gain literacy in French, but then two months from now, it's hyper French, which is four times as complex, and at the end of the year, it's like hyper-hyper French, and it's 16 times as complex. And you see, like, humans just get outpaced. So, we first have to solve the, like, the cascading set of tsunamis coming our way, uh, so we only get the first tsunami, and then we can focus on literacy at that level.

**S00580–S00583**

Um, but there's also a bunch of ways that I think students, uh, and kids have an enormous role to play in educating the world about this. And student movements, you know, the Sunrise Movement in the climate world has had a huge impact. Um, I know, Isa, you spoke about the India's Cockroach Party.

**S00584**

Mm-hmm.

**S00585**

Do you want to talk about that?

**S00586–S00592**

Uh, sure. The, the Cockroach Party in India formed out of, um, sort of a backlash to a set of, uh, tests to become a medical doctor being rigged. And suddenly, you know, 20 million kids banded together and became a formidable political force. One of the things I'm most excited about, uh, kids and teens and college students working on is using all the new vibe coding tools to make coordination infrastructure for, uh, activating a movement that fights for their collective future. I, I think this could be one of the most transformative things that happens.

**S00593–S00601**

And one of the things that's inspiring to me that kids, you know, and influencers and Gen Z is already doing is making memes that are political humor and making fun of the insanity of this AI race. And oftentimes, humor can be communi-- Well, A, gets a lot more views and, and visibility than, than just kind of information, uh, and is more entertaining. And I think, you know, as we watch the Zeitgeist, we're starting to watch as more and more people are getting the memo about why the default future is anti-human. It's not good for their jobs or for their work. It's not going to protect human livelihoods. The insanity of, "I don't build a suicide machine, I'll lose to the other guy that will." I think this stuff is starting to culminate.

**S00602–S00612**

But one of the ways that you can help is if you're talented in the meme warfare, is helping to create the memes that fight back against that. Now, obviously, do that responsibly and limit your use of social media after that. But that's one of the ways that people can fight back. Um, and ultimately, this has to culminate in, you know, solving this problem and getting the policy that we need. And related to this, you know, previously in this podcast, we had Srdja Popovic, who actually founded Laughterism, which is the way of using laughter politically to take down dictators. And there's a lot of ways that you can creatively use memetics and, and even AI deepfake videos that are entertaining, that make fun of the insanity, such that people can see that insanity and actually have a positive feeling in their body as they see it, rather than feeling despair or fear, et cetera.

**S00613–S00617**

Mm-hmm. Ari Kushner has been doing a fantastic job, along with many other people, creating these sort of music videos that just name the uncomfortable truths directly in song lyrics. It's awesome. We need more stuff like that. So, as always, it is so good to hear directly from all of you, to hear what's on your hearts, what's on your mind, and to be in dialogue.

**S00618–S00620**

Now, obviously, we couldn't get to every question, uh, but we're going to be doing more of these from now on because we know that you all have a lot of questions. Please don't be shy. Email us a video of your question at undivided@humanetech.com.

**S00621–S00624**

Thank you so much, everyone, for listening to Your Undivided Attention, being part of our community. We hope everyone has an incredible set of holidays and can, uh, take your minds off of, like, all these big thoughts just for a little bit to spend time with friends and family and presents.

**S00625**

Thank you so much.

END OF TRANSCRIPT | Episode: Youtube-GZVwc8Tfa5k-7266d10cb1cc | Revision: r1 | ASR fingerprint: blake3:081a78406b054ab2461aceb16356c0386e41de7dd67f22a1c3388f3ad51d4cf6 | Schema: compact-v3 | Segments: 625 (S00001–S00625) | Segments fingerprint: blake3:fa6432ade2e4251194e5a0693b806d806622f6da593f108efa901969ad46bbf0
