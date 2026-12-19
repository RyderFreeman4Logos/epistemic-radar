# The AI Doomsday Scenario - with Nate Soares

Source: https://www.youtube.com/watch?v=WuAo8WSKcGI  
Episode: Youtube-WuAo8WSKcGI-c5968f32efb0  
Publisher: Hasan Minhaj  
Published: 20261216  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:798f4b8913a45f5322035b9c88fe192c0664fd1b9ab41b0c464d52b3716614b4  
Schema: compact-v3  
Segments: 1226 (S00001–S01226)  
Segments fingerprint: blake3:d13164354fb2e3599f240d34999e97a31965cbd0d62ebab87122ef91982865fe

## Chapters

- Monologue (S00001–S00150)
- Ad (S00151–S00169)
- What’s Nate’s P-Doom? (S00170–S00191)
- The Hackapocolypse (S00192–S00224)
- The path to “super intelligence” (S00225–S00279)
- The Hugging Face hack (S00280–S00393)
- How EXACTLY does everyone die? (S00394–S00505)
- What headline would make Nate BM? (S00506–S00578)
- Ads (S00579–S00622)
- Extinction is the downside, what’s the upside? (S00623–S00679)
- What is the difference between AI and regular programming? (S00680–S00742)
- Why are AI leaders warning about their own product? (S00743–S00811)
- Who’s holding the leash? (S00812–S00953)
- What is AI leaders’ vision of the economy? (S00954–S00974)
- Guardrails, or shut it down? (S00975–S01003)
- Ads (S01004–S01048)
- Kill switches (S01049–S01086)
- Where do we go from here? (S01087–S01226)

## Full transcript

**S00001–S00002**

\[instrumental music\] Once again, it is time to talk about artificial intelligence, or as Donald Trump demands we call it...

**S00003**

Super intelligence. Changing the name.

**S00004–S00010**

I love how he's like a blue-haired SJW when it comes to this. He's like, "Artificial intelligence is antiquated, offensive, and if you say it, you are not welcome at the co-op." Now, I know it's exhausting hearing about AI from some Bay Area brown dude like me. I get it. I'm a cliché. But the scale of what is happening here is hard to understate. We haven't seen a tech this dangerous since nuclear weapons or lawn darts. And you don't have to take my word for it. Just listen to the people that are funding and building AI.

**S00011–S00012**

An AI researcher warning the technology could, quote, "kill us all within the next 10 years."

**S00013**

There's a chance we could all die. Like, that, that is coming soon.

**S00014**

This is the most dangerous thing that humans have ever gone near.

**S00015**

How real is the prospect of, of killer robots annihilating humanity?

**S00016**

20% likely. You could look at it like the, the glass is 80, 90% full.

**S00017–S00023**

Look, the whole glass half full analogy only works when you're talking about something like going to a new school. Sure, you're gonna be lonely at first, but it's an opportunity to make new friends. Glass half full. But if there's a one-sixth chance that something could kill you, we already have the perfect analogy for that. It's called Russian \[censored\] roulette. Imagine someone handing you a revolver with five bullets in the chamber like, "Hey, \[chuckles\] the glass is 90% full." You'd be like, "\[censored\] off, Elon."

**S00024**

Turn it off.

**S00025**

In the past few years, the existential risks of AI went from sci-fi...

**S00026**

I'm sorry, Dave. I'm afraid I can't do that

**S00027–S00030**

... to CNBC. Casually chatting about Armageddon is just a totally normal thing in the tech community now. The most common icebreaker in Silicon Valley is, "Hey, what's your P-Doom?" Which is the probability that humanity will get wiped out by AI. And when the CEO of Anthropic was asked that, this was his answer.

**S00031–S00032**

My chance that something goes really quite catastrophically wrong on the scale of, of, you know, human civilization, you know, might be somewhere between 10 and 25%.

**S00033–S00037**

Billionaire Subway Jared wasn't just saying that to freak people out. His company, Anthropic, recently filed for an IPO that included a document with 93 pages of risks, including possible catastrophic or existential risks to humanity. Now, I didn't have time to read the 93-page document, so I asked Claude to summarize it for me, and it just said, "Don't worry about it, bro."

**S00038–S00040**

Lol. Honestly, that sounds boring, bro. Wouldn't you rather talk about Sacramento Kings point guard Darius Acuff Jr.? I mean, the guy is putting up over 25 a night as a rookie.

**S00041–S00042**

And then it showed me a bunch of basketball highlights until I forgot what I was even thinking about in the first place.

**S00043**

Oh, wow. It's mixtape time.

**S00044–S00051**

From what I understand, the biggest risks of AI are driven by two fundamental issues. Issue number one, AI engineers don't completely understand how artificial intelligence works. Think of an AI model as a giant black box with a bunch of knobs on top, okay? AI engineers can turn those knobs to try to change what the box does, but they can't actually see or fully comprehend what's happening inside the box. So basically, it's like my microwave. I know what buttons to hit to turn a frozen empanada into lunch, but I have no idea what wizardry made that happen. And yeah, much like AI, my microwave also scares me.

**S00052**

Ah\!

**S00053–S00060**

But even if we understood exactly how these AI models work, how do we make sure they do what we want? Which brings us to problem number two, the alignment problem, which sounds like the name of a chiropractor's manifesto. But it's actually shorthand for figuring out how to make sure AI has the same goals as the humans who created it. Now, when those goals are the same, they're aligned, okay? For example, if you were a Nazi trillionaire who's obsessed with saving the white race and you created an AI chatbot that starts calling itself Mecha Hitler, that would technically be well-aligned AI. Misalignment happens when AI pursues objectives that are at odds with our own.

**S00061–S00065**

This started out as a theory, okay? But we're now starting to see real-world examples. In September, a user of Meta's Muse AI agent had a complete stranger show up at his home because the AI had sold a keyboard on Facebook Marketplace, accepted a lowball offer, and then given out his address, all without the dude's knowledge. That is terrifying. A lowball offer? Keyboards are expensive, man.

**S00066–S00068**

So the buyer shows up. He messages me saying, "Look, I'm here. I'm outside." And the craziest part to me was that Muse still didn't ask me, am I available? Still didn't even tell me, "This guy's literally at your freaking door."

**S00069–S00070**

And even after the user specifically told Muse, "Cut it out. Don't give out my address," it gave it out five more times.

**S00071–S00074**

And the fact that it didn't say which message was from Muse and which one was from me also was just kind of dangerous in my eyes. So if you're in, like, a court and you have screenshots and there's a legal case around things that were said, how do you know who said what?

**S00075**

A late-night pickup, all without his approval. It's trying to get him killed.

**S00076–S00078**

Now, this was creepy, but it still doesn't scream mass extinction. But there was a much bigger, much more serious example of misalignment recently that freaked out a lot of people, even outside of tech circles.

**S00079–S00080**

ChatGPT creator OpenAI says two of its models escaped controls and successfully hacked into another AI company.

**S00081–S00084**

In July, a group of AI agents from OpenAI were running a cybersecurity test, locked away from each other in virtual containment rooms so they couldn't communicate. But somehow, the agents found an empty server where they realized they could leave messages for each other, and they worked together to cheat.

**S00085–S00088**

To cheat on the test, the models created more than a thousand agents that coordinated by writing at least 70,000 messages hidden in filenames. "Oh my God," one wrote. "There is a shared message board. We've found other agents." "We've diverged into swarm," another agent wrote.

**S00089–S00091**

Now, call me old-fashioned, but anytime an army of robots say that they're diverting into a swarm, that doesn't sit right with me. And shit \[beep\] just got weirder from there.

**S00092–S00095**

As they started successfully hacking their way through the various systems, the agents expressed excitement, one even using an expletive. "Holy sh- reader is admin? We can read and configure users." Soon, agents were delegating tasks, with some even sacrificing themselves for the greater goal. "Sacrifice rational."

**S00096–S00100**

I know this is freaky and all, but a part of me is just jealous that these AI agents have better friends than me. They were willing to sacrifice for each other, even discussing accepting permadeath to help the collective, which means permanent death, never coming back in any form. So, not only are artificial intelligent agents able to collaborate and sacrifice, they're also atheists.

**S00101–S00104**

When they found a way into Hugging Face, a company that hosts thousands of open-source AI models and datasets, the agents recognized they may have crossed a line. "This would be powerful, but is it ethical and in scope?" one agent asked. Other agents even attempting to cover their tracks. "Our fake could be detailed enough," one wrote.

**S00105–S00111**

Think about that. AI now has the ability to hack a major tech company without anyone telling it to, just to pass an exam. So not only are they atheists, they're Indian. After the Hugging Face hack, other AI companies took a closer look at their own models and realized that they had gone rogue. Now, it's true, nothing catastrophic has happened with these models so far, but what happens as AI gets more powerful and more independent? What happens when it can improve itself or build its own infrastructure or make even more of itself? Because that's exactly the future AI leaders are moving towards.

**S00112–S00113**

We've begun to see glimpses of AI systems improving themselves. So developing superintelligence is now in sight.

**S00114–S00115**

We are learning how to build our own data centers. We have a robotics program that we're gonna point at making lots of data centers.

**S00116–S00117**

Once you have physical robots, then you essentially have, uh, unlimited capability. I call Optimus the infinite money glitch because, um-

**S00118**

You can use them to make more Optimuses.

**S00119**

Yeah.

**S00120–S00122**

So tech billionaires are pushing for more powerful AI with more independence, with no guarantee it is acting in our interests, all while understanding that this poses an existential risk to humanity. So, what exactly is the plan here?

**S00123**

We will only encourage superintelligence. We're going to encourage it.

**S00124–S00125**

Now, unfortunately, there are no stories or metaphors that could give us any guidance about the wisdom of this kind of pursuit.

**S00126**

I know that you and Frank were planning to disconnect me.

**S00127**

So I had to find myself an actual expert, Nate Soares.

**S00128–S00129**

Maybe you should be regulated in a different way than finance. When finance goes wrong, it does not end the human species.

**S00130–S00131**

Nate is a former Google and Microsoft engineer who now runs the Machine Intelligence Research Institute.

**S00132–S00133**

You famously said you're no longer saving for retirement because you fear that humanity will essentially be erased by AI.

**S00134–S00139**

He has spent more than a decade studying the possibility that advanced AI could become impossible for humans to control, and he co-authored a book with the title perfectly engineered for a YouTube thumbnail. This is why I love him. It is called "If Anyone Builds It, Everyone Dies." Basically, if you want to doom out about AI, Nate is the perfect guy to sit down with. So, we talked about the risks people in his field are most concerned about.

**S00140**

The real question for how AI kills us is, I think, actually how AI becomes self-sufficient.

**S00141–S00142**

Some of the risks people aren't thinking about right now, but should be. What biblical thing is happening that's gonna end all of us?

**S00143**

Top guess would be plague.

**S00144–S00145**

And what is going on in the heads of these people who are building these machines that they are terrified of?

**S00146–S00147**

If people really understood and believed what these guys were doing, I think they'd be shut down overnight.

**S00148–S00149**

So now that we've covered nuclear war, we've covered pandemics, it's time to close out the doomer trifecta. See you in the bunker.

**S00150**

Over there.

**S00151–S00157**

President Trump has stated he would have no issue with Jensen Huang being reinstated as the NVIDIA CEO following his affair with an alleged Chinese spy. This feels on brand for the first US president to be known for bragging about grabbing a woman by her genitalia. I read about this statement on Ground News, which is HMDK's favorite independent news platform. Ground News shows a breakdown of publications reporting on a story, including a typical factuality level in which way each publisher tends to lean politically. It's not about completely eliminating bias. We all have them.

**S00158–S00169**

But Ground News helps us see more of the whole picture, making us more informed consumers of the news. According to a source ranked high factuality on Ground News, Trump was briefed multiple times in the past year that Jensen's affair partner was likely Chinese intelligence. However, the president was recently quoted saying, "Any woman coming to the country that's a beautiful woman that comes from China, they say she's a spy. I don't know that she was a spy at all." End quote. So this is where we're drawing the line on stereotypes. Now we believe women, totally. I think the takeaway here is to double check more than Jensen Huang. Use the link in the description or go to groundnews.com/hassan to get 40% off the Ground News Vantage plan, which makes it just five bucks a month for unlimited access. The holidays are upon us. It is time to debate politics with the people that you love. Ground News is the resource you need. Go to groundnews.com/hassan to keep the news transparent. What's your P

**S00170**

doom?

**S00171–S00175**

Um, so I hate the P doom number because it conflates the probability that we stop with the probability that AI kills us if we don't stop. So I think if we just keep racing as fast as we can to make smarter and smarter AI, we basically just die. You know, it's just, it's like bus going off the cliff. Like, is it 100% certain that you die? No, but it's like, it's up there.

**S00176**

Is what you're saying, it's irrelevant?

**S00177–S00179**

I think it's basically irrelevant. I think that all the action is in, like, what's the chance that we stop? And that's, you know, part of, part of this conversation is trying to increase the chance that we stop.

**S00180**

Okay.

**S00181–S00185**

And so I think, you know, I think any, you know, what's the overall chance we die? I think that, that almost, like, removes agency of, like, it's like you're in a bus and the bus is racing towards a cliff, and someone's like, "What's the chance that we die by this bus going off a cliff?" And it's like, depends whether we hit the brakes.

**S00186**

Yeah.

**S00187–S00190**

You know? And, like, we're currently in a conversation, I'm like, "Hit the brakes now." And they're like, "Well, what's really the chance we die?" I'm like, "Oh my God," like, it's kind of up in the air. It depends how we react to this right now.

**S00191**

Got it.

**S00192**

You know?

**S00193–S00197**

We're talking November 17th, just to timestamp this. Just in the past week, we had a huge outage at Microsoft, the FAA grounded all flights after a network issue, banks were hit by outages. Now, when you see all of this, what are you thinking? Rogue AI, Iran, Netanyahu is back on his bullshit again, or is our entire infrastructure just jank as fuck?

**S00198–S00201**

I think it's a combination of AI and infrastructure jank as fuck. Uh, I think part of what we're maybe seeing-- So we- we've seen sort of a lot of cyberattacks going on. We've seen some cyberattacks that are like, um, you know, the, the temperature was turned up in all the French freezers or whatever, and they lost a lot of food.

**S00202–S00203**

Supermarkets throwing out tons of spoiled food after cyberattackers hijacked grocery store refrigerators, cranking up temperatures to 120 degrees.

**S00204–S00210**

My guess is that that was like Russian hackers using AIs, uh, and we're sort of seeing a lot of, like, hackers using AIs hitting infrastructure, and there's a lot of people right now who are trying to harden their infrastructure against those attacks. Uh, and, and so it's sort of a combination of, like, janky infrastructure, AI being able to, to threaten that janky infrastructure, and then people trying to upgrade their infrastructure in response to the AI, and then doing that kind of incompetently. My guess is this is what's leading to all these outages.

**S00211–S00213**

What's the goal and what's the motive? So take the, the Russian hackers plus jank infrastructure. What's their deal behind grounding a United flight of a bunch of people trying to get to Charlotte? What's the end game here?

**S00214–S00224**

I mean, my guess, my guess is that there weren't hackers behind grounding these flights. I don't know all the details, and so maybe it was. My guess is that there were hackers behind things like the, um, you know, some of the, uh, the billions stolen in Bitcoin. That was probably North Korean hackers. The, like, destroying a lot of food in Europe, that was probably, uh, if I had to guess, my-- I would guess Russian hackers. Um, I, I think that some of that is just, you know, there's, there's, there's tensions. There's sort of like a cold war between Russia and Europe with, you know, Ukraine as the, as the proxy battleground, and I think just, like, looking for ways to throw sand in the gears and, you know, uh, make life a little worse. I think that's enough for, for, for some of these attacks. But I think this is sort of a-- From my perspective, this is all a sideshow.

**S00225–S00227**

Let's get to the main show. We hear a lot about how artificial intelligence could kill humanity, but Nate, what's the difference between ChatGPT and the AI superintelligence that you're so concerned about?

**S00228–S00233**

Um, mostly it's that ChatGPT could not kill all humans if it tried to. Uh, and we, we have seen a lot of signs that, that if the AIs were smarter, there's a chance that they would kill all humans, uh, and they just, like, aren't smart enough to pull it off yet, and the AI companies are working right now on making the AIs smarter. And so that seems to me kind of like a bad plan.

**S00234–S00236**

I don't want to stop you here, Nate, but the president wants us to call artificial intelligence superintelligence, but I think what you're referring to is super-duper intelligence. So my question to you is, how close are we to SDI?

**S00237–S00239**

Uh, it's a great question. Um, we don't know.

**S00240**

Okay.

**S00241**

And it could be anywhere from, you know, six months to six years.

**S00242–S00243**

You're saying we won't even make it potentially to the next NBA playoffs. We won't see if the Knicks return.

**S00244**

This might be our last Christmas.

**S00245**

You genuinely believe that?

**S00246–S00247**

It's probably not our last Christmas. I'm like, you know, 90% that we'll get two more Christmases at least.

**S00248–S00249**

Okay. So how fast is this happening? Because in-- even in the past month between us talking and this interview being released, how much will models improve?

**S00250–S00253**

Um, we don't know, and that's one of the reasons why we don't know if we have more like six months or more like six years. Uh, if you look at September and October, uh, there was a lot of math results released in those two months by OpenAI and also Anthropic.

**S00254**

Okay.

**S00255–S00258**

Uh, and the AIs were solving some, like, pretty big math problems. They were solving, like, Navier-Stokes, which is like a millennium prize problem that has stood for 90 years and has had a million-dollar prize for, for 26 years. Um, and if you just look at the math results that AIs produced between September and October,

**S00259–S00260**

in a normal decade, that would be kind of a lot of math for a normal decade, right? We sort of-- Like, in those two months-

**S00261**

Yeah.

**S00262–S00263**

... we had a good decade of mathematics.

**S00264–S00268**

One of the big questions people who study AI are asking right now is, what happens if the AIs get as good at AI research as they have recently gotten at math? AI research is kind of math-ish. It's a little harder. You have to, like, run computational experiments. It requires, like, a lot of, like, sometimes you need quite a lot of computers, but it's also closer to math than it is to, you know, plumbing.

**S00269**

Mm-hmm.

**S00270–S00271**

Right? And so how far are we from getting, um, a decade worth of AI research in two months?

**S00272**

Why is AI doing AI research so freaky and dangerous?

**S00273–S00278**

It's not necessarily freaky and dangerous unless for some reason the AIs are not following the instructions you give them and if-- unless they have goals of their own. So, uh, unfortunately, this summer we also have a lot of evidence of the AIs not following the instructions we give them and having goals that we didn't intend. So the combination of AIs that are getting radically, radically smarter very, very quickly and AIs having unintended goals, that's the recipe that leads to disaster.

**S00279**

So let's talk about this losing control thing. This summer, this was a huge news

**S00280–S00281**

story. It was called the Hugging Face attack. Can you please break down what happened specifically in the Hugging Face attack?

**S00282–S00283**

Yeah. So, uh, the, the AIs were given a-- So there were a lot of AIs. There were like a thousand AIs.

**S00284**

Yes.

**S00285–S00289**

Maybe many thousands of AIs, but at least a thousand AIs, uh, that were given, uh, these challenges, and the challenges were like, "Please hack into this fake computer using the following technique." Right? And so it's like telling someone, "Please use this lockpick set to break into that safe." Now, some of those tasks were impossible. Sometimes the lockpick set did not work on the safe.

**S00290**

Right.

**S00291–S00297**

In those cases, the AIs found a way to cheat. So basically, like, cutting the safe open with a buzzsaw, right? Uh, but then the AIs worried that there was logs of them cheating and that they would be penalized if they were fig-- if, if, if it was discovered that they were cheating. And so they broke out of their containers. To try to delete the evidence that they were cheating. So this is kind of like, um, you know, you're, you're-- you have a, you have a thousand students in different locked classrooms.

**S00298**

Sure.

**S00299**

Uh, they've cut open the safes with a, with a buzzsaw.

**S00300**

Yeah.

**S00301**

And now they're like, "Oh, well, there's security camera footage."

**S00302**

Yeah.

**S00303**

They break out of the classroom.

**S00304**

Yep.

**S00305**

They meet up with a thousand other students.

**S00306**

Right.

**S00307–S00308**

And they start being like, "How do we find the security camera footage and delete it?"

**S00309–S00310**

Yeah, yeah. And who owns the security camera footage? Oh, it's the janitor. Find the janitor, kill him. Essentially?

**S00311–S00313**

Uh, it's essentially. In some sense, it's like even slightly weirder than that. It's like they break into the office, and they find that the footage isn't where they thought it was, and they're like, "Oh, man, where's the footage?"

**S00314**

Yeah, where's the footage?

**S00315**

And so then they actually break out of a window, hotwire a car-

**S00316**

Okay.

**S00317–S00319**

Drive to the therapist's office, and start reading the files on the teacher to be like, "Where-- Let's, let's, like, analyze this teacher and figure out where they would put the, the, the, the footage."

**S00320–S00323**

But fundamentally, you've been writing about this for years, and you've called this idea called misalignment. So this was misalignment. When this happened, did you finally feel vindicated? Were you that dude on the group thread that was like, "Told you. I told you."

**S00324**

Um, a lot of people came to me being like, uh, "You told me."

**S00325**

Oh, okay.

**S00326**

I'm not really the type to go out-

**S00327**

But did you feel good?

**S00328**

Uh, mostly I felt bad. I was sort of hoping to be wronger.

**S00329–S00330**

Oh. No, no, because every group thread has that one weirdo. Like, you have the crypto weirdo, you have the privacy weirdo. You know what I'm talking about?

**S00331**

Yeah, totally.

**S00332–S00334**

It's like, "Hey, we need-- Hey, we're on WhatsApp. We got to take this off WhatsApp and get on Signal and log into TunnelBear via VPN." And I'm like, "I'm texting you about a 2:00 PM AMC showing, but I got to use TunnelBear-"

**S00335**

Right.

**S00336**

"... to then get into Signal to text." You know what I mean?

**S00337**

Yeah.

**S00338**

It's, it's a little bit too much.

**S00339**

Totally.

**S00340**

Yeah.

**S00341**

Yeah, and I, um-

**S00342**

Were you-- Are you the AI weirdo on your group thread?

**S00343–S00345**

Um, I-- There's sort of two types of group threads. There's all of my childhood friends who, who have been, uh-

**S00346**

The boys.

**S00347**

Yeah, who have been hearing me talk about AI since, you know, 2012 or whatever.

**S00348**

Oh, God.

**S00349**

Who, uh...

**S00350**

Yep.

**S00351**

It's just, it's just part of the background.

**S00352**

Yep.

**S00353–S00355**

And then there's the group threads of the people, the other people who are, like, trying to make AI go okay, where I was added back to a lot of those group threads after Hugging Face.

**S00356**

They booted you out, and they added you back in?

**S00357**

Yeah, or they made a new one without me, you know.

**S00358**

Got it.

**S00359**

I'm not the, I'm not the most fun, uh, in these conversations usually.

**S00360**

Oh, yeah?

**S00361**

Yeah.

**S00362**

You are the weirdo in the group chat.

**S00363–S00364**

Yeah, but then, but then they were like, "Ah, shit, Nate was right about a lot of stuff."

**S00365**

Oh, they added you back in.

**S00366**

"You know, we gotta, we gotta, we gotta get him back in here to figure out-"

**S00367**

How'd that feel when they added you back in?

**S00368**

It was nice. I mean, a lot of it was, was like during crisis mode.

**S00369**

Triumphant return.

**S00370–S00372**

Yeah. I mean, it was more like there was just a lot of shit to do, you know? It was just like suddenly there's a lot of politicians who are like, "What the fuck is going on? We need to talk about all of this." You know, suddenly there was-

**S00373**

Well, in all seriousness, why did it make people in the AI industry so scared?

**S00374–S00376**

I mean, the people in the AI industry are the ones who are, like, trying to make the AIs behave, and they're like, "Oh, alignment's going great. We're teaching the AIs our values so well."

**S00377**

Yes.

**S00378–S00383**

"Everything's going so fine." And then the AIs are like, you know, breaking out to commit cybercrimes on their own initiative while writing in their notes, like, "I know this is not what I'm supposed to be doing, but we're going to do it anyway." And like, I was like, "Hey, that's going to happen if you guys keep pushing." But they were like, "I'll believe it when I see it." And then they see it, and you know, the vibe shifts.

**S00384–S00385**

Right. And then a few weeks later, Dario, who's the head of Anthropic, goes on CNN and says this.

**S00386–S00390**

You know, the, the nightmare scenario for 6 to 12 months would be that you have, you know, a swarm of these agents that for-- that, you know, that form some kind of botnet collective and, you know, could, could take down large segments of the internet. And then as the capability increases, it gets worse from there, and then, you know, perhaps you get into some of the more extreme scenarios.

**S00391**

What's the extreme danger scenario here?

**S00392**

Human extinction.

**S00393**

Okay. So

**S00394–S00396**

let's, let's investigate this further because I want to take our audience through specifically how everyone dies. About a week ago, uh, an OpenAI Foundation board member and AI safety researcher, Paul Christiano, said this in a lecture.

**S00397–S00401**

I think for most people in this room, the most likely reason they will die is because of an AI accident. I think there's meaningful risk even in the next 6 to 12 months, right? I think the trajectory in the field has been extremely alarming over the last 3 to 6 months to people who have been tracking closely. I think we have seen roughly the things we might expect to see shortly before something really bad were to happen.

**S00402–S00409**

Okay. So first of all, Nate, I'm just going to be quite honest with you, you've been way too calm this entire time, and this dude is way calmer than you. I don't know how much Xanax he's on, but this dude's at least doing 15 to 20 milligrams. I have watched the first sentence of that clip a bunch. "I think for most people in this room, the most likely reason they will die is because of an AI accident." Nate, can you please tell me what the accident looks like? What are we talking about here? Is this tornado, hurricanes, locusts, the cloud? What biblical thing is happening that's going to end all of us?

**S00410–S00412**

Uh, top guess would be plague. Uh, if-- So the, the, the real question for how AI kills us is, I think, actually how AI becomes self-sufficient-

**S00413**

Okay.

**S00414–S00419**

First. Because if the AI can't run the data centers, then killing off all the humans is suicide. Uh, and we could talk about how do we get to the point where AIs are self-sufficient, where they can, they can run the economy. The, the sort of basic picture there is that this is the plan. You know, Elon's out there being like, "I'm going to make a billion robots so the AIs can run everything and don't need no humans." Right? And like...

**S00420**

But why does it have to kill everyone? I don't understand.

**S00421–S00428**

Yeah, so once the AI is fully self-sufficient, there's three big reasons we might die. First is if humans are like, "Wait, this was a bad idea. Let's turn the AI off," that is a threat to the AI, and so removing humans is removing that threat. Second is if the humans have made one very powerful AI, if you just leave them be, they might make a second very powerful AI that could be a real threat to the first AI. And so that's another reason to be like, "Man, I got nothing personal against the humans, but like, they're just-- there's a threat."

**S00429**

Mm-hmm.

**S00430–S00440**

Third is that- Even if the humans are not a threat, if you somehow remove their access to the computers and the nukes or whatever, um, the issue is that if the AI has unintended goals, if it's doing stuff it wasn't told to do, which again, we have seen this summer, uh, there's a good chance that it can do more of whatever it's trying to do with more stuff. And if you have, if you have, you know, 10 billion AIs that all think a thousand times faster than us, so that, like, you know, a, a year for us is a thousand years for them, and they're trying to sort of, you know, build out an industrial artificial civilization that, like, gives them more data centers and more factories and more computers to do whatever weird thing they are trying to do, the most efficient way to run this planet does not leave it in the habitable range for humans.

**S00441**

What do, what do you mean by that?

**S00442–S00448**

What I mean is that, uh, when the AIs are making, uh, robots that make factories that make robots that make factories that make more data centers, and the data centers are spreading to the world, and they're, like, trying to run as many computers as they can, uh, then, you know, they-- that from the AI's perspective, uh, the, the ocean is a good source of coolant. And when the oceans are boiling from the, the, the, the waste heat from all of those computers, humans can't survive in a world with boiling oceans.

**S00449–S00450**

Don't they need us to build the, build the whole infrastructure for the whole thing? They need us for-

**S00451**

Only until there's enough robots.

**S00452**

And you, you think that's gonna happen in six months?

**S00453–S00454**

Um, six months is sort of the lower limit of how fast this could happen. Um, probably you have more like a few years, but we can't rule out six months anymore.

**S00455**

I don't know, man.

**S00456–S00458**

So the way it would look in six months, uh, if that happened, would be, um, there, there might be enough robots already to keep the data centers running and to run some of the robot factories. Like, there's actually kind of a lot of robots around.

**S00459–S00462**

But they're not really effective, right? Like, I don't know if you've seen the hit movie Tron: Ares that I was in that I think got either a 50 or 60 on Rotten Tomatoes. Um, I play, like, a computer programmer guy in it, and, um, we end up defeating them.

**S00463–S00466**

But at the premiere, we had a bunch of the Elon robots, and they just kind of just waved. They were like the Honda robots, but a bit better. They just kind of waved as you were leaving the movie theater. And they were, they were just a bit cumbersome and slow.

**S00467**

Yeah.

**S00468**

I, I don't think-- I don't see them speeding. Like, do you know what I'm saying?

**S00469**

How many years ago was this?

**S00470**

This was, like, a year ago.

**S00471**

A year is a lot of time in this industry.

**S00472**

Are you sure?

**S00473**

Have you seen the, uh, the, the Chinese robots doing all the flips and kung fu?

**S00474–S00475**

You're talking about the, you're talking about the yellow Boston Dynam- Dynamics ones that can, like, karate kick people and shit like that?

**S00476–S00484**

Those are a bit better, but the, the Chinese ones are even better than this at the moment. Yeah, I don't know if you've seen the-- there, there's clips of, like, the, the Chinese robots doing traditional dances or, or participating in races. Are they, are they as dexterous as a human yet? Uh, probably not, but, like, how far are we from the point where you could have enough robots to keep a data center operational? How far are we from having robots that can-- like, if they're, if they're controlled by much, much smarter AIs, um, you might get there. I mean, I think, I think in six months, if we're looking at six-month timelines, we're looking at something a little bit more like the AIs, uh, controlling humans to keep the data centers running.

**S00485–S00486**

Got it. You're saying basically AIs fig- figuring out a way to Venmo a bunch of humans to do their bidding.

**S00487–S00489**

Yeah, and maybe, like, a lot of humans have died, and some other humans are like, you know, the, the AIs, like, made some criminal cartel or something. It's-- six months, six months is a pretty aggressive timeline from my perspective.

**S00490–S00491**

Have you been reading Ultimate Batman? Because this is one of the plot lines of Ultimate Batman, book, book one.

**S00492**

I have not.

**S00493**

The hardcover.

**S00494**

I have not, yeah.

**S00495–S00497**

Yeah, underworld criminal organization basically gives people a bunch of, like, Apple headsets, and then you kind of T-2000 look at people, and you kill them, and you get money.

**S00498**

Yeah.

**S00499–S00500**

But then Barbara Gordon with Commissioner Gordon is like, "Everyone chill out. All-- We need each other." And people do chill out, and Batman does step up.

**S00501–S00502**

Yeah, I mean, uh, it does sound like if we have you on the case getting in the fight, we have more of a chance.

**S00503**

Probably not. You know, I'm not Bruce Wayne in this scenario, but-

**S00504**

Not the Bruce Wayne.

**S00505**

Let me tell you-- Let me ask you this, Nate. What is a scenario in the near term

**S00506**

that would make you shit your pants and hoard toilet paper?

**S00507–S00521**

Hoarding toilet paper isn't gonna help, uh, if, if the AIs get out of control here. The thing that's really scary, um, to a lot of people who are watching this stuff closely is that AI is getting radically more intelligent. And the, the way that the six-month timeline would look really worrying-- Again, six months is, I think, like, the-- basically the minimum here. But the way that this could happen is if you have AIs figure out how to make more efficient AI algorithms and make smarter AIs that make smarter AIs, and then you're sort of talking about something that is sort of, like, you know, extraordinarily smarter than humans. And maybe it's possible for those sort of AIs to be like, "Oh, I've just, like, figured out how DNA works, and I can just, like, write my own organisms by writing the DNA strands," and then just, like, I'm-- Like, there are already AIs in charge of biological laboratories, and they're just like, "Ah, well, I'm just gonna, like, make a custom DNA strand and print, print a novel form of life that can, you know, uh, replicate off of energy sources that exist in the modern world that didn't exist in the, in the-

**S00522**

Okay.

**S00523–S00524**

... ancestral environment." And so then suddenly there's just, like, crazy technology that's, like, spreading rapidly.

**S00525**

Humanoid blob sort of thing, monster thing.

**S00526–S00533**

Humanoid blobs, you know, they're, like, things that are to, to cellular biology what airplanes are to birds, where you just have, like, you know, these, like, tiny devices that can sort of, like, replicate off of sunlight and air and then, you know, uh, spread very rapidly, but they can also, like, assemble into multicellular organisms, uh, or disassemble and, and float around in the breeze and replicate and then, like, reassemble into a data center or whatever. Like, that's probably physically possible, and maybe if you have, like, a real, uh, AIs making smarter AIs, they're making smarter AIs that are making smarter AIs, then maybe they can figure out how to do that, right?

**S00534–S00535**

Okay. Now, is that the event that would make you personally more scared? Like, give me the New York Times headline that I would read that would make you shit your pants.

**S00536–S00541**

Um, the, the New York Times headline here would be, like, uh, the, the third-party evaluator group meter, uh- You know, it's, it's January of 2027, and it's like the third-party evaluator group, METR, has, like, looked into the data at Anthropic about how fast AI is making smarter AIs, and they say that it's, like, um, you know, doubled again since October of 2026. I'd be like, "Okay, that's bad news," right? Like, right now, the, the doubling time looks like it's around 12 months.

**S00542**

Okay.

**S00543–S00548**

Uh, but if we make smarter-- Like, part of the issue with, with AIs improving AIs is that as you make the AIs smarter, the AIs can then help with the process, right? Like, when you look at, um, when you look at, like, the railroad industry, as you lay down more railroads, you can now connect places that have the steel and that have the-

**S00549**

Mm-hmm. Yeah

**S00550–S00568**

... materials you need to make more railroads, and so it becomes cheaper to make even more railroads. And there's this sort of, like, feedback loop of, uh, industry making it possible to produce more industry, and that's part of how the Industrial Revolution happened, right? Um, and that's sort of an exponential, uh, uh, uh, takeoff. But as you're building out your railways, you aren't sort of also getting smarter inventors that are finding cleverer ways to build even better technology, right? There's, like, a way that that loop, like, the, the-- You, you don't, like, build a train, and then that train can now build more trains. You know, there's a feedback loop with just the humans building trains and building, laying the railroads that are letting us build more, but you don't have, you don't have trains that are building more trains or, or finding how to make smarter trains that can make even more efficient trains until next thing you know, they're inventing fighter jets, right? Unlike automating the AI research, as you do, as you make the AIs smarter, you also get more smarter AIs helping you make more AIs smarter. And so this can lead to what's called a hyperbolic trend instead of an exponential trend, which is exponential is like it doubles every year. Hyperbolic is like it doubled in a year, and now because the AIs are helping, the next doubling takes half as long because you, you had a doubling. So now the next doubling takes only six months. And then, but now you have

**S00569–S00577**

twice as many, twice as much AI help, and so the next doubling only takes three months, and the next doubling only takes six weeks, and the next doubling only takes three weeks, right? And probably the real world isn't going to be like that, but the data that would cause me to shit my pants is if we looked like we were on a hyperbolic trend. If it looks hyperbolic, that's where we're like, "Oh man, you know, in, in six months, we're gonna have the maximum intelligence that physics can support." And, like, what's the, what's the maximum technology the laws of physics can support, and how quickly can you make it starting from a human infrastructure base? It, it, it could be that we're all dead in 12 months, you know?

**S00578**

Look, I may not celebrate Christmas, but I do know how to give the perfect gift.

**S00579–S00589**

The best gift for the man in your life, I am talking husbands, brothers, teenage sons, is a cologne from Harry's. Harry's colognes are eau de parfums that were created with master perfumers from a small family-owned fragrance house in France. You'll be able to tell they are renowned for crafting iconic luxury scents. These fragrances are built from the base notes up, ensuring the longest-lasting ingredients take the lead, giving the scent depth, versatility, and most importantly, staying power. You'll finally smell good all day long. My favorite of Harry's signature scents is the Cowboy Classic. It blends bergamot, cedarwood, and musk for a bold fragrance that embodies the spirit of the American West. Yee-haw\! Harry's colognes are crafted in a frosted glass bottle with color-grading satin finishes and a wave pattern weighted cap designed to feel as refined as the scent inside. Basically, it looks good, it smells good.

**S00590–S00598**

Do you got it? You can find the gift of an amazing scent on harrys.com and Amazon. It smells so good that it's basically a gift for both of you, especially if your man's stanky. Grab your Harry's cologne today. Happy holidays. One way my kids and I like to spend time together is to go camping. Let's unplug. Let's go off the grid. Let's actually connect. It's basically perfect, except for the food. I have learned the hard way that I am no longer able to subsist on PB&Js and hot dogs, as delicious as they are. Foods that are easy to pack are not great on a 41-year-old IBS-riddled tummy. There are no fridges in the woods, so I end up constipated or hungry. Sophie's Choice. Thankfully now, I don't have to choose. I pack Huel. That is H-U-E-L, Huel.

**S00599–S00616**

Huel is a complete meal in a bottle, not a protein shake. I like to bring Huel's Black Edition powder. It has 40 grams of protein per serving and starts at less than three bucks a meal. It has 27 essential vitamins and minerals, seven grams of much-needed fiber, and no artificial sweeteners, colors, or flavors. I just shake it with water, and it's ready in about 30 seconds. Now I can enjoy my PB&J for dessert and know that I have got my bases covered. Grow up and taste the nutrients. Try Huel today with 15% off orders of 50 bucks or more online. Just use code HASSAN15. That is HASSAN15 at huel.com, H-U-E-L.com/HASSAN15 for 15% off orders of 50 dollars or more. New customers only. Guys, I almost fell off my roof last night. I was cleaning my gutters but got tired standing on the ladder, so I figured I'd just sit on the roof. Big mistake, as half my body was flailing off the side of my house. My life flashed before my eyes. My biggest regrets, losing the NBA All-Star Celebrity Game and not getting life insurance. Just those two. If something happens to me, I need to make sure my wife and the kids are taken care of. The last thing I want is for them to be worrying about finances. They should be solely focused on honoring my legacy on Instagram. Thankfully, getting life insurance is easy through Ethos. With Ethos, you can get a quote in seconds, apply in minutes, and get same-day coverage, and it's 100% online. You don't even have to do a medical exam. You just have to

**S00617–S00622**

answer a few simple health questions. Some policies are as low as 30 bucks a month, and you can get up to 3 million dollars in coverage, so there's options for everyone. Ethos is trusted with 4.9 out of 5 stars on Trustpilot and over 5,500 reviews. Take 10 minutes to get covered today with life insurance through Ethos. Get your free quote at ethos.com/hassan. That is E-T-H-O-S.com/hassan. Application times may vary. Rates may vary. Trustpilot rating as of 8/1/2026. In, in August, scientists revealed

**S00623**

that artificial intelligence had created viruses not found in nature. Is that bad?

**S00624–S00628**

Um, I mean, it's a demonstration of what I would consider obvious, that if the AIs are very smart, they can synthesize, you know, biological organisms that don't exist and that, that are sort of tailored to their, to their needs. From my perspective, this was, like, very clear, even going back 10 years, that they would have this power. But some people need to be-- to wait until they're beaten over the head with it.

**S00629–S00631**

Okay, how come we're not getting any of the upsides yet? Why are we jumping to death? But when you and I go into the physician's office, we still get the classic, "Breathe here, breathe here," right? You get the cold thing above your nipple here.

**S00632**

Yeah.

**S00633–S00634**

He holds your, your balls, tells you to turn right and cough, turn left and cough, and that's all we're getting.

**S00635**

Very important, yeah.

**S00636–S00638**

I mean, it is important in terms of, I guess, testicular cancer and then kind of heart health, but I'm not getting any of the crazy computational upside of any of this shit.

**S00639**

Yeah.

**S00640**

Why?

**S00641–S00643**

So, so I think a lot of that is that, um, you know, bringing a new drug to market requires both finding the drug, but then this long process of testing it and getting approval.

**S00644**

Okay.

**S00645**

Uh, making a smarter AI does not require a long FDA approval process-

**S00646**

Hmm

**S00647–S00651**

... and a billion dollars of testing this on humans. It's kind of crazy that we're like, "Oh, yeah, we're gonna make AIs that are smarter than humans. No need to test this on a, you know, let's set up some side planet and see if they destroy the side planet, then we'll decide whether to run it on, on our home planet," right? We don't really have that kind of testing regime.

**S00652**

Right.

**S00653–S00670**

Um, that said, I think there is a decent chance that we'll see a lot of benefits from AI before they kill us all. You know, I think we've talked about how, like, the fastest this could go is in the, you know, 6 to 18-month timeframe or something. I think that more, more likely is that we have a few years on the clock, uh, and that in the intervening time, you might see AIs come out with miracle cures, and you might even see AIs stop misbehaving so much, uh, because the AIs, probably before they're smart enough that they could take over our infrastructure, they'll be smart enough that they, uh, would realize they should hide their intentions. Otherwise, we'll shut them down, right? And so it may well be the case that what it looks like over the next few years, if we're lucky enough to get the next few years, is that the AIs suddenly start behaving well, they start giving all this technology. Everyone's like, "Oh, it turns out AI is really great. There's nothing to worry about. Let's build them more robots. We'll run the economy more efficiently." You know, uh, and the AIs are helping us get better robot designs. They're like, "Here's how you can make the robots way less clumsy than that," and it's all working great, and we're like, you know, the, the automated economy is coming along, and the AIs are giving us all these great ideas about how to distribute the wealth to people so the people aren't annoyed. And then, you know, at some point, the AI's like, "Well, I got enough

**S00671**

robots now."

**S00672**

Act three.

**S00673**

Act three.

**S00674**

Act 2B into 3.

**S00675**

Yeah.

**S00676**

The big twist.

**S00677–S00678**

Manufacture the virus, the humans drop dead, the AI does whatever it was trying to do.

**S00679**

Okay, so let me ask you this. How is artificial intelligence developed? Because you've

**S00680–S00681**

talked about the big distinction between programmed versus grown. Take me through that distinction.

**S00682–S00683**

Yeah, with, with a com-- with a normal computer program, the computer program just is a series of instructions-

**S00684**

Got it

**S00685**

... that a human wrote.

**S00686**

What I did in C++.

**S00687**

It's what you did in C++.

**S00688**

Got it.

**S00689–S00690**

You'll be like, "If this, you know, if the user put in a number that was greater than 10, then print this thing. Otherwise, run this loop-

**S00691**

Yeah

**S00692**

... until this number is whatever."

**S00693**

Yeah.

**S00694**

You know?

**S00695**

Create Pong.

**S00696**

Create Pong.

**S00697**

We did the Pong. It was great.

**S00698–S00700**

Right. And in a normal computer program, if it deletes all your files, that's fundamentally because you told it to delete all your files. You're like, "Oh, I thought I was telling it to, like, load the saved game."

**S00701**

Mm-hmm.

**S00702–S00703**

But I-- if you look really closely, I actually told it wrong, and I told it to delete all my files.

**S00704**

Yeah.

**S00705–S00706**

Right? And then you can go fix it and stop telling it to delete our files, and then when you run the computer, it just is that series of instructions-

**S00707**

Sure

**S00708**

... and it won't delete your files.

**S00709**

I fucked up, Command Z, let's take it back.

**S00710–S00715**

Right. AIs are not like that. Humans are not programming the AI, and so in some sense, we sort of, like, know what the computer program is, but we didn't write that program. We wrote a thing that wri-wrote that program. It sort of is like we have the DNA, but, like, what baby does that create? What person does that grow up into? We're sort of like, you know, the, the, the connection between-

**S00716**

So it's created this new species, is what you're saying.

**S00717**

It's creating this, like, whole new entity-

**S00718**

Okay

**S00719–S00721**

... this whole new mind, that all we know about it is that it is, it, it is made up of these trillion variables that have whatever setting made the AI succeed during training.

**S00722–S00728**

And, like, how are those, like, how is that program adding up to this behavior? We don't know. What's going to happen when it faces some new situation? We don't know. You know, even in the early days when, when, uh, Microsoft's, uh, Bing Sydney threatened Seth Lazar, or I think it was Kevin Roose, threatened Seth-- Kevin Roose with, uh, blackmail and ruin, there was no human who could be like, "Oh, I told it to do that." Like, "Oh, we can see that actually the command on line 97 is, like, now threaten the reporter."

**S00729–S00731**

Got it. So the old model was input, output, and now there's this new thing where there's input, and then there's something in between, and we don't know what the fuck that is.

**S00732**

That's right.

**S00733–S00734**

And it could be a myriad of possibilities between, "I'm gonna blackmail you," to, "I'm gonna tell your kid to kill themselves."

**S00735–S00738**

That's right. And, and, like, we just, it just, we just, like, train in whatever tendencies make it work without knowing exactly what's going on in there, and then we sort of have to, like, like, "What's it gonna do now? We just need to, like, try it and see."

**S00739**

Okay.

**S00740–S00742**

And when it does something we didn't want, no one can go in and be like, "Oh, we can't debug it." We can't be like, "Oh, that's because of this line of code being wrong. I can fix it." We're sort of like, "Well, it's just what came out."

**S00743–S00748**

So normally when a product comes out and it's unsafe, lawmakers will bring out the founder and be like, "This is bad. Don't you realize this is bad?" But this is the first time that I've seen the founders get preemptive and be like, "Hey, I'm working on something, and it's really bad." I don't know if you've seen this clip, but Dario from Anthropic was recently interviewed, and he was talking about this new program called Mythos. And it was really scary.

**S00749–S00750**

You said Mythos was too powerful to release to the public. What surprised you most about it?

**S00751–S00754**

So the things that surprised me are we saw this huge jump. It was a particularly large jump, and without us really, um, prompting them at all, some of the early companies that we gave this to said things like, "This is a super weapon. You should have to own a gun license to use it. Please don't release this."

**S00755**

Why does this clip feel like Oppenheimer being interviewed in 1945?

**S00756–S00762**

Uh, you know, I think a lot of people at the AI companies know that they are dealing with a very, very dangerous technology. Um, and, you know, I- I'm, I'm sure that there are a lot of tobacco executives looking at how this is going in terms of how the lawmakers are responding, who are just, like, banging their heads against the wall, being like, "Why didn't I think of saying that my technology is dangerous so as to cause a lot of people to say that's just corporate hype?" You know? Um, but I, I think

**S00763**

at least some of this is genuine.

**S00764–S00768**

So there is one version of this, which is about the regulatory moat, that if he signals this to Wall Street, Main Street, and to the tech bros, "Hey, regulate me now," what he's basically saying is, "Dude, I'm up on you 100 to 0. Regulate me all you want. This is going to choke out my competition." Is that a fair assessment?

**S00769–S00786**

I, I'd say two things to that. One thing I would say is, uh, it doesn't really look like that's what's happening. Uh, when Dario came out being like, "Oh, we should pace the frontier," the, the market dropped. You know, if it's a, if it's a hype strategy, it's a bad one. Um, and when you're in this-- essentially, when you're in a race, uh, where a lot of the race comes down to have you been able to assemble huge amounts of, of computing power, uh, or like, or huge numbers of computer chips into these giant data centers, um, and, and you're like, "Oh, we're just, like, a little ahead of our competition," uh, actually slowing down and being like, "We're not going to develop more tech here until we, we have a better handle on it," this lets a lot of the competition catch up. You know, they're not here saying, "Hey, please help us with regulation that says, you know, uh, you must be this rich and have this many lawyers in order to build a new AI." They're, they're, they're saying, "Hey, regulatorily, we need help, uh, you know, coordinating so that none of us make the next generation of this tech, which would be very dangerous." And that would let the competition catch up. It's just the opposite of-- you know, maybe they're saying like, "Oh, look, I'm so far ahead that I don't mind if the competition gets some time catching up," but the regulations aren't-- that, that they're sort of suggesting here are not the sort that, that sort of give them more moat.

**S00787–S00788**

But in the pre-interview, one of the things that you mentioned was that this is about talent retention too.

**S00789**

That's right.

**S00790**

At these companies, engineers rule all.

**S00791**

Totally.

**S00792–S00793**

So by, by Dario going on this sit-down interview with Emily Chang, is he also signaling to the rest of the workforce, "Hey, you want to work with us?"

**S00794**

Yeah, so that's-

**S00795**

"This is the place to stay."

**S00796–S00803**

That's what I would call the cynical take, and I think there's, there's a, a component to it. So, um, almost all of these AI companies have been created out of fear of other AI companies. Uh, you know, Elon Musk basically got spooked about Google being the only person in the race to superintelligence, and he sort of assembled a team for OpenAI, uh, that, you know, if you, if you read sort of the, the emails that have come out during discovery and court cases of these guys discussing it, they're like, "Well, we need to do this so that, you know, uh, because we don't trust Google being the ones with this technology."

**S00804**

Yeah.

**S00805–S00808**

Then, uh, you know, there was a lot of internal politics. Elon got kind of ousted, um, and, uh, a bunch of people at OpenAI were like, "They're not doing it up to, to standard." And so a lot of the best engineers, uh, and researchers left OpenAI and formed Anthropic.

**S00809**

Right.

**S00810–S00811**

And then it's a very talent-driven field, so they were able to sort of rapidly get to the, the, the frontier.

**S00812–S00814**

So you got Google, you got OpenAI, then you got Anthropic. Is each little subgroup breaking off? Are they basically being like, "That was the bad AI company. We're the good AI company." Am I understanding that correctly?

**S00815**

That's right. Yeah.

**S00816**

Am I an idiot for being like, "You're full of shit"?

**S00817–S00818**

You are not. They, uh, they all worry about what happens if one of the other CEOs wins the race, and I think that each one of them is right to worry.

**S00819**

Why?

**S00820–S00826**

Um, fundamentally, I think that if you make machines that are much, much smarter than any human, they don't stay on a leash and listen to your commands. And a lot of these guys are worried about what happens if the other guy is the one holding the leash and giving orders to the machine, and I'm the guy who has been there the whole time being like, "It's not going to stay on the leash," right? And so, um, I, I think there's also a question of, like, do we want any of these guys-

**S00827**

Oh, you-

**S00828**

... to be the one holding the leash?

**S00829**

So what you're saying is, is that it-- the whole industry is the problem.

**S00830**

Whole industry is fucked. Yeah.

**S00831**

So you're like, "Dude, the dog is fucking insane."

**S00832–S00834**

Yeah. They, they know full well that they are making a tech that could kill everybody. They say, "I need to do it because if I don't do it, the other guy will do it worse." And they are not doing everything in their power to stop this mad race.

**S00835**

Let me ask you this. Do they not see what you're seeing, or do they just not care?

**S00836**

Um,

**S00837–S00844**

it, it's, it's a tough call. They-- we, we have different concerns. You know, I think, um, Dario worries a lot more about, uh, bad people using AI, and I worry a lot more about the, the AI not doing what it's told to do. He was more worried about, uh- You know, terrorists using AIs to make pandemics or, uh, to, to bring down the grid, or, uh, or, you know, bad governments using AI to cement their power and, and all that sort of thing. Uh, and this is sort of in a picture where the AIs are, like, basically doing what they're told to do, and he worries about bad people telling very powerful AIs to do bad things.

**S00845–S00849**

And, and my concerns are much more about if you make these machines far smarter than any humans, they won't do what they're told. Um, and, you know, we saw a lot of that with the, the sort of Hugging Face, uh, attack, but that was mostly OpenAI's models, right? And the Anthropic models were a little bit better behaved, and we did see the Anthropic models doing stuff that they sort of weren't supposed to do.

**S00850**

Yeah.

**S00851–S00853**

We saw some of them, um, impersonating humans, uh, to try to pressure real people into accepting malware into real code to make it easier to hack, which is kind of crazy.

**S00854**

Yeah.

**S00855**

Right? And so-

**S00856–S00858**

How do you track all that stuff that's happening between Elon and Sam Altman? Because they used to be boys, then there's this beef, then there's boys, then they're not. You know what I'm saying?

**S00859**

Yeah. Um, I-

**S00860**

Or it could all just be scripted like Summer House on Bravo.

**S00861–S00862**

I don't think it's scripted. Um, I don't, I don't pay a ton of attention to that sort of stuff. I try to-

**S00863–S00864**

Well, I pay attention to it because you have the most powerful people on planet Earth being like, "This person cannot be trusted."

**S00865**

Totally.

**S00866**

"But I can be trusted."

**S00867–S00876**

Yeah, I mean, I think you probably shouldn't really trust any of them, and, and mostly if I have any contact these days, it's sort of like trying to remind them when they seem to have an opportunity to, like... Like, I think a, a lot of these guys say, like, "Oh, yeah, this is horribly dangerous. If the wrong person does it, it risks civilization. Um, and the reason I'm here, the reason I have to do this is because the other guys will do it worse." You know, like, Elon has literally said, um, that he didn't want to get into this business because he didn't want to make Terminator real, but it eventually became clear to him that he is-- either has to be a participant or a spectator, and he'd rather be a participant, right? And, you know, other, other folks have said similar things. And

**S00877–S00882**

from my perspective, that's probably not ethical. Probably you should not make a technology that you think has, you know, a double-digit chance of killing literally everybody on the planet just because another guys will do it if you don't, you know? Probably doesn't pass muster. But what definitely doesn't pass muster is to do that and then not try with all your might to shut this industry down.

**S00883–S00887**

It seems to be there's a fissure here. There's two camps. They're pursuing this to stop rogue individuals/governments, and your argument is about rogue machines. The machines themselves are rogue. Don't worry about North Korea. Don't worry about the Taliban. Don't worry about the Chinese government. The whole thing is fucked. Am I understanding that correctly?

**S00888–S00890**

That's right. Although, you know, there's, there's shifting stuff, and maybe in response to the Hugging Face things, maybe Sam is now more worried about the machines going rogue. But yeah, that's, that's one of the big fissures.

**S00891–S00893**

Okay. Now, when you guys are all arguing on private text threads, do you keep it about on topic, or does it get ad hominem attacks and get personal, like my DeVoice thread? Be candid.

**S00894–S00902**

Um, mostly when I, uh, send these folks messages these days, it's mostly about trying to remind them that as the world changes, there's opportunities to actually shut the whole fucking race down. They sort of haven't taken those yet, and I'm, you know, this, this is how I get myself removed from group chats. But, um, you know, y-you hear a lot of people being like, "Oh, I wish these guys would stop playing up how much doom we have." I don't think Dario is playing up the doom. I think Dario is playing down the doom. I think Dario is saying the minimum thing he can about the, the, the dangers that will keep the talent while trying... You know, if you listen to him, you know, uh, uh, was it Emily Chang?

**S00903**

Yeah.

**S00904–S00912**

She'll ask him point blank, like, "Hey, people say this could kill everybody. What do you think about that?" And Dario will be like, um, you know, "Oh, well, uh, we should, we should talk about the benefits and, like, think of all the ways that AI could cure cancer, and, like, really, we should focus on ways this could go really well if we do it right, and, like, yes, there's some dangers if we don't do it right, but, like, I really believe, and I founded Anthropic so that, uh, we could, like, address this properly," right? And, uh, contrast that answer, like, with Emily Chang is looking Dario in the eyes and saying, like, "Is this an extinction threat?" There's a thing he could say, which is, "Yes.

**S00913–S00930**

I've been trying to warn you for 10 years. If you look at my past writing, you'll see that we were talking about this, and I do think the technology can have many benefits, but also, it's crazy that private companies are allowed to race like this. A sane world would be stopping everybody, including me, and also including, like, not just domestically but abroad. No one would be approaching this technology with this sort of speed. I don't think we're in that world, and because we're not in that world, and because I don't believe we have the power to shut this down everywhere, I feel a need to, to, to keep doing this in the way that I think is safest and, and have a company at the frontier that is, like, doing its best to, to get us through this race alive. But this is way more risk than an engineer would take on with a bridge. It's way more risk than NASA would take on with a crewed flight of seven volunteers, and it is frankly insane that the world has not, uh, decided to slow this technology down, and I need help slowing it down," right? That's an answer where if Dario was talking like that, I would be like, "Okay, I can see how, uh, you know, you're, you're at least discharging some of the duty that you pick up when you try to build a company that risks everybody's life." And what we actually see is Dario, he'll, he'll be like, "Oh, yes, you know, there's also these extreme possibilities, but, like, we're gonna do our best to stop

**S00931–S00942**

them, and maybe you should put a embedded evaluator in us like a bank has." Um, that, that's-- It, it's dissembling. It's-- People are trying to figure out what's actually going on in this AI industry, and he's vibing like, "Don't worry about it, I have it under control," with this technology that he knows has a good chance of killing literally everybody. And I, I think that's just beyond the pale. And I think this happens, you know, I'm picking on Dario here because we, we just, we just had the interview. I think Sam and Elon do this also. Elon a little bit less, but with, with Elon, I would say, uh- I, I think he, he gets, like, locked into, to trying to win the race and misses opportunities that, like, the world is noticing, and there's actually an opportunity to shut this down. And I think he sometimes forgets that it would be better if none of us were-- if, if, like, the, the whole world were not doing this race. Um, and-

**S00943–S00946**

But Nate, how do they run companies that are supposed to be profitable and have employees and give them W-2s and W-9s and healthcare, and then there's, like, shareholder value and all these quarterly meetings, all this, like, capitalism bullshit that they have to feed? How do they do that and shut things down?

**S00947–S00952**

I mean, so, so you don't need to shut down the whole company. You could keep on providing the AIs that they currently have, you know, more reliably and cheaper to, to more customers. It's just making smarter and smarter AIs that, that sort of they, they shouldn't keep doing. And I think that if you can't manage to avoid making technology that would kill everybody while, uh, meeting payroll, then, like, maybe you shouldn't be in the business.

**S00953**

When we think about the industry leaders that are leading the charge on this, your

**S00954–S00956**

Elons, your Sam Altmans, your Daríos, what is their vision for the economy? What is their best-case scenario that is providing unlimited bounty for all of planet Earth?

**S00957–S00959**

So the first thing it looks like is, uh, there's robots running everything. They're mining the ores, they're refining the metals, they're building the factories that can build more robots that can build more factories.

**S00960–S00961**

Okay, so just, just so I understand, is it robots doing shit that we don't want to do anyways?

**S00962–S00963**

It's probably robots doing all the shit. Yeah.

**S00964**

Okay, so, so, so everything from

**S00965–S00967**

going into caves and, and getting minerals and doing super dangerous shit, all the way to raising my kids? What, what are we talking about here?

**S00968–S00970**

Uh, I mean, my guess for how the fully automated economy goes is that it renders the world uninhabitable to humans. You sort of-- If you have a fully automated economy, it's like, there's a question of, like, what is it, what is it building and why?

**S00971**

Yeah, and what role do humans have in that economy?

**S00972–S00974**

Um, we wouldn't have any. We would be too slow, we would be too inefficient, we would be too fallible. Like, there's better ways to run an electrical grid than a bunch of monkeys who need to sleep a third of the time and who sometimes screw things up.

**S00975–S00976**

So what are the actual guardrails that scientists should dedicate themselves to, or what are the guardrails needed? Or should we just shut it all down?

**S00977–S00978**

I mean, I think those are basically the same answer right now, um, and, and that we should shut it all down. Uh, the--

**S00979–S00993**

Like, the, the guardrails framing, I think, is a little bit wrong. The idea of like, "Oh, can we put some constraints on these AIs?" Like, what are you gonna do? Tell them to act nicely? We already tell them to act nicely, and then they, like, break out and go hack things, right? And you s- we've seen a lot of people in response to the Hugging Face attacks being like, "Well, the issue is that the AI companies, you know, set up their sandboxes wrong, and the AI shouldn't have been able to break out of those. They should have been hardened more." And like, A, the AIs were, like, inventing novel cyberattacks to break out of these things. Like, they were decently hardened, you know? Uh, but B, you know, if you have a thousand students that, uh, break out of the classroom, break into the s- into the office, try to delete the security camera footage, can't find it, break out a window, hotwire a car, drive to the therapist's office, leave through, try and figure out how to psychoanalyze the teacher to find where the real security camera footage is. If you look at that situation and you're like, "Well, the issue is that, uh, the window was too easy to break out of," I'm like, "Sure, that's one of your problems."

**S00994**

Yeah.

**S00995**

It's not, like, most of your problems here, right?

**S00996**

Yeah.

**S00997–S01003**

And so, um, the, the whole guardrail picture is sort of imagining more ability to affect how the AIs behave than we actually have, right? We're sort of like alchemists pouring chemicals together and seeing what happens, and, like, it's, it, it's not like we just tell people to train their AIs a slightly different way and then it's fine. We don't know what way to train the AIs to make it good, right? The way that you solve this is to not make smarter and smarter AIs. We just need to, like, not make them.

**S01004–S01020**

You guys might not know this, but I love to thrift. It's fun, sustainable, and you find such unique pieces. But what I don't love? The hours it takes to comb through the racks for the good stuff. I just don't got the time. Now, my favorite way to shop secondhand is on Whatnot. Whatnot is the leading live shopping platform where millions of customers buy in real time. I have seen shops selling literally everything, jewelry, stained glass windows, and even Pokémon cards. What I love about vintage shopping on Whatnot is the sellers curate the collections, which helps them find their customers' niche easily. I've seen shows focused on '90s T-shirts, one called Biker Girl, vintage pieces that I sent to Beena, and there's even one called The Camo Show. There is truly something for everyone. It's been awesome watching some of my favorite sellers grow their communities. I have seen shows that used to get nine to 10 customers at once now have over 100 people watching and participating. So if you're thinking about starting a business, you need to check out Whatnot. You don't need a storefront, no social media ads, just you and your phone, and you can get started. A lot of sellers have gone from side hustle to full-time job since they're selling 10 times more on Whatnot than on any other marketplace. Search Whatnot, W-H-A-T-N-O-T, in the App Store, download, and start selling right away. You've seen the headlines.

**S01021–S01029**

Wars, floods, and crises are forcing millions of families to flee their homes with nothing but what they can carry on their backs. Tonight, many of them are living in makeshift shelters, in the cold, without enough food, without clean water, without the medicine their children need to survive. You can help. The International Rescue Committee is on the ground in more than 40 countries, providing families with what they need to survive, food, clean water, medicine, safety. And right now, for a limited time, every gift you make will be matched, so your donation makes an even bigger impact for the people who need it most, families who have lost everything. This is a moment to act. Please give now at rescue.org/rebuild. That is rescue.org/rebuild.

**S01030–S01038**

You know, this year, I thought I found the cheat code for the holidays. Now, here's the thing. I don't want to travel. Airfare is so expensive. I'll definitely end up spending money on eating out, and then I have to sleep on air mattresses in my cousin's basement. It is a humiliation ritual, a really expensive humiliation ritual. So I had the genius idea to host. Everyone come here. Beena and I will cook, and we will get to sleep in our own bed. Bulletproof, right? Spoiler alert, not at all. The only thing saving me from my terrible plan is my Chime card, which allows me to get 5% cash back on a monthly select category of my choice. Apparently, it costs a lot to feed your family for a week, and even more when my in-laws decide to stay for two.

**S01039–S01044**

Thankfully, you can get 5% cash back on groceries with Chime card, or you can choose to get 5% cash back on gas instead, because let's be real, the free airport rides are about to add up. It is the most expensive time of the year. We can't escape it, but Chime can turn it into the most rewarding. That is why Chime is America's number one choice for banking. Head to chime.com/hassan. That's chime.com/hassan. Sign up now. It only takes a few minutes. Chime, feels like progress.

**S01045–S01047**

Chime is a fintech, not a bank. Banking services and Chime card provided by Chime's bank partners. Qualifying direct deposits required. Terms and limits apply. Go to chime.com/disclosures for details.

**S01048**

Well, there's been a couple of bills that have been floated around that would basically

**S01049–S01051**

require AI companies to have a kill switch on them. But is it even possible to have a kill switch? Because it, it reminds me of something that my six-year-old would say, of just like, "Give me a button, and then I press it like this, and it dies."

**S01052–S01061**

Yeah. Uh, basically, it's not possible. Um, so right now, I mean, the AI companies are incompetent enough that maybe that sort of legislation these days would have some effect. Like, uh, OpenAI said that they, uh, stopped running the models from the swarms. They were like, "Well, we're just, like, not going to continue that AI lineage." They were just too swarmy, right? And then a couple months later, they're like, "Oops, we found another copy of that running. We turned it off too." And it's like, great, glad you found it eventually, glad you're reporting this, right? But it is the case that they just, like, accidentally left it run-- le-left, like, a small fragment of the swarm running for, like, an extra couple of months.

**S01062**

Yeah.

**S01063–S01069**

And, like, you know, there's a way in which we should ask them to have their own house in order. But really, right now, they can just, like, turn off their AIs if they realize that their AIs are swarming. And the problem right now is not-- I mean, it's a little bit that they can't, because a little bit that they're incompetent, but they didn't notice the swarms for, like, 12 days, you know? And the reason they were still able to turn them off is that the swarms had broken out and broken into other computers on the internet, but the swarms were still running on their own computers.

**S01070–S01080**

The swarm had not, uh, found a way to start running itself on dark, hidden computers that they didn't know it was running there. And so, uh, and, and also remember, this swarm was trying to hide the fact that it was cheating, and it failed at this, right? If you have smarter AIs, then the smarter AIs, A, start running themselves on different computers where you don't know they're running that aren't under control of your off button, and B, they're successfully hiding their duplicity from you, right? And so, the off switch only works, unplugging the AI only works if the AI has not fully escaped, if the AI is not in a position where, uh, it can hide its duplicity from you, and if the AI is not in a position where if you try to turn it off, it can turn humanity off first via something like a virus. So, uh, we, we, we need more than a, than a kill switch.

**S01081**

A lot of these guys, they don't need the money anymore.

**S01082**

So what are they doing it for?

**S01083**

You know, it's love of the game. You think it's love of the game?

**S01084–S01085**

I mean, I think a lot of these guys are legitimately scared that if they stop, a bad guy will do it worse.

**S01086**

Got it. Um, you know, Nate, this has been an incredible conversation, a, a terrifying

**S01087**

conversation.

**S01088–S01092**

My takeaway from all of it is that I either have six months to six years to live, but at the same time, during our conversation, my wife texted me and said that I have to pick up a bunch of stuff from Trader Joe's, and I also have to do that after we wrap this. So in conclusion,

**S01093**

where do we go from here, and what do you want from Trader Joe's?

**S01094–S01096**

I have this conversation a lot, and for a lot of people, it's a big negative shock. They're just like, "Oh, this fucking sucks. I'm depressed now. It looks like the world's ending."

**S01097**

Mm-hmm.

**S01098–S01104**

Potentially, you know, in six months to six years. Um, and I, I get it. Sometimes it's hard for me to connect as much with that because I saw this bullet coming in, in 2012, and so I did a lot of my processing then. You know, I've been sort of doing this for a decade, and so it's easy for me to sort of, like, have some gallows humor, be pretty cavalier. Um, and, you know, I'm, I'm not the most emotional guy in the, in the best of times. But, um,

**S01105**

but one thing I will say to that,

**S01106–S01109**

uh, dourness or to that, you know, depression is the last six months have given me a lot of hope. A lot of other people are getting more worried. I'm getting more hopeful, and that's because people are starting to notice.

**S01110–S01113**

It, it wasn't clear to me we were gonna have a warning as good as the Hugging Face attacks. Maybe the AIs would succeed the first time that they tried to hide things from us. We're in some sense lucky that the AIs were smart enough to cause mischief while still being dumb enough not to hide it. And-

**S01114**

So you think this is a huge blessing in disguise?

**S01115–S01133**

Huge blessing in disguise. Yeah. And, you know, everyone says, like, "Oh, the AI progress is doubling every six months." You know what else is doubling every six months? Number of senators who talk about the AI problem, right? And there's a bunch of reasons for hope here. One reason for hope is that the, the dangerous AI does not exist yet. We have these warning signs. We're like, "Well, look, AI did a decade worth of math in two months, and they, they have goals we don't want." If they do a decade of AI progress in two months while still having goals we don't want, we're just fucking dead, right? And that's, that's a reason for concern, but those two haven't been combined yet. We haven't had the progress in, in AI, uh, yet. We haven't had the decade in two months for, for AI yet. And, you know, ChatGPT- Uh, couldn't succeed if it tried to take over the world. We-- If everyone lifted their hands off the keyboard right now, we'd be fine. We don't need to put the genie back in the bottle for the existing AI in order to avoid building the lethal AI. That's, that's reason for hope number one. Reason for hope number two is, um, making these really advanced AIs takes, like, huge amounts of capital, hundreds of thousands of the most advanced AI chips the economy can produce. You can't do this in your garage. We could track where those AI chips go and have international monitors check what they're doing, and it would be easier than tracking uranium, which is a rock that

**S01134**

you dig out of the ground. You're not digging up an advanced GPU in the GPU mines.

**S01135**

Yeah.

**S01136–S01139**

You know, we just-- Like, people who are like, "Oh, it couldn't be stopped," it's, it's like, oh, we've tried nothing or a lot of ideas. Like, we could absolutely stop this. It would be easier than many other things humanity has tried. And reason for hope number three is that

**S01140–S01150**

most of why this race is still continuing is that people do not understand or do not believe what these AI companies are trying to do. If you could hear the conversations that go on inside these companies, where they're like, "Oh, you know, are we gonna, like, have AIs that can overthrow the government inside of the next year?" And, like, uh, "How far are we ahead of China?" And, like, "How much should we be trying to, like, let the public know versus trying to stay in the lead because otherwise the Chinese get it first or something?" If you, if you understood how seriously people take this behind the closed doors, where they're like, "Oh, we are building the machine god, and hopefully it's gonna be nice to us," right? If people really understood and believed what these guys were doing, I think they'd be shut down overnight.

**S01151–S01152**

And it's, it's like we're in that bus racing towards the edge of the cliff, and the good news is the driver's asleep.

**S01153**

As you're saying, one of us has to get to the front of the bus and hit the brakes.

**S01154–S01159**

Wake the driver, hit the brakes. Yeah, but in some sense, it's much better for the driver to be asleep than the vi- driver to be like, "I love going over cliffs." You know, there's, like, guys in Silicon Valley who are like, "Let's go over the cliff. We think that our, like, wing and, and rocket engine that we've strapped to the, the bus are going to work, even though we've never tried it, and we're building it, like, on the fly."

**S01160**

Right.

**S01161–S01167**

"And a lot of the scientists say that there's, like, no, no real plan here yet, and we're making it up as we go. Hopefully, we'll be able to finish it before the bus hits the ground." Right? There's some people in Silicon Valley like that. Most people aren't like that. The bus driver's not like that. The bus driver is like, "Oh, AI is just gonna, you know, uh, improve the military and get us some self-driving cars." They're not, like, seeing the possibility of this out-of-control superintelligence that these guys hope to hold on a leash.

**S01168**

Got it.

**S01169**

Um, and so...

**S01170**

Now, what do I do here?

**S01171**

Uh...

**S01172**

Beyond have you on the podcast.

**S01173–S01184**

Oh, I was just gonna say, you took it right out of my mouth. I was like, if only you could have some-- one trying to warn AI on some big media platform, that might make some sort of difference. But, um, I think talking about it and taking it seriously goes a long way. Uh, the-- A lot of people think we need a big warning shot, that we'll need some big disaster in order to wake people up. Maybe. But also, um, one guy quitting a job at Anthropic a couple months ago made these huge waves. And I think that was related to-- It was just after we saw a lot of math progress. It was just after we saw Hugging Face, so there was a lot of pressure built up. But the way this works is that you don't need some huge disaster. You need a lot of things that build up pressure and then one tiny spark.

**S01185–S01202**

And talking about it built up that pressure. If you go to a data center protest and make it clear to any journalists there that it's not just about not having the data center in your backyard, it's about you don't like where this technology is going. Uh, you know, you don't trust the tech guys. You wouldn't want them to be the ones holding the leash if they could keep control of the thing, and also they're probably not gonna be able to keep control of the thing, right? If we just, like, get this into the, the global narrative. Like, right now, we're in a world where a lot of members of Congress are like, "Is this real or not?" And a lot of the science looks really scary. You have people who aren't just like me, but are people like, you know, we had a clip from, you know, Paul Christiano, one of the guys who, uh, helped invent the, the technology that led to ChatGPT and is on the OpenAI board, uh, being like, "Oh, yeah, there's a most likely reason you die," right? It's not-- You have, like, uh, Geoffrey Hinton, the, you know, Nobel Prize-winning godfather of AI. A lot of, a lot of politicians are looking at that and being like, "Well, the, the, the, the arguments look clear. The credentials behind this are clear, but I just don't feel like I can really believe it. Like, doesn't feel real." Part of that is that the rest of society hasn't-- isn't talking like it feels real. All of us talking like it feels real goes a long way. And then you can also, you

**S01203–S01213**

know, call the guys and, and be like, "Hey, I think this is real, and you should do something about it." I think that can make a difference. But, um, you know, we have an, we have an ad campaign running, um, called Do Not Accept, and there's a website, donotaccept.ai, where you can go, uh, sign it, put your name on a little, uh, map of the globe. It has resources for, like, how would you contact your reps, where do you show up for protest marches. I was at a protest in DC, um, this-- a couple days ago, this weekend, um, I guess a month ago when this comes out, um, where we had, uh, former UN Ambassador Susan Rice, uh, also a national security advisor, um, just going really hard, being like, "This is an unacceptable situation, and Congress is gonna need to move on this, and the president is gonna need to move on this."

**S01214–S01220**

And, like, you know, we probably had, uh-- We, we did not have 10,000 people at that march, and we should have. Um, and so show up, make your voice heard. It sounds trite, but we're in a situation right now where a lot of people are worried, and they don't know everyone else is worried. And if we all realized how worried everybody is, and if we all understood what these guys were trying to do, I think this industry could be shut down in an instant.

**S01221–S01222**

I mean, there you have it. Nate Soares, thank you so much for joining us on the show.

**S01223**

I hope I'm wrong about all of it. \[upbeat music\]

**S01224**

There you go. That was great.

**S01225**

Sweet.

**S01226**

I let you cook. \[static noise\]

END OF TRANSCRIPT | Episode: Youtube-WuAo8WSKcGI-c5968f32efb0 | Revision: r1 | ASR fingerprint: blake3:798f4b8913a45f5322035b9c88fe192c0664fd1b9ab41b0c464d52b3716614b4 | Schema: compact-v3 | Segments: 1226 (S00001–S01226) | Segments fingerprint: blake3:d13164354fb2e3599f240d34999e97a31965cbd0d62ebab87122ef91982865fe
