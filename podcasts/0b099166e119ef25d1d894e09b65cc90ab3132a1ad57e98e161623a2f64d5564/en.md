# Daniela Amodei on Encryption Fears, Jacob Coxon’s Warning, and Where She Differs From Dario

Source: https://www.youtube.com/watch?v=jqqFdn\_EB6E  
Episode: Youtube-jqqFdn\_EB6E-c5aee43aff0b  
Publisher: Nicholas Thompson  
Published: 20261209  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:f10cc7cf6f5c3060ab624cd62c1cf5d03ff9a96e85c36d12eb82dffce655ffd1  
Schema: compact-v3  
Segments: 855 (S00001–S00855)  
Segments fingerprint: blake3:aac6732c7fb83f407ffbe28389fb123516bf89adf7f939e223a1dbff51e439a0

## Chapters

- \<Untitled Chapter 1\> (S00001–S00041)
- What’s going on with the NSA and encryption (S00042–S00138)
- Jensen Huang and the right way to do chip export controls (S00139–S00195)
- Why Anthropic formed a public benefit corporation (S00196–S00254)
- Will AI shut young people out of work? (S00255–S00312)
- Anthropic’s relationship with the US government (S00313–S00353)
- Jacob Coxon’s resignation (S00354–S00456)
- How Anthropic thinks about Claude’s personality (S00457–S00571)
- Why Anthropic is so interested in AI consciousness (S00572–S00630)
- What recursive self-improvement looks like inside the company (S00631–S00688)
- Where Daniela and Dario differ on AI risk (S00689–S00755)
- What will change the American public’s mind about AI? (S00756–S00818)
- How Daniela plans to give away her company shares (S00819–S00855)

## Full transcript

**S00001–S00009**

The reason we founded Anthropic is because we are like, we think the risks are real, and we have made ourselves more unpopular by talking about the risks, often in ways that are quite unflattering to us. Like, why would we do that if we didn't think that they were true? Um, but I think I personally feel like I have so much hope and faith in what I think this technology is going to enable for people, that I think it would be very wrong and very sad if, if we didn't find a way to get through this part well and get to the other side. And I think if there's one company, I'm obviously biased, but if I think there's one company that's going to do that the right way, I think it's Anthropic.

**S00010–S00017**

\[instrumental music plays\] Hi, I'm Nicholas Thompson, the CEO of The Atlantic, and this is The Most Interesting Thing in AI. So for today's episode, things are a little bit different. Normally, I record the interviews, you can't see it, but right over to my left here in my office. This time we did it a little differently. I went out to Los Angeles, other side of the country, and we gathered a group of about 50 people from politics, technology, the arts. A lot of the previous guests from the podcast were there in the room. And then I sat on stage, and I had four terrific conversations about where AI is headed.

**S00018–S00026**

So this first one is with Anthropic's president and co-founder, Daniela Amodei. It was the day of the big Jensen Huang hearings, and so we talked about that. We talked about the fears about what's happening with encryption. We talked about how she runs the company. We talked a little bit about Claude's personality. We talked about recursive self-improvement. There are obviously a million things to ask about, and I tried to get in as many as I could. Both the podcast and the event are from my team on the business side of The Atlantic and are entirely independent of The Atlantic's editorial staff. Here's my conversation with Daniela Amodei. Please welcome to the stage, co-founder and president of Anthropic, Daniela Amodei. \[audience clapping\]

**S00027**

Thank you.

**S00028**

You're welcome.

**S00029**

It's so nice to be here.

**S00030–S00031**

Oh, I'm so happy you're here on-- I know it's not a busy day for you, so it's just sort of relaxing. You were strolling through.

**S00032**

Every day is so chill at Anthropic. That's the nice thing about working there.

**S00033–S00035**

It seems like, it seems like a very slow-moving, easy company. My favorite thing that somebody said about the company is that, I think this is right, uh, "Dario gives us our ambitions, and Daniela makes it work." Is that right?

**S00036**

Yes. Dario makes us ambitious, and I make us successful.

**S00037**

Makes you successful, right?

**S00038**

This is our, our chief people officer says this. Yes, yes, that's very good.

**S00039–S00040**

And as someone with three children, it's, it, it warms my heart to see you guys running, uh, a company, a company. And did you spend Thanksgiving together?

**S00041**

Um, we didn't this year, but we often do.

**S00042–S00050**

All right. So let's talk about-- I want to start with the news that's, um, on everybody's mind, I assume. So on Tuesday, you released some papers showing that Anthropic's work had found a vulnerability in post-quantum encryption, right? So the way we're going to keep everything secure tomorrow. And then yesterday, the NSA said, and you said, everybody needs to move to po- post-quantum encryption as soon as possible. Like, go do it right now. So will you explain how those two things are connected? Like, you found a flaw in the thing that the NSA is telling us to move to. I know you can't explain exactly what's happening, but help us make sense of what's going on.

**S00051–S00068**

Yeah, for sure. Well, first, first of all, thank you for having me. It's great to, uh, be here today with all of you and just, like, delighted for this conversation. So, um, you know, I'll start with this, the disclaimer that, like, I myself am not a cryptographer or a cybersecurity expert, so I will do my layperson's best job at this. Um, the way that I tend to think about this is artificial intelligence and the models that we train, part of what's so interesting about them is they have this dual-use property. So if you look back in time to, you know, the beginning of, uh, or sorry, the spring of this year, and you think about cybersecurity and our approach to our Mythos model, essentially what we said was, "Wow, we've discovered some things that could create, you know, could spot vulnerabilities, but also could create the solutions, uh, to those and other vulnerabilities that exist." And so I think that's probably, like, maybe one of the closer analogs. Uh, it's not exactly perfect, but really, you know, our approach has always been we need to partner very closely with the national security apparatus of the United States. Uh, I think Anthropic actually has a very long history of partnering together really well and really deeply with, with NSA, with CIA, with a lot of different departments, uh, within the administration. And I think this was a great example of us partnering with them and also with other industry leaders to really talk about how to get ahead of this.

**S00069–S00071**

But it's two separate things, right? Your paper on the post-quantum encryption is not related to what the NSA is warning about or what your company tweeted about last night.

**S00072–S00078**

So I think the way I would think about this is, again, sort of broadly, and this is the place where probably some of my knowledge, lack of knowledge in cryptography will fail me, is these, uh, these models are just getting very good at doing math, I think is maybe the way to think about them. And so again, sort of analogous to cybersecurity, you can think about, wow, there's going to be a lot of things that are discovered as, you know, vulnerabilities, but there are also going to be a lot of solutions that we can provide to existing and new vulnerabilities.

**S00079–S00081**

Right. And tell me why, explain why Anthropic has researchers who are pointed at these problems. Like, why was there a research-- why is there a research team at Anthropic that is trying to crack post-quantum encryption?

**S00082–S00098**

I, I wouldn't describe it that way, actually. So, um, you know, I think one of the things that is unique about these models, and just about AI in general, is that they are general-purpose tools. And so if you imagine that they get smarter, they get better at a lot of things at the same time. And so this is exact-- it's exactly the same story as just in, in cyber more generally, but also, by the way, in biology. So I think the example that we point to a lot is Anthropic talks so much about, um- You know, one of our cultural values is to hold light and shade. And we talk so much about, wow, the incredible benefits that are being realized today and that we expect will continue to be realized in the future related to, to biol- to biology and life sciences. So when you imagine, wow, we are actually empowering doctors and medical researchers to be able to cure diseases or find novel treatments for things or just get people the right diagnosis the first time, all of that is driven from these models' ability to understand fundam- fundamental things about biological science, right? The models are like, "Wow, I've basically ingested every biology textbook, and by the way, I'm better than humans at chemistry, at math, at physics. We're about as good as them, maybe better than, than almost everyone except the best humans at those things." What is that gonna mean? Wow, we can really accelerate researchers who work

**S00099–S00105**

in biology. That's amazing. What a great story. Why are you worried? The flip side to that is, as you're going through those discoveries, you also discover some things about how to, how to u- how to misuse biology potentially to hurt people, how to create something that might one day look like a bioweapon. And so I think this idea of like, "Why are you looking at this dangerous thing?" We're not. It's just that the vast majority of these technology, um, technological outcomes that come from these very general purpose models have a dual use component to them.

**S00106–S00110**

If you were to have a major breakthrough, someone comes running and says, "Daniela, we've actually just cracked RSA encryption," right? "We've figured out how to use, you know, Fable X or whatever to de-factor, you know, very large numbers into their prime components." Who would your first call be to? Do you, do you call the president? What do you do?

**S00111–S00126**

Again, I think what I would go back to is, well before Anthropic ever had a product, before we ever really-- I mean, when we were still in the process of training our first models, our policy organization, one of my co-founders, Jack Clark, is the-- was our policy director. It's very unusual for a co-founder of a company to work in policy, right? Policy and communications. And we began briefing people on the Hill, people in both administrations, right? Both the prior administration, the current adminis- administration. Um, but at that time, even before we had ever developed a product, we said, "Artificial intelligence is going to be really impactful and important. It's going to have incredible promise, and there are going to be real risks, including to the national security of the United States," which is something that we care a lot about at Anthropic. "We really want to help you understand what we think is coming and what's going on with this technology." And so what that has enabled is, over time, very deep relationships, really throughout different, all of the different branches of government, um, where when we, when we have an issue, we can pick up the phone to all, to all of the people that we need to talk to, right? Whether that's, um, national security, treasury, it doesn't matter.

**S00127–S00128**

Can I tell you a good Jack Clark story? So when you guys were just young OpenAI employees and you were working there, I tried to hire him away-

**S00129**

You're smart. You were smart

**S00130–S00138**

... from OpenAI to be the deputy AI reporter at Wired, making 80,000 dollars a year. And Jack almost took the job and said no, and instead made 20 billion dollars at Anthropic. So let me ask you another thing that's in the news. So Jensen Huang has been, you know, filleted in front of, um, you know, the Senate Congress today. What do you think when you watch that? He has a very interesting relationship to you in that he's a partner, right? He's a, he's an investor. He's on the other side of a big debate about policy towards China, and he's also in some ways in, in the same boat as you, right? If he-- he's seen as a sort of an avatar of the AI industry. What did you think while you were watching it or watching the clips?

**S00139–S00152**

I mean, I'll, I'll start by saying obviously, like, Anthropic is not going to comment. You know, someone asked me this, you know, before he was reinstated, "What do you think? Should he come back?" I was like, "That's really just not my business. That's not my job. That's up to NVIDIA's board." I think the thing I would just come back to is, this is really not about, like, the people or the personalities to us. This is about the substance of, of, you know, what we believe is the right thing to do for the United States and for the world. And I think Anthropic has always been extremely clear and very on record that we have said, "Look, we think that not selling chips to China is the right thing to do for lots of reasons." I think, you know, Dario has laid this out in, in many different essays and many different podcasts and many different interviews. Um, I agree with that sentiment. I think that is, I think that is the correct way to approach this. I don't, I don't think that is something that really should be that contentious. And I also think the vast majority of people in AI agree with that view.

**S00153–S00158**

Let me ask you then about a specific thing you said, which ties into your work both at Stripe and your work at Stripe before OpenAI and now your work at Anthropic. One of the things that Jensen said today is that he couldn't possibly know who bought all their chips or where all, all the chips went, right? You were in charge of knowing all the customers at Stripe, and you're in charge of that at Anthropic. Is it believable for-- Like, do you know all the places where Claude is being used?

**S00159–S00166**

So I, I think there's kind of two, two parts to this question or something. The first is just, you know, what, w- what is the reality when you run a very large organization that touches millions or billions of people around the globe? How much fidelity can you actually have about what's happening? And I think speaking, you know, just from my own experience at Stripe, again at OpenAI, now at Anthropic with this trust and safety safeguards background, it is a thing that is true is it's impossible to know exactly what is happening all the time with every customer, and that fraud is a little bit of a whack-a-mole game, for example, or any form of abuse or misuse of a technology.

**S00167–S00176**

And so, um, what that tends to look like is it's, it's a little bit of a, of again, like an offense-defense experience, right? You say, "Wow, we see there's this group of people, they're popping up. How quickly can we catch them?" Once we catch them and whack-a-mole them, what tends to happen is they move to a different platform, right? So maybe they move off Anthropic to a third-party system that uses Anthropic, then we have to catch them there. Maybe eventually if we make that too hard, they move to a different provider. Um, and unfortunately, this is just because people that want to abuse technology, that's their job. So they show up to work every day just like we do on the, on the defender side and say, "How can we go about exploiting this technology for our own, you know, malicious purposes?" That's really unfortunate.

**S00177–S00180**

That is a function of just how, how safeguarding works. At the same time, I think there's a difference between saying that's a fundamental thing about an individual user or an individual customer and advocating for a set of policies that I think is maybe advantageous to you, which I think is a different thing.

**S00181**

And is that something that you think NVIDIA did?

**S00182**

Sorry, say the question again.

**S00183**

Advocating for policies that are unfairly for you and against the public interest.

**S00184–S00188**

So, I don't-- Again, I'm not going to comment on NVIDIA's views or NVIDIA's policies. I think the way I would think about this is, like, what is the best thing for the national security of the United States, and I think of the broader democratic environment. And to me, I think we have been on record, again, saying multiple times we, we think export controls are a, a good policy. I don't think our views on that have changed.

**S00189–S00190**

Yeah. Are you confident that none of your direct reports are having an affair with a Chinese spy?

**S00191–S00192**

I am extremely confident that none of my direct reports and that nobody at Anthropic, I hope, is having an affair with a Chinese spy.

**S00193**

Good. Um...

**S00194**

I feel like that is hopefully a thing most people should feel at most companies.

**S00195**

Uh, I just had to ask.

**S00196–S00198**

All right. I know you can't talk about anything related to your IPO. You're still in a quiet period. You're a public benefit corporation, right? Who decides what is in the public benefit? Explain that, 'cause it's a very important part of your company.

**S00199–S00216**

Yeah. I th- I think this is, this is a really, really good question, and I think maybe even taking a step back, like, what is a public benefit corporation is something that we're asked often. Um, Anthropic is now by far the largest PBC, uh, that's, that's a public company, a publicly traded company. Um, we feel a lot of pride in this, to be honest. My hope is that it will inspire other companies that are being founded or started to say, "Maybe we should consider incorporating as a public benefit corporation," because it is possible to balance the public interest and commercial interests. So, what is a PBC? Essentially, it is, it is a C corporation. So, just to be very clear, it's a, it's a class of C corporation. But essentially, we are legally required to balance the public benefit interest, so the public good, against our commercial interests. We have certain legal protections that actually shield us from a class of shareholder lawsuits. If someone were to come to us and say, "Why didn't you release, you know, this next class of models?" And we said, "Well, we think they're safe, but we wanted to do extra safety testing," or, "We really weren't 100% confident about, um, all of the guardrails that we wanted to put in place." A different company might have decided, "It's safe enough. There will be some small amount of harms." Anthropic had a different decision. Uh, you can be sued for that. Shareholders can say, "Why didn't you maximize the value of my shares?" Um, we can

**S00217–S00221**

still be sued, but we have a lot more legal protections that give us latitude to be able to do that. I think additionally, we also have a lot more room to make decisions, like things related to our public benefit fund. So, we decided we're going to give away, you know, 5% of the company at, just at IPO, with the potential for that number to go up over time.

**S00222**

And 80% of your money, right?

**S00223–S00224**

80% of all of the co-founders' money. Yeah, so that's separate philanthropic money that we're all giving away. Thank you.

**S00225**

I would not have required that of Jack Clark, but keep going.

**S00226–S00231**

\[laughing\] You know, I think maybe if you go back in a time machine and make that pitch to him, he might, he might change his mind. Um, but, you know, I think it's, it's really this idea that Anthropic is not trying to think of itself only as serving one set of interests. Really, our goal is, as a public benefit corporation, how do we make sure that everybody gets through this AI transition well? And I think that's the whole reason we founded the company.

**S00232–S00235**

But how do you define the public benefit, right? I mean, yes, it gives you protection against shareholders who say, "Hey, you're not maximizing revenue," and you say, "No, we're doing this other thing. We're in the public benefit." But who decides that? Just the seven co-founders who control the board?

**S00236–S00252**

You know, I have to say that one of the things that is, uh, wonderful and time-consuming about Anthropic is that we have a lot of opinions. So, we have a lot of researchers. We have s- almost 6,000 employees, um, most of whom, I would actually say the vast majority of whom, came to Anthropic because they care about the mission. They care about the public benefit. They chose not to go work at another AI company because they're like, "We actually want to work at the place that's going to try and do this the right way, and that's going to care about how does this actually impact people, uh, in, in a day-to-day way, not just inside our walls, not just for our customers, but for everybody in the world." And so, I think for better or worse, we have a lot of discussions about that. And I think the definitions, the thing that is really tricky is, like, there's this trade-off between being so broad that people are like, "What does that even mean? What do you mean by good," right? Um, and being so specific that you're like, you're leaving people out. But I think some of the core tenets that we really lean on are, we want people to be able to live good, healthy lives that they are in control of. And I know that sounds very basic, but in a lot of ways, after going around in circles of like, "But who is the public, and how do you count people, and are, you know, is everyone around the globe counted equally?" And we're

**S00253–S00254**

like, "Yes, we think this is something that should really benefit everybody everywhere, and that the outcome of us developing this technology should be positive for people."

**S00255–S00264**

Let me, let me talk a little bit about, about, or let me ask a little bit about your company. So, you, you kind of live in the future, right? In the sense that you're, you know, you're using AI to automate your own company in a way that, you know, you're obviously far at the forefront of that. And so, I, I love reading your research on how, like, job functions have changed. And one thing that really stuck out is that you're hiring far fewer young technical engineers, right? And that tracks with the Erik Brynjolfsson finding that, the Canaries in the Coal Mine paper, that young people in AI-adjacent industries are not being hired. Do you think this is something we need to worry about, that young people are going to go into a world where they can't find work, and that we'll have to sort of cut the lower rungs of the job ladder off?

**S00265–S00281**

So, you know, something that I find really interesting is just how much I expect the concept of work is going to change. Um, and this is the place where I think I'm actually a little bit more of an optimist, maybe. So, I personally think that work is going to be, there's going to be a lot of it, and it's going to be really interesting for humans in the future. And this is because I feel deeply that there is a part of society and human existence that we will choose to not want to replace with artificial intelligence, and that is humans relating to other humans. And so, when we talk about, you know, who we're hiring and, you know, I'll give you a great statistic. We talk about, published it, you know, externally. 90% of the code at Anthropic is now written by Claude. We've hired the best software engineers probably in the entire world, and 90% of the code is not written by them. What are all those people still doing at Anthropic, right? So many people ask us, "Well, have you laid them all off?" And we're like, "No, we're actually still hiring. We're still hiring engineers at Anthropic." They're like, "How's that, how's that possible? You have 90% of code being written by Claude. Maybe that number's going to be 95% or 99% in the future. What are all those engineers doing?" And my answer is, their jobs have changed, but I think their jobs are actually even more important now. If you imagine before, you're like, "I'm

**S00282–S00291**

an engineer, hands on keyboard, maybe that's 60% of my time." Maybe now, that's 10 or 20% of their time. They're still doing architecting. I'm not an engineer, so sorry engineers if I'm butchering this, but they're still writing the architecture, they're doing the oversight, they're doing the code reviews. They're, you know, there's always a human in the loop. But ultimately, what are they spending their time on? They're spending their time with customers, they're spending their time with product managers, with designers, they're spending their time with go-to-market people, they're spending their time with other people at, at Anthropic and people outside of Anthropic. And like, w- that's just interesting to me, right? Does that necessarily mean new grads are going to come in and be writing software the same way that they were before?

**S00292–S00301**

I don't think so. Um, but I do think there's an additional step that's important to take, which we are also trying to take. Um, one of my favorite programs at Anthropic, it is a tiny pilot, it's only 100 people today, but I had the pleasure of getting to speak with them a couple of weeks ago. It's this program called Claude Corps, and it's modeled on, you know, AmeriCorps or Peace Corps. And I have to tell you, when I read the stories of these unbelievable young people and the organizations that they were going to support, I literally wept at my computer. It was these, like, in one of, one of the, one of the Claude Corps fellows was driving a garbage truck, and he was like, "Somebody gifted me a Claude subscription, like a former teacher, and I went and I made a healthcare application, and it took off on the App Store."

**S00302–S00311**

And now he, like, works at Claude Corps, and he works for, like, a suicide prevention hotline, helping them use Claude and use AI tools to modernize and to get, you know, more bang for their buck in terms of, you know, ev- whatever, these tiny nonprofits, these big nonprofits where funding matters so much. The ability to have smart, young, trained people who are going and being deployed in these organizations for a year, it is so impactful. And I think if that's the type of world that we're all imagining, it is not a foregone conclusion, "Wow, these people, they're-- it's going to be so hard for young people." I think it is our job in the technology industry to say, "How do we make that not true? How do we find ways for these young people to take these tools and redeploy them in their communities to make people's lives better?"

**S00312**

Let me ask you about a couple of big things that happened during the past year that

**S00313–S00318**

I, I'm still sort of curious about. So you had this fascinating clash with the Commerce Department in June, right when you released Mythos, and it was taken off the market for a couple weeks. It was quite frustrating for me in some of the research projects I was doing. And then it came back, and the terms of how it came back aren't entirely clear. Do you give the government a first look before you release a new model? Was that something you agreed to then?

**S00319–S00335**

So the way I would put this is, um, first of all, I think Anthropic is a little bit unusual in, in many ways, but in the sense that we are a pro-regulation industry force. And in general, the sort of, um, the standard is like, the industry doesn't-- industries don't like to be regulated, right? I think there's some exceptions to that. I think there's, you know, aviation has a long-standing history of saying, "Look, there's, you know, thoughtful regulation that needs to happen." But the kind of standard is to say, "Leave us alone and kind of let it work itself out." We think AI is, is different, right? And I think, you know, Daria published this essay earlier this week that said, "Here are, here are some proposals for legislation that we think are smart and good, because the stakes of the technology are really high, and here are some steps that we're taking towards that to show that it's possible to be, uh, you know, sort of pre-regulated by ourselves." You know, we still think it's important to have the regulation, you know, enshrined into law, but we would like to say, take some steps towards that to show that it's possible to do it and still be competitive. And so, all of this kind of comes back to this idea that part of what we expect will be the case in the future is like, we're going to need to have oversight, and so communicating in advance with the government about, "Hey, these are some of the things

**S00336–S00339**

that we're seeing," whether that's in cybersecurity, some of the questions you asked me earlier, risks that could emerge in biology, in, in, in lots of areas. That is the type of thing that we want to have an, an early communication channel with them on.

**S00340–S00341**

So you give new models and you show them to the government before you release them. What if the government says no, but you still want to press ahead?

**S00342–S00352**

I would put this a different way, which is that we have an ongoing dialogue with key partners. So the government is one of them. We also have CSP providers, cybersecurity, uh, firms that we work with. If you think about the class of, of groups that we released Mythos access to, uh, early, this is just the, the way we think about this now is like, this is a little bit bigger than just, okay, press a button, release the model, you know, good luck. Um, it's, it's maybe analogous to, to anytime you're going to be making a big change to any kind of functional infrastructure part of, you know, the global economy. There's just a set of people you want to give some heads-ups to. And so I think that's more of how I would think about this, is it's an ongoing dialogue of like, this is what the models are capable of. Who do we need-- this is-- who do we need to inform about that?

**S00353**

Let me ask you about, um, an employee of yours named Jacob Coxon. So he works for

**S00354**

you for four months, and then-

**S00355**

Never heard of him.

**S00356–S00363**

\[laughs\] And then he tweets. He says, "You know, I work at Anthropic, and there is a real risk that this technology is going to kill us all." Now, if an employee at The Atlantic who'd been there for four months tweeted that, our comms department would come out and tweet and say, "No, this is not correct. You know, this is..." But instead, the next thing we hear from Anthropic is one of his bosses, Evan Hubinger, who says, "Yeah, that's right. We all think there's a 10% or more chance our technology is going to kill you all, but we're doing our best." So first off, tell me what life was like in your comms department that day.

**S00364–S00378**

Uh, very much like all times at Anthropic, it was a very chill day at Anthropic. Um, but y- you know, I think in, in all seriousness, one of the things that I think makes Anthropic very special is that we have a culture of, like- Very high freedom of speech. Something that is really unusual about us, you know, people have always said as we got bigger, right, um, "How, how are you and Dario going to protect the culture?" And one of the things we say is, like, we really want employees to speak their minds. And everyone feels really good about that until they don't like what the other person says. And to me, this is just a consequence of that type of, of culture, right? We've always said internally, "People can have a lot of different views, and by the way, I don't think that view that you expressed is the standard or even a very common view at Anthropic." I think there's a set of people who would choose to describe things that way, but I do not think that that is almost-- that is the vast majority of what people at Anthropic believe. People at Anthropic think, like, "We are the ones who are going to build this safely. It is our job to build it safely. If we can't build it safely, we're just not going to do it."

**S00379–S00382**

But how do you-- There, there clearly are a, a number of people, maybe it's not the majority, maybe it's 5%, 10% of people inside of Anthropic who think there is a real risk, not just that bad stuff will happen, but that literally we will all die. How do you manage those people?

**S00383–S00390**

You know, again, I'm coming back to this sort of, and may-maybe it sounds a little bit idealistic or something, but this idea, which I think is a very, um, in a, an odd way, but stay with me here, it is sort of a foundational tenet of, of liberal democracy, is this idea that people should be able to express their views, and that the best forms of societies are ones in which people can respectfully argue, debate, and, and agree and disagree about lots of topics. And I think at Anthropic, it is a, it is an unusual, but I think very important part of our culture that, like, some people are like, "I don't think there's any risk to AI. Why are we not moving faster?"

**S00391–S00402**

Right? Those people are generally not dramatically posting about it on Twitter, but there's some people who are like, "I think our conservative stances are bad." Right? You talked about Mythos, right, when we were sort of blocked from releasing, um, you know, models for, for a period of time, the Fable export control, you know, um, period. And you might be surprised, but in both of those cases, we got a lot of emails from people saying, "I'm actually in the middle of using Claude to help me get through, like, a complicated, um, clinical trial with my doctor. Can you restore my access? Because it, like, might or might not save my life or my kid's life." And so this idea that, like, there's this sort of one-dimensionality of, wow, if we just go slower, if we just stop, things are going to be okay, I, I don't think-- I think that's a, a dramatic oversimplification of even what the most, um, conservative employee at Anthropic thinks.

**S00403–S00408**

You were founded, of course, because you, the seven co-founders, all wanted to really commit to safety, right? And to make sure that these tools wouldn't ever grow in such a way that they, you know, put us at risk. What is the safety or alignment path that you are most confident in working? Like, you're, you clearly don't have a P\[doom\] of 10%, right? But what is the element of the safety and alignment team where you think, "This is, this is very good"?

**S00409–S00425**

Yeah. And so this is, again, a place where I'm going to say, like, I'm going to have some humility and say, like, I am not a technical safety researcher, and so I don't want to say, "Wow, this area is so important and this area is not." The science is developing so quickly. I think the thing that I would point to is a more structural one to Anthropic, the company, which is that, um, we, I think, have an unusual muscle for so many of the reasons that we have already talked about. Because we're a public benefit corporation, because the founding, not just seven of us, but like first 50, 100 employees were all so safety-oriented and safety-minded that the structures that we've put in place and the culture that we've created is such that it's just very unlikely that we are going to do something if it's risky. There are always unknown unknowns. That is 100% of the case, but I've never met a more paranoid group of people than the people who work at Anthropic. And the way that we put it is like, "Wow, if we do not think that we can definitively prove that we can do this well, we're just not going to do it." Um, again, a lot of this stuff, and I would say there's, there's, there's a lot of different shades here because biological science risks are different than cyber risks are different than alignment risks in terms of how much do people agree on what the risks are, on exactly how to mitigate them, on even

**S00426–S00428**

the language to use to describe them. There's just a, a, a wide variation between those different areas. But I think in general, our, our posture is one of, "We are going to do this the right way." That's the whole reason we exist.

**S00429–S00436**

Let me ask another, another question about a big thing in the news that, um, has carried on for a few months. So you had, you know, very strong principles that we will not let Anthropic Claude be used in autonomous weapons, offensive autonomous weapons, or in mass surveillance. The Defense Department said, "We need to be able to use it for whatever." You had a big fight. You won in California initially, but then you lost recently in DC, right? So you are now, you are a supply chain risk. You lost at the DC Federal Circuit. And are you going to appeal that to the Supreme Court?

**S00437**

Um, I obviously can't comment on any, you know, pending sort of ongoing litigation.

**S00438–S00439**

But tell me what you think about, about that, where you stand with the Defense Department right now.

**S00440–S00445**

I think, again, I would really go back to Anthropic's very longstanding relationship with, with government and really particularly with the national security apparatus of, of the United States. And I think what I would say here is we are, we're a patriotic bunch. Like, we care about ensuring that the US has what it needs to defend itself from a national security perspective. We've worked really productively for many years across a lot of different departments, and we expect that that will continue.

**S00446–S00447**

So you expect that the Defense Department will be using Anthropic a year from now, will be using Claude?

**S00448**

I, I don't know how to answer that. I think that's really a question for them.

**S00449–S00455**

One of the interesting critiques that I've heard of AI, and it came in, you know, through lots of conversations, but particularly a conversation I had with Sherry Turkle, and she said that one of the most important things for humanity is that we are able to draw clear lines, right? Clear lines between what is an AI and what is a human, right? In order to maintain those personal relationships. Do you ever feel like you should not have built Claude, or would you ever change Claude in such a way that it doesn't use I or we or even have a name?

**S00456**

That's a really interesting question. Um, I think rather than focusing on the name

**S00457–S00465**

or the pronoun choice of the AI systems, the more important thing is the, the overall posture, right? The overall-- I, I like this idea of, of sort of disclosure, right? Of like when you're talking to an AI, you need to know that you're talking to an AI. I actually think that's really good and important. Um, this is such a minor example, but like in our customer support chat, right? We u- of course, we use Claude to answer customer support inquiries about, about Claude. Um, and, you know, there's some percentage, of course, that, you know, end up getting escalated to a human. This is not new for anyone who's, you know, languished on the phone with Comcast in the past. Um, but what's interesting is we always say at the beginning, "Hi, you know, this is Finn.

**S00466–S00471**

We're an AI agent that's powered by Claude." And I think it's really important because people at different stages of sort of, you know, or different levels of, of technological sophistication don't necessarily know, and it's going to get harder for all of us to know when they're talking to an artificial intelligence agent. And my sense is like, I just don't think that there's much cost to disclosing when you're talking to a human versus talking to an AI.

**S00472–S00478**

But you c- Yes, and I think that's definitely the right, the right thing to do. And, you know, we do it obviously at a much tinier scale at The Atlantic. When we have AI audio, we tell you it's AI audio. But Claude still, like, talks like a person and sort of feels more and more like a person. And it seems to me that that's almost a conscious choice of the company. And I'm wondering if you, A, if it is a conscious choice or whether it's just something that happened, or maybe I'm reading it wrong, and whether you would ever push back on it.

**S00479–S00496**

Yeah. You know, it's interesting. I think the, I think the thing we're going for, and maybe it's good feedback if it ha- is not how it has landed, is that Claude should feel like sort of a helpful, honest, harmless, friendly, but somewhat professionally distant, um, entity that you're interacting with. And I think those final words are really important because of, um, qualities that can lead to addictiveness or to people really being whether intellectually or emotionally confused about what it is that they're talking to. And so I think the goal of Claude, you'll see when we sort of, when it has this kind of back and forth interaction with you, you're asking it, you know, today I was like, "Hey, I have this bad cough. I gotta go on stage. Like, what are the cough drops I should be taking \[chuckles\] so that I, I don't cough on stage?" And after Claude answers my question, there isn't sort of any, um, it's like a little bit clinical. There isn't this kind of follow-on of like, "Tell me how things are going about this other topic," or, "Let's, you know, diverge into something that is sort of unprofessional or, or overly familiar or overly friendly." And I think the intention behind that is if you were talking to, you know, a customer support agent, you want it to be polite, you want it to be friendly, you want it to feel like a positive interaction, but I don't necessarily think that you want it to sort of, um, probe further than what it was initially react- sort of prompted

**S00497**

to do.

**S00498–S00507**

Let me ask you a little bit about this. There's been a lot of heat directed Anthropic about-- It's mostly coming from the right, and it's about what's, you know, being framed as sabotage. And it's saying that, you know, Anthropic is a company that has certain kinds of values and it's shaping its responses. And it seems like it's mostly about AI training, and it seems like there's a technical answer, right? And the technical answer is you've sort of nerfed the version of Claude that helps other people train AI models, and it's being perceived as a political problem, but really it's a technical problem. But it gets at this really interesting question, which is, you have certain values for Claude, right? You put out this constitution. I remember when you started, my first most interesting thing in tech I ever did on Anthropic was about your constitution.

**S00508**

Constitutional AI.

**S00509**

So interesting.

**S00510**

So interesting.

**S00511–S00514**

So you have a constitution and you have values, and that's really important. But you also believe in free speech, and you don't want to impose those values. You don't want Claude to act in a way that is imposing your values or the company's values on the user. So how do you balance those two?

**S00515–S00531**

Yeah. So, you know, it's, it's interesting. Values is a tricky word. I think there's maybe two ways that we kind of split apart. One is Claude needs to be accurate and factual. And I know that, uh, uh, I'll maybe say this delicately, but in 2026, sometimes facts are things that feel more debated than they should be, and we, we always land on the side of if something is a proven fact that scientists agree on, that is what Claude will say. So Claude needs to be informed and as accurate as possible about something. Um, again, there's lots of things where there's ambiguity. I think that's sort of a different bucket, but I do just sort of want to start by saying that. The second, I think is a really interesting and important question, which is how do you bake values of like, you know, is it the golden rule or is it be nice to everybody or is it, you know, consider people that are close to you more than people that are far away from you or consider everybody evenly? Um, those are really fundamental challenging questions of, of different val- value systems. And I think what we initially did was we said, "We don't actually think it's right for Anthropic researchers sitting in mostly, you know, San Francisco, New York, London, to like answer those questions. We should draw on what humans have built around these value systems in the past." And that's why we sort of came up with this concept of the constitution to say there's

**S00532–S00533**

a lot of different documents that go into our constitution, right? There's the UN Declaration of Human Rights, there's the Apple's terms of service, right?

**S00534**

By far the funniest part of your like constitutional AI.

**S00535–S00540**

The funniest part. But you're like, okay, well what is it that this sort of like preeminent technology company allows you to do and not do on their platform? And so I think really the idea behind that was to say, it's not about us injecting our values into Claude. It's about saying, what are the kind of human agreed upon norms of values that we have, um, put into practice in modern societies over time? And that's what we're going to use to govern Claude.

**S00541–S00546**

What are you trying to change about its personality right now? You've mentioned that in the past you thought it was too sycophantic and you've changed it, and you spoke very eloquently about the fact that your economic incentives, because you're not an advertising platform, are less likely to make it to want to be sycophantic. So if that was a problem you solved in the past- What is the problem you're trying to solve now?

**S00547–S00552**

I actually think, um, we, we were lucky and I think worked hard to make Claude non-sycophantic. And so I think if anything, um, we've, we've actually had the opposite problem, which is that we were so afraid of sycophancy that sometimes we made Claude slightly too adversarial to people. Um, that is a problem that we've fixed in the past. I would say a problem that we're, or a challenge that we're working on right now is, is one that gets to some of the themes we've been talking about around dual use and safety.

**S00553–S00570**

And so, um, a lot of customers who are using us for things related to biology and cyber, um, I think are encountering an understandably frustrating experience of asking what seems like a benign question. So this is for biologists and researchers, cybersecurity defenders, where they ask Claude something or they're doing something technical with Claude, and Claude says, "I can't answer that question." And they're like, "Why the fuck not?" That is a totally valid biology-related question, but the problem is that the way that we have to train the classifiers is such that that particular question could be used to be combined with another question adversarially to create something damaging or harmful. This is a really, really inherently challenging problem. You can relax the safeguards and, like, in 99.9% of cases, nothing bad is going to happen and your customers are going to be much happier. But in the 0.1% of cases where a bad actor misuses it, it could be very, very bad. And so, I think this is an ongoing challenging-- It's n- it's not so much about Claude's character as, like, how we implement the safeguards and kind of have information, enough information to be able to allow good activity and block bad activity. Um, this is a just much more scaled-up challenge of, of all of the kind of trust and safety and safeguard challenges that I've, that I've encountered in my career, but is really consequential because I think both the benefits and the risks are so much bigger.

**S00571**

Let me, let me ask you another question about sort of the lines between humans and,

**S00572–S00578**

um, AI agents. So, Mustafa Suleyman wrote an essay recently, and one of the points that he made, he said, "Look, Anthropic is out there and they're doing all these studies of whether Claude is conscious, whether it, you know, expresses religious value, and then it's training Claude on that, so of course Claude is expressing it. And because of that, it's-- Anthropic is itself turning Claude into something that can be perceived as more of a conscious entity, and therefore blurring the lines between humans and AI bots in a way that's dangerous." How do you respond to that?

**S00579–S00580**

I'm not totally sure I-- \[chuckles\] But try. We're training Claude intentionally to appear more human. That's the...

**S00581–S00583**

That, with that-- No. By doing lots of research on whether Claude is conscious, right? By having an in-house philosopher and by having lots of people who are talking about consciousness and Claude, right?

**S00584**

Yes.

**S00585–S00586**

And by studying this issue very closely and by, you know, looking at the way that Claude responds to sort of religious questions-

**S00587**

Mm

**S00588–S00589**

... that you are, by so doing, you are also in the process training it to be more like-

**S00590**

Ah

**S00591**

... a conscious entity-

**S00592**

Interesting

**S00593**

... and therefore blurring the lines-

**S00594**

Yeah, yeah, yeah

**S00595**

... between...

**S00596–S00612**

You know, I think I would, I would really put this a different way, um, which is that we are a very scientific and empirical group of people, and we have a lot of philosophers that work at Anthropic too. And, uh, if you ever make the mistake-- My mom has a master's in philosophy. If you ever make the mistake of asking a philosopher about consciousness, you should sit down with a, with a really good drink for several hours, and you will not be any more enlightened at the end of that five-hour conversation than in, sort of when you began. Um, but I think, I think it's, it's almost, it's a little bit like catnip for people to say, like, "What does it mean?" Like, "What is-- How would you define consciousness," right? These models are so smart. They're capable of so many things. What does that mean? And I think in particular with interpretability and our ability to really look inside these models' brains, essentially their qu- their equivalent, right, their neural networks, and say, "What's happening with them?" It's so interesting. I think it's one of the most interesting scientific, um, areas of artificial intelligence. I actually think it's, it's not talked about as much as it should be, uh, interpretability in particular, for just, like, how fascinating it is, the parallels with neuroscience. So I think it, for us, is a very scientific question. Um, I don't, I don't think it's remotely the case that we're like, "Wow,

**S00613–S00617**

we're doing this so that we can kind of make Claude more human-like or something." Um, Anthropic is a public benefit corporation committed to helping people, right? That is why we're doing this. I do think there's an interesting sort of scientific component to just understanding what's happening under the hood, and my suspicion is we're going to be studying that for, like, many decades.

**S00618–S00622**

You know, it's funny what you say about philosophy. My wife graduated from college with, um, she was a dancer, and, uh, she would go every weekend and go and study dance, and she got a degree in philosophy. When she graduated, the dean of the philosophy department was like, "Well, you philosophy majors, you're probably going to have a hard time getting a job, but at least you're not dancers." And now-

**S00623**

\[laughs\]

**S00624–S00626**

... the funny thing is, like, what are the two professions that are actually fine, right? Like, nobody wants AI dancing for them, and all the AI companies want to hire philosophers. So-

**S00627**

Yes. Yes

**S00628**

... like, it's actually a good lesson.

**S00629**

Your wife was very prescient.

**S00630**

It's li- it's a good lesson for what you should, should do in life. Let me ask you

**S00631–S00637**

a little bit about RSI, because everybody is worried about recursive self-improvement, and they're worried that, like-- Not everybody. Twitter. There are a lot of people who are very worried about this moment where AI starts to do research. What I don't understand is how it really works inside the company. Like, you run the research teams, right? Like, how do you set up frontier research? What do you assign to humans and what do you assign to models? Like, explain the guts of what RSI looks like right now, what it looked like a year ago, and what it'll look like in a year.

**S00638–S00639**

So, again, without being an engineer or researcher, so I apologize if I butcher anything, but-

**S00640**

But you run Anthropic, so just like-

**S00641**

Yes

**S00642**

... what it feels like inside of it.

**S00643–S00652**

I think essentially the way you can think about this is just imagine how useful Claude Code is for writing production code, um, you know, for, for products, right? Or for engineering. Just apply that to research. That's really the best way to put it, is to think about you have these tools that are really good at writing code, they're really good at, at executing autonomously on things, and you're going, you're just setting them out to go do a lot of research and a lot of engineering work on their own. And it's almost like you can take your best, smartest researcher and you can just-- You know, we joke a lot at Anthropic, I'm like, "Oh man, if only I could clone myself," or, "If only we could clone this person." And it's almost like, cool, we just cloned this, like, incredible researcher. Not exactly, but, um, but like- ...

**S00653–S00670**

their sort of thinking and their way of operating, their way of doing research or engineering, they can now go deploy with, like, lots of hands and feet, um, and it can work around the clock, right? So that researcher can go to sleep. Claude can continue working and training in the background and can provide, you know, research results for them to review and look over in the morning. So, you can imagine how this would accelerate us, right? It would just make everything happen faster. Um, there's downsides to it as well, but I think, you know, the thing we have talked about a lot now externally and also that we work on internally is, like, never allowing Claude to be 100% in charge of that loop. You don't want to have a Claude supervising a Claude supervising a Claude training a model that will then be Claude. Like, I think there's, um, I think-- I don't think I need to explain why that just is a bad idea. But I think today, uh, if you had kind of gone back in time a year, people probably could have seen this is about where we're going or where we're going to end up if the models continue to, to sort of develop. Um, but I think it feels very viscerally different, right? It's crazy. And for people who are, you know, heavy AI users, whether you're technical or non-technical, it's like, I was in a meeting the other day, and we were trying, we're trying to do planning, right? It's the end of December. It's the beginning of December. And we're like, "Okay, I'm trying to

**S00671–S00686**

draw this diagram to explain this, like, theory of change within Anthropic," and we just add Claude to the meeting, and Claude just draws the diagram for me. And so now, whatever, I'm much less sophisticated than our researchers or engineers, but you imagine for every meeting that we're in, people are just like, "Oh, I want this thing done." It's just kind of gone and done. It's not done perfectly 100% of the time, but you can see how that's really speeding up the rate at which people are able to get their work done. Um, I think the thing-- I think in a year, the good version of what things will look like in a year is humans will be at key particular checkpoints for how we're training models and will be doing the vast majority of the checking, quality assurance, training, and safety work. So you-- To me, the place that I think you really want to be careful, taking humans 100% of the loop of the training process just feels really risky. It might be fine, um, but I th- I think you can almost think of it as, like, redundancies. It's like, if you've ever had little kids and you've worn one of those, like, those little, like, um, baby carriers, and you have, like, the loop and then you have the extra loop that you go through, I think it's just good to have two loops, right?

**S00687–S00688**

I'm having a flashback to when I had my one-year-old child, and I was like, "Let's go on a kayak," and I got in, and I immediately flipped it over. Um-

**S00689**

\[laughing\]

**S00690**

Um, but he's fine.

**S00691**

I bet your wife was really happy about this. \[laughing\]

**S00692–S00696**

Fortunately, I didn't tell her, and he was too young to be able to explain it. I just, like, he got wet. Dried him off, brought him inside. Um, everything was good. It's really interesting talking to you because, you know, obviously, I've listened to your, your podcast, and I've read up on you, but I listen to your brother a lot more.

**S00697**

Mm.

**S00698**

Right? Because he's out there, and he's sort of so worried.

**S00699**

Mm.

**S00700–S00705**

Right? And he's so existential, and I was just yesterday watching the clip in CBS where he's like, "Maybe the government should take over Anthropic." And you're just rational, we're moving along, we've got these people, we're doing it, we've got it under control. You know, garbage truck drivers, they're using AI. Like, \[audience laughing\] explain a little more of this dynamic between the, the two of you. I, I'm, I'm, I'm sitting here, I'm like, it's a little, it's honestly a little, little surprising.

**S00706–S00719**

Hmm. You know, I think, um, I think Dario and I both hold light and shade, but we just hold them in different proportions. And some of it might just be, um, just an orientation thing, just a, a personality component, but I, I, I tend to be an optimist. That doesn't mean I don't have a healthy sense of concern, right? The reason we founded Anthropic is because we are like, we think the risks are real, and we have made ourselves more unpopular by talking about the risks often in ways that are quite unflattering to us. Like, why would we do that if we didn't think that they were true? Um, but I think I personally feel like I have so much hope and faith in what I think this technology is going to enable for people that I think it would be very wrong and very sad if, if we didn't find a way to get through this part well and get to the other side. And I think if there's one company, I'm obviously biased, but if I think there's one company that's going to do that the right way, I think it's Anthropic. That's the whole reason we founded the company was to be able to try and do this the right way.

**S00720**

What's the most intense argument you've had with him that you can tell us about?

**S00721**

Does it have to be work-related?

**S00722–S00723**

That would be much more interesting. I mean, unless it's, like, somehow evocative and telling otherwise.

**S00724**

The most-

**S00725**

But you must, like, you must just-- There must be times, like-

**S00726**

Yeah.

**S00727**

You would be much harder to satirize on Saturday Night Live, right?

**S00728**

Yeah.

**S00729**

There must be times where you-

**S00730–S00731**

I hope so. Please, I feel like this is not a call to action for anyone listening outside of-

**S00732–S00733**

But there must be times where you're like, "Dario, stop." Like, "We've got this under control. We're just-"

**S00734**

Yeah.

**S00735**

Or, "Evan, don't tweet that." Like...

**S00736–S00746**

Yeah. Um, you know, I would probably say the class of disagreements we tend to have is more about the how than the what. And so, um, I think Dario-- I think it's related to tie back to kind of one of your first questions around ambition and success. You know, when Dario was like, "This is the thing, work on the thing," he has this incredible ability to just orient, whoop, whoop, whoop, whoop, whoop, the whole company to that thing. And that's amazing. But sometimes we have to do more than one thing. And so I think the class of disagreements is often like, how do we move to doing this thing, and who are the people that are doing this thing, and, like, how do we kind of get them there? And just, like, what is the value and sort of the stability of all of the things that are going on day to day and not disrupting them? That's kind of the class of disagreement we probably have most often.

**S00747–S00753**

All right. We're, we're approaching the end of this. Tell me, you know, I just had this conversation with, with, with Jay Carney, and we're-- One of the things we were talking about is why the public turned against AI, right? So many people are unhappy with AI. We're so unhappy with data centers. What do you want to have happen, or what would be the best case scenario? What could happen in the next year that would change that perception so that the public is actually like, "Oh, wait, we love this thing"?

**S00754–S00755**

So, I think there's, I think there's a couple of pieces to this. So, you know, one is, um, I do think that the sort of broad perception of AI does vary a lot depending

**S00756–S00766**

on where you are in the world, which I think is important. Um, I think in particular, you know, we've done these really interesting surveys, right, where we, we talk, we just talk to regular people. We've done these very wide-scale, um, qualitative surveys with people around the globe. And what we find is that the most anxiety around AI resides in the United States and Europe, primarily. If you go into the Global South, if you go to most parts of Asia, people are actually extremely optimistic about artificial intelligence. I'm not remotely trying to say that one of those groups is right and one of them is wrong at all, but I think it's just an interesting question to say, you know, if this was the type of thing that literally everyone around the globe was like, "It's terrible, and here are the things we're worried about," um, I think that would, I think that would maybe paint a slightly different picture.

**S00767–S00783**

But I think when I think about, you know, what is it our job to do as the people developing this technology in the next year, to me, it's like we need to engage with the people who are concerned about artificial intelligence and, like, work together to hear them. Like, I think it's our job to legitimately say, "W- we are also worried about AI." I don't think it's irrational for people to be concerned about AI. Anthropic's sort of entire existence is sort of founded on this idea that there is a healthy amount of worry that many of us should have because the benefits are huge and the risks are real. And so I think it is actually incumbent upon us, it's our job to say, "Here is how we are going to get through this safely. We are not going to gamble with your future. We won't. And this is how we're gonna do that." And, like, that is our job to do. It's both to listen and also to paint a story of, like, how we're going to do this safely. And then I think the second part is, we talked today about how the benefits of AI, um, y- whatever, we use very grandiose, "It's gonna cure cancer, it's gonna do this, it's gonna do that." I happen to think a lot of those things are true, but I don't think we've done a good job describing how artificial intelligence is actually helping real people today. The medical breakthroughs that we are developing today, the way that Claude is helping people through our partners,

**S00784–S00787**

um, through doctors' offices that we work with, to just get people the right diagnosis, to get them the right medication, those are real positive impacts in people's lives, and I think we need to also just do a better job, um, talking about what those benefits are and, and really factoring them into the risks.

**S00788–S00801**

Let me ask you two last questions. So one is about copyright. So, Anthropic has-- Some of your peers have signed lots of partnership deals with copyright holders and media companies, and you, you've just signed one. It was the, it was the first one. Um, the way it was described to me early on by someone senior at Anthropic was, this was when you were a very small company. I talked to somebody who was on, on your earlier team, and they were like, "You know what? We're not gonna do it." I was like, "Why not?" And they're like, "Well, we have two paths, right? Like, either we're gonna become infinitely rich or we're gonna go out of business. Dealing with you copyright holders is hard and messy and confusing, so we're just gonna ignore it, and if we're infinitely rich, we'll deal with it, and if we go out of business, we won't have to deal with it." And probably not exactly what you would have wanted them to say, but it's what they said to me. My question is, how are you going to approach copyright with media companies in the years ahead now that you've, um, become successful?

**S00802–S00808**

Yeah. You know, I don't necessarily have a particularly firm answer on this. I think, you know, something that has always felt important to us, again, at a high level, is just, like, I think engaging with, you know, publishers, with creators directly in a way that's very respectful, and listening to them and trying to understand, you know, what they want, um, I-- and also what they are concerned about, right? I think this, again, kind of comes back to the question we were talking about before. I think there is a lot of understandable fear and anxiety in creative industries.

**S00809–S00817**

Um, I have a slightly atypical take, which is that I actually think a future of AI is going to enable more creativity from humans, because I fundamentally think it's one of these things that people don't want to consume AI art. Um, I don't want to consume AI art. Like, I'm a, I'm a musician, um, you know, like, long, long ago, I studied music, and I have no desire to hear music written by artificial intelligence. I don't know who d- clearly some people do, but I don't think it's the vast majority of people. And so, it- it's, it's to me this kind of broader question around, like, how do we engage with these communities and groups and understand, like, how can we be respectful, um, neighbors in these departments?

**S00818**

All right, last question, and I ask, uh, all my guests. If you had a unlimited budget,

**S00819–S00825**

what would you fund in AI? Now, the funny thing, sometimes I ask guests who have no budget, right? And I get some funny answers, like, "I'd like to form a ring that would let us launch, you know, ships into space." I had one person who said they'd buy all the data centers and shut them down. Sometimes I ask people who have lots of resources, but you're the first person I've ever asked who has lots of resources and is legally obligated to give them all away. So, what are you going to do with the 80% of the shares of Anthropic that you are now gonna give away?

**S00826–S00843**

I love that question. So, I think there's a lot of opportunity to do g- to do good, and this is something I'm really excited about, both in my own, you know, future philanthropy and, and also in, in Anthropic's, you know, public benefit fund, which of course are separate. Um, I think for us, there's a lot of things that we want to do to help enable human flourishing. Um, I actually started my career working in global health. Um, it's an area that's extremely dear to my heart. I know you're also interested in, in global development. Um, but I just think the opportunity to help make people's lives better just by improving health, if we just started there around the world, would be so dramatic, so impactful, so important. Um, I think in particular, I feel really inspired by the combination of our ability to, to give and to help. We have a lot of incredible work we're doing at Anthropic PBC around fighting the Ebola outbreak, around helping mothers get better maternal diagnoses, uh, all around the globe. And I think there's some really, really interesting kind of confluence of things where AI is going to be able to help accelerate biological research and science, um, especially if we can figure out the safeguards part of that dual use, um, to drive innovation, uh, create new, you know, treatments for diseases, and then actually having the capital to help deploy that in the places that need them most, both in the United States and around the globe. I think that's

**S00844–S00846**

gonna be a huge opportunity. That's what I'm personally most excited about. Um, but I think there's going to be a huge amount of good that we're gonna be able to do, both with AI directly and just with our philanthropic giving.

**S00847–S00851**

You know, the first, uh, tech story I ever wrote that I was proud of was about, uh, wheelchairs in Ghana, and it was about how to design wheelchairs that actually work in Ghana, because all the wheelchairs that were donated didn't work. They, like, worked in American linoleum floors, but not in the Ghanaian, Ghanaian streets. All right. Thank you so much, Daniela Amodei.

**S00852**

Thank you.

**S00853–S00855**

Fabulous to talk with you. To hear more conversations from the event, be sure to subscribe wherever you watch or listen to podcasts. We'll have more episodes from LA coming up. Thanks for checking out The Most Interesting Thing in AI. \[outro music\]

END OF TRANSCRIPT | Episode: Youtube-jqqFdn\_EB6E-c5aee43aff0b | Revision: r1 | ASR fingerprint: blake3:f10cc7cf6f5c3060ab624cd62c1cf5d03ff9a96e85c36d12eb82dffce655ffd1 | Schema: compact-v3 | Segments: 855 (S00001–S00855) | Segments fingerprint: blake3:aac6732c7fb83f407ffbe28389fb123516bf89adf7f939e223a1dbff51e439a0
