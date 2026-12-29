# Summary

Bryan Cantrill 以团队花数周追查电压调节器固件故障为例，强调解决真实工程问题有赖协作、品格和韧性。Liron 质疑这些能力是否只有人类具备，并追问未来 AI 能否协调多种专长、反复试验。两人对工程复杂性能否限制超级智能的现实影响持不同看法。

Source: https://lironshapira.substack.com/p/superintelligent-ai-vs-real-world#transcript


---

# Superintelligent AI vs. Real-World Engineering | Liron Reacts to Bryan Cantrill

Doom Debates · 2025-01-31

## Transcript

*Substack · Published recording transcript. Speaker labels and wording follow the original track.*

**SPEAKER_02** *00:00:00*

these problems had nothing to do with our collective intelligence as a team we've got a terrific team but it's a lot more than just intelligence we had to summon the elements of our character not our intelligence but if you were smarter then you

**SPEAKER_01** *00:00:16*

wouldn't need a teammate in this scenario right i hate to say it but it's a skill issue

**SPEAKER_00** *00:00:28*

Hey there, Doom Debates listeners. One of the places where people get off the Doom train, where they stop being convinced that AI can rapidly overpower us and be uncontrollable and lead to doom, one of those places is in the idea that engineering in the physical world is so hard, they think there might not be a lot of headroom above human-level engineering just because the physical universe is so complex that you have to just monkey around with the details and go iteratively and have pretty slow feedback loops. That's basically some people's position. One person who represents that stop on the Doom train is Brian Cantrell. Brian is one of the co-founders of Oxide Computer,

**SPEAKER_00** *00:01:05*

a company that builds hardware and software to let you manage your own on-premise cloud so you don't have to rely on Amazon's cloud. You can just have your own cloud that's flexible, but it's made out of your own hardware. It's pretty cool. In November 2023, Brian gave an interesting talk where he basically argues that we don't have to worry about super intelligent AI because engineering is going to be so hard that it's not going to run circles around humanity. And then back in December 2023, a little over a year ago, before I had my own podcast, I recorded a reaction to that video. So I'm going to go ahead and play it for you now. I'm turning it into a Doom Debates episode.

**SPEAKER_00** *00:01:39*

So take a look, listen to both of our arguments. Let me know in the comments who you think is more convincing. And if you want to do me a solid, go to youtube.com slash at Doom Debates. Subscribe on YouTube. Go to my sub stack, DoomDebates.com. Make sure to also subscribe there. And if you want to do the trifecta, search Doom Debates in your podcast player and subscribe there as well. Thank you very much. Now let's get to it.

**SPEAKER_01** *00:02:05*

All right, I'm going to watch this talk by Brian Cantrell, and I will tell you my reactions and counter-arguments. It's called Intelligence is Not Enough, Monktoberfest 2023. It's from three weeks ago, so sometime in November.

**SPEAKER_02** *00:02:23*

Hey everyone, I'm Brian Cantrell. It's great to be back at Monctoberfest. Steven, you often say that this is an opportunity for us to have those conversations, get those presentations that we never see or hear anywhere else that are very important. I think it's been great. What a terrific lineup we've had today. And a lot of really important conversations, important presentations. So we say that Monktoberfest always starts with a tweet. Certainly, I think most of my presentations here have always started with a tweet. In truth, they start with being, or I guess a post on X now. In truth, they actually start with being trolled. And this year is no exception.

**SPEAKER_02** *00:03:07*

So this is not a single tweet. I'm just actually picking a representative tweet. This is actually a whole flotilla of internet garbage that I have been unspeakably trolled by. And I'm sorry that I've been so trolled by that I'm going to drag you down with me into a little bit of a rabble.

**SPEAKER_01** *00:03:31*

Okay, it's not trolling if the person expressing the opinion is just authentically communicating their position, right? Trolling is just to get a reaction from the other person, where if you're shifting your position according to the reaction you're getting, and then you're changing what you're arguing for, that's much more trolling than if you're just saying an unpopular position.

**SPEAKER_02** *00:03:49*

Of course, it's like it's post-Musk Twitter, so we can't even fit a tweet on a screen. I literally can't even be trolled by a tweet properly anymore because I can't even fit it on a screen. So this is a very long post. I'm going to go through parts of it. But the gist of it is that this is a person, a well-meaning person, who has reluctantly come to the support of this initiative that we saw in the spring all AI, that AI is scary, and we must pause all AI research. And this is saying that this is going to be extremely unpopular in my circles that we pause AI. In fact, I shared the aesthetics of E slash ACC.

**SPEAKER_02** *00:04:39*

If you don't know what that is, I'm really sorry to have to, this is one of these things on the internet that are terrible.

**SPEAKER_01** *00:04:46*

Okay, I like that he's also not into EAC, so he's in his own position, I guess.

**SPEAKER_02** *00:04:52*

This is something called effective accelerationism. This is like, imagine that Adam Smith and Roku's Basilisk had a baby. and then they were all like capitalist superfans. I'm not going to talk anymore about that, but you can waste a lot of time on the internet that way. So this person's describing, they lean libertarian, I'm generally extremely anti-regulation. It's like, okay, are you also extremely like anti-health department and anti-OSHA? Okay, I hope you appreciate some of the advantages that regulation's brought to you. I'm anti-big government, blah, blah, blah, pro-progress, yeah, yeah, yeah. So, but why do you still support this?

**SPEAKER_01** *00:05:34*

You know, the three of us, me, Flo Carvello, Brian, we're three peas in a pod here, right? It's like we're all very tech by nature, right? Techno-optimist, hackers a little bit, right? We, you know, we don't, none of us like regulation, right? So I do feel like we come on this from the same background. It's just that our beliefs about how doomed we are have led us to separate outcomes here. Pause and AI.

**SPEAKER_02** *00:05:55*

This gets to the gist of what I want to talk about. uh that the intelligence is the most powerful force in the world i say and we are about to give a nuclear weapon to everyone on earth without giving it much thought because of vibes Now look, I'm an Xer, and so I understand the desire for millennials and Zoomers to use nuclear weapons metaphorically, but I grew up under the actual threat of nuclear weapons, so could you pick a different metaphor, please?

**SPEAKER_01** *00:06:35*

come on man the threat of nuclear weapons is very real right i mean we're not out of the woods here with nuclear weapons right you got russia the war in ukraine right you got north korea i mean i feel you right nuclear weapons threat is

**SPEAKER_02** *00:06:46*

underrated but like actually this is not actually meant as a metaphor this is actually meant literally there's a literal concern that we are giving everyone a literal nuclear weapon because of vibes Because no substantial counter argument has been offered to the existential risk concerns. What existential risk concerns? So again, I apologize if I'm the one, hopefully I'm not, but if I'm the one to have to break it to you, There is a disturbing outgrowth of the internet that believes that these computer programs that we are developing pose an existential risk to humanity,

**SPEAKER_02** *00:07:33*

extinction risk. And you're like, does the word extinction mean something? Is this a metaphor? No, no, we're talking literal extinction, death of all humanity.

**SPEAKER_01** *00:07:44*

I think that we're coming to the end of the era where you can like introduce the extinction topic in that tone, right? Because it's just, it's becoming so mainstream in surveys of America. Or if you look at, you know, not just the general population, if you look at who signed that one sentence letter saying, yeah, AI is an existential risk comparable to nuclear weapons, it's just becoming such a mainstream view that going to a conference and being like, that's right, they think it's existential. There's just not, I don't think there's going to be a lot more time to say it in that term.

**SPEAKER_02** *00:08:14*

Because of the outgrowth of AI. And how could they possibly, well, no substantial counter-argument has been offered to the extinction risk. It's like, well, no substantial counter-argument has been offered to the assertion that Harry Potter is non-fiction either. It doesn't make it non-fiction, actually. But...

**SPEAKER_01** *00:08:36*

That's fair, right? I mean, no substantial counterargument is an instance where you're kind of not being charitable to the opposition, right? So I wouldn't go that far, right? I think there's smart people, and he even name checks Quentin Pope, Flo does here in this tweet. So I will say that there have been substantial counterarguments, right? And you've got people like Robin Hanson, who everything they say is substantial, right? He's one of the greats of our time. So I wouldn't go that far flow, but I get where flow's coming from where I will say personally when I read the counter arguments, they do seem a lot shallower, right? So I intuitively get the idea that,

**SPEAKER_01** *00:09:11*

like, when I'm reading Eliezer Yudkowsky's large corpus, I'm like, wow, this really holds together, right? There's a lot of interconnecting beliefs. There's a lot of disjoint reasons why things are going to go bad by default. And then when I read the other side, I'm like, okay, it doesn't seem like you've spent quite as much time thinking about this. It seems like I don't get how you're drawing the conclusion of low probability. So, like, I get where Flo's coming from, but I'm going to concede Brian's point that...

**SPEAKER_02** *00:09:35*

Yeah, I wouldn't put it that way. EAC is not serious people. It's like, okay, not serious people. All right, we'll take that apart in a second here. And it's increasingly obvious that Asia...

**SPEAKER_01** *00:09:46*

I like how all three of us agree that AGI is very close. In fact,

**SPEAKER_02** *00:09:50*

I know from other researchers from top labs who think it's basically here and that right now we are in a slow takeoff. To be clear, to be clear, there may be a 95% plus chance that AGI goes extremely well, but 5% chance of annihilation is much too high and more than enough for a pause. What's the big rush? Okay, where do these numbers come from? And this is this thing, this has become this kind of popular idea of what is your P-doom, is what they call it. Probability of doom. What's your P-doom? My P-doom is 5%. And there are actual serious people who are engaging in this discussion without, I don't think, any serious thinking. Kevin Roos is a reporter for the New York Times who I adore.

**SPEAKER_02** *00:10:35*

I think Kevin Roos is terrific. Kevin Roos says, my P-doom is about 5%. Why, Kevin Roos? Why not 2% or 1% or 1 millionth of 1%? Where does 5% come from?

**SPEAKER_01** *00:10:49*

I mean, I think if you hear a bunch of luminaries saying that their PDOOM is 10%, 25%, and you hear that this is now a serious debate, and you don't necessarily know the details of the topic, but to snap your own PDOOM to somewhere in the same ballpark, I think is a lot more reasonable than being like, my PDOOM is one one millionth of a percent. It's like, I think you might be missing something, right? And there's such a thing as a probability that represents that you're just not confident. Right. So some probabilities are just more in the right ballpark of, hey, I'm not confident what I should think. Right. Like five percent is in that right ballpark.

**SPEAKER_01** *00:11:21*

Arguably 20 percent is in that ballpark. Maybe one percent is in that ballpark. One one millionth of a percent. You're not even talking in the right ballpark. Right. So there's something here in terms of orders of magnitude that is a meaningful distinction.

**SPEAKER_02** *00:11:33*

I hope you're wrong, too. All right. So. I wanted to take this apart. First, I want to talk about the word serious. This tweet uses the word serious like three different times, mainly to deride the enemies of the Twitterer, and I understand that, but it's not honestly clear what serious means in the context of someone who's equating a computer program with nuclear weapons. These are not the same thing, or accuses anyone who disagrees with this assessment of just vibes, or we're talking about human extinction.

**SPEAKER_01** *00:12:03*

human extinction yeah so i'll concede the point that it's not a fair tactic to just call the other side not serious right it doesn't object level uh argue what's being argued um i can also see flow side of of just like you know the the ex people it's like it there is more of that making up the argument on the spot i think on the other side right so you can call that not serious but You know, Brian's got a valid point here. And, you know, both sides can easily accuse the other of being unserious, right? It's just something you can say in any argument. It's like the meme I posted of all the Spider-Mans pointing at each other. Except in my meme, they didn't say unserious.

**SPEAKER_01** *00:12:42*

They said midwit. But it's the idea of it's a symmetrical weapon, right? So you can't just go around calling somebody unserious. That's not a substantive objection.

**SPEAKER_02** *00:12:49*

I mean... Can we have a little more reverence for our shared ancestry, please? Like, don't you think that our shared ancestors from 5,000 years ago or 10,000 years ago would be like, wait a minute, sorry, what? Do you not understand, like, how hard? We colonized this planet from the Arctic to the Pacific Ocean to Easter Island, and you're worried about extinction? Like, okay, like, let's have some reverence here.

**SPEAKER_01** *00:13:20*

I mean, yeah, we have reverence for our ancestors, right? We're saying there's like a 90% chance we're going to survive.

**SPEAKER_02** *00:13:25*

So there's a serious question. Why should we treat this seriously at all? Why should we treat the fear of extinction at the hand of a computer program is so absurd that at some level it does not merit serious consideration. It is an outlandish claim that is not well supported by any...

**SPEAKER_01** *00:13:47*

I think we're at the point where you're gonna have to put that in the conclusion of your argument, right? You're gonna first have to object-level argue why all the claims are nonsensical, and then at the end, you could be like, in conclusion, this is not serious. But it's just, you can't surface level call it nonserious anymore.

**SPEAKER_02** *00:14:01*

But there are reasons to treat it seriously. Now, first of all, one reason to treat it seriously is, well, this could be a serious concern. Fear of technology is not new, and it's not always poorly placed. It can be well-founded. I mean, I saw an excellent talk this morning about Fukushima, and clearly there are reasons to carefully consider...

**SPEAKER_01** *00:14:21*

Yeah, so nuclear energy is a really good historical precedent for a well-founded fear of technology, right? Probably the best one, although there's also biotech. So, you know, that's worth hitting on for sure.

**SPEAKER_02** *00:14:33*

And fears can be very legitimate. And the... New technologies often can have unintended consequences. We want to explore those. Those can merit consideration. So the seriousness does merit consideration, but there's another reason to consider this seriously. Because those folks that believe in AI-based extinction risk are advocating for things that are scary. They are advocating for the AI pause. If you read serious...

**SPEAKER_01** *00:15:04*

Yeah, I mean, we are, and it sucks, right? And we're only doing it because we think it's already scary.

**SPEAKER_02** *00:15:08*

What the AI pause is, it is brazenly authoritarian. It has to be. It has to be. And the folks that are talking this way about restricting what a computer program can do, which is pretty scary, violating what many people view as natural rights, that is one step away from violence. and indeed disconcertingly this rhetoric does escalate i mean i would push back

**SPEAKER_01** *00:15:39*

that uh authoritarianism is one step away from violence right i mean it's it's a form um and you know even authoritarianism is not the best characterization but if you're talking about something like an internationally enforced ban on a certain level of compute where if somebody violates the ban the ban needs to be enforced enforcement in that situation requires violence then yes, there's a general principle that governmental power comes from the threat of violence. So if that's what he means by one step away from violence, sure. And if it's brazenly authoritarian to have a centralized ban, the same as a nuclear proliferation ban, right? If that's brazenly authoritarian, that we don't let...

**SPEAKER_01** *00:16:15*

iran get nukes or we try right then then yes then i agree that we should control

**SPEAKER_02** *00:16:21*

gpus and those who who would violate the international embargo on gpus yes we should bomb their data centers in fact we should preemptively strike their data centers it's like

**SPEAKER_01** *00:16:36*

I mean, you know, the definition of preemptive is open to interpretation, right? I would say if you've amassed enough compute to do damage, is it really preemptive to strike or enforce the policy of the violence? If it can't be peacefully settled, then yeah, sure. I just want to zoom out a little and just make the general point that like, if you don't buy that we're doomed, and then you follow the Doomer's recommendations, then of course the Doomer's look completely insane, right? Why would anybody ever enforce a policy on a data center using violence? I agree, right? So his reaction is calibrated if you just dismiss the Doomer's main claim. Then yeah, all the recommendations are insane.

**SPEAKER_02** *00:17:14*

Turn it down. We're talking about a preemptive strike on a data center because they have, where are we? Because of a computer program. And it's like, no, but no one will offer a serious counter argument. All right, here I am. Please don't bomb the data centers. Let us, can we please, please, please, please, please turn it down. So this rhetoric is scary. And you're scaring the children. We need to actually, Talk about this. Let's talk about this seriously for a bit. And then I want to get to what actually underlines real engineering. So when you take apart these AGI-based extinction risks, these fears, where do they come from? Well, the first thing is a computer program could get ahold of nuclear weapons.

**SPEAKER_02** *00:17:57*

Stop it, you're cheating. You can't do that. You could justify any fear for getting ahold of nuclear weapons. In fact, nuclear weapons, as it turns out, We actually had a lot of people thinking about that. It's a nuclear weapon, actually. It does a lot of damage. Pretty clear. We actually spent a whole bunch of time, and really indisputably serious people spent a lot of time on nuclear nonproliferation. So we're going to leave that one aside. You're not allowed...

**SPEAKER_01** *00:18:22*

Okay, a lot of really serious people spend a lot of time on nuclear nonproliferation. I mean, you know, I just read The Doomsday Machine. I read a couple other books on nuclear proliferation, and it doesn't look like a solved problem at all, right, which is why I think nuclear risk is still like a 1% a year type of thing, you know, nuclear existential or semi-existential risk. But regardless, I don't really agree that these three bullets really capture the extinction risk because there's kind of a more intuitive... step-by-step iterative way that we go extinct, which is just like the AI just takes power just as an existence proof of a way that an AI can take power.

**SPEAKER_01** *00:18:58*

It can just do it the same way you see humans doing it, right? The same way you see people taking political power, right? I mean, you see movements growing. I mean, the IAC movement's growing, but you also see political movements growing, right? The Trump movement, obviously Hitler. I'm not saying Trump is Hitler, but like The way that humans take power, corporations are taking power, so people follow ideologies, they follow ways that they think they can get money, crypto has a lot of power. So just having a bunch of humans on your side and building an increasingly large coalition and having power over that coalition and then starting to have surveillance over that coalition or having the ability to control by punishing

**SPEAKER_01** *00:19:33*

people who aren't doing what they're supposed to and you tighten your power and you can monitor everything they're doing wrong which is a lot of the kind of control that communist China had and the CCP still has today. I mean, we're familiar with a lot of ways that humans can have power over humans. So imagine an AI just perfectly executing that playbook, suddenly it becomes very hard to kind of rebel right so now you're hinging your non-doomed scenario on saying like well some good humans will like rise up and attack it before it's too late but you got to realize i mean there's a lot of paths to power right and then eventually maybe it gets the nuclear weapons maybe it

**SPEAKER_01** *00:20:04*

builds its own nuclear weapons maybe it busts out the sci-fi but i'm just my point here is to push back against these three bullet points and be like there's a lot of

**SPEAKER_02** *00:20:11*

these incredible the computer program is just going to control nuclear weapons come on like go watch war games if you haven't already please Well, then we're going to actually land on two other things. Well, I think that a computer program can make a novel bioweapon. I don't think that reflects some kind of misunderstanding of how complicated a bioweapon is. Encourage folks to read a book called Biohazard by Ken Albeck about the Soviet Union's bioweapons program. And there were a whole lot of accidents that happened when you make bioweapons. I think a novel bioweapon is actually a little bit harder for a computer program to pull off than you might think,

**SPEAKER_02** *00:20:47*

or the computer program is gonna develop novel molecular nanotechnology. You're like, this again? So if you are of my generation, if you've ever heard the term gray goo, was a K. Eric Drexlerism from the late 90s about how we're gonna have these nanobots that can make smaller nanobots that can make smaller nanobots that can all turn into weapons that can turn us into gray goo. And of course, the military gets very sexually excited when they hear all this. So they're like, oh, gray goo, tell me more. And K. Eric Drexler would say, look, famously would say, a cow takes grass and turns it into steak. Why can't we make a weapon that turns you into gray goo?

**SPEAKER_02** *00:21:28*

And this got people very, very excited. And it got, as a young technologist, I'm not excited about the gray goo bit, but I'm like, molecular nanotechnology sounds interesting. And I am embarrassed to say that I read an entire book on nanotechnology before I realized that none of it had been reduced to practice. Actually, nothing had been built at all.

**SPEAKER_01** *00:21:52*

Right, because we're talking about future technological progress driven by a higher IQ mind, right? So there has to be some level of extrapolation here, right? I mean, if you just think about, I was alive in the 90s, right? And when I hold an iPhone today, I still remember how impossible that seemed to ever have a device like that in my childhood, right? I mean, my first reaction would be like, wow, a color screen, right? Like, it's hard to remember how far we've come.

**SPEAKER_02** *00:22:17*

This was all just like... could be maybe and this was all effectively hypothetical as it turns out there are a whole bunch of reasons why molecular nanotechnology and molecular based machines are really really hard is it wet chemistry or dry chemistry because if it's wet chemistry it's in water and that immediately takes off a lot of elements that you want to build your little machines out of yeah you can't bit them out of those not soluble in water So is it wet chemistry or dry chemistry? It's like, oh, I think maybe it's dry chemistry. Oh, you're going to invent a new branch of chemistry that we've been working on for roughly 400 years and made no progress on?

**SPEAKER_02** *00:22:49*

That's good to know. So it's like, oh, Jesus Christ, nanotechnology is back again. So when people talk about extinction risk due to these two things, I mean, I think it's a bit ridiculous, but they do have something in common that's really important. And what they have in common is this idea of...

**SPEAKER_01** *00:23:09*

Yeah, I mean, look, imagine asking somebody in the year 1900 to describe a modern computer chip and a modern computer chip fab, right? It's like, oh yeah, we're just going to etch circuits, right, on the nanoscale. It's like, what are you talking about, right? I mean, to describe today's technology to somebody in 1900, which isn't that long ago, it's a few generations, it's crazy stuff what we're doing today, how we're building things. And then in terms of like wet chemistry, dry chemistry, I don't know, right? It's not my area of expertise, but when I look at what biology has accomplished, right? You look at algae, you look at the cells in our body. I mean, that's some crazy stuff, right?

**SPEAKER_01** *00:23:46*

That's crazy nanotech, which you get with biology. And I just don't think that biology... is finding the global optimum here. It's a certain type of search process. It has major limitations, as we know. When you look at any dimension that humans try to out-optimize for on the macro scale, you're never going to have a biological organism that flies faster than a human plane. It just doesn't happen. It's not going to go to space better than a human rocket. It's maybe something like the eye versus a camera. I don't know who's winning that race, but I think on a lot of dimensions, cameras are winning. I would bet on the camera at this point because we really are.

**SPEAKER_01** *00:24:21*

We're solving the fundamental problem of what cameras need to do, whatever you want to optimize the camera for. You want to just use a synthetic camera. We generally tend to out-engineer biology on various dimensions. And so when I think about nanotechnology, I just think about like, okay, Human engineering beating evolution, but on a smaller scale. That's the high-level reason why I think something is going to exist, even if I can't tell you what kind of chemistry exists today.

**SPEAKER_02** *00:24:44*

Super intelligent engineering. The AI will make weapons. That is how it will slay us. It will lead to our extinction. And it will not just kill, by the way, some humans, but all of them. That's what extinction means. You have to kill all the humans. That's a lot of humans to kill. So you're going to...

**SPEAKER_01** *00:25:07*

Yeah, I mean, it's true that it's hard to kill all humans in one fell swoop, right? So if you want to describe a scenario where only like a month passes and all the humans are dead, you pretty much have to bust out sci-fi, right? Otherwise, there is going to be enough pushback if you try to use ordinary seeming means. That said, if you want to give yourself a few years or a couple decades to transfer power fully, then it becomes a lot easier, right? Because that's the scale of human movements, right? So you just start a movement, you just use ordinary, you can do it through a text terminal, right, to other humans. It becomes... You know, too easy, right?

**SPEAKER_01** *00:25:39*

But if you just want to do it in a month, then yeah, you probably need to bust out some sci-fi. You probably need, like, a virus that lies dormant in all the people and then activates, you know, rapidly. Or you need, like, a swarm of nanobots flying around the air. Like, you do need to bust out sci-fi.

**SPEAKER_02** *00:25:52*

You, AI computer program, you're going to make weapons. And let's leave aside the gazillions of questions that that assertion would give rise to, like... Really? Like, that's the AI's, like, that's its motivation? It wants to, like, kill us all? Seems strange. How does it get the means of production? I mean, as my daughter is fond of saying whenever this comes up about AI taking over the world, she's like, it has no arms or legs. Like, that's a deeper point than you might realize. It has no arms or legs, and it's like the lack of arms and legs becomes really load-bearing when you want to kill all humans.

**SPEAKER_01** *00:26:25*

I mean, there's two types of arms and legs, right? So the first type is just imagine robots getting a little bit more agile, right? So you've got Tesla Optimus or just like, you know, the new stuff coming out of probably not Boston Robotics, but you get the idea. I mean, these videos are coming out of super agile robots, right? The military is building them, hobbyists are building them, like they're going to happen. They're probably less than a decade away. It might even be a year or two away. And then the other answer to where are the arms or legs is just humans, right? I mean, just imagine you have humans working for you. You give the humans tasks. They use their arms or legs to do the tasks.

**SPEAKER_01** *00:26:56*

They might even think that their boss is a human, right? There's so many humans who think that they're working for humans today, and they probably are, but they haven't really confirmed that in meat space, right? I mean, I personally run a company where all the employees are remote, right? So they've never met me in person. I could be an AI, right? So they're my arms and legs effectively. Okay.

**SPEAKER_02** *00:27:14*

And then also, also, also, also, let's leave aside human adaptability. Let's just factor that one out because that one's, by the way, huge. And I mean, can you imagine, honestly, it's like kind of fun to fantasize about, you know, things feel so fractured and we're constantly in, you know, we got all these tribes as humans. We're constantly fighting against one another. Can you imagine if we are all united by the cause of fighting the computer program? You'll be all...

**SPEAKER_01** *00:27:43*

Yeah, but imagine if everybody has an 80 IQ, how good is that unity going to do when you can't think about how you're going to outmaneuver the AI, right? We're really lucky that some of us humans have three digit IQs, right? But similarly, imagine the AI is having a single AI with a lot of copies, but it has a 500 IQ and it's going to be united with itself. Awesome.

**SPEAKER_02** *00:28:02*

It would just feel like it would feel like unequivocal. I mean, there's no like war crime against a computer program. Like, let's go to town on that thing. We would take we would take all of our significant human powers and focus it on thwarting the computer program. Now that is a fantasia. Actually, now I am getting excited. But let's let's it's not going to cut it.

**SPEAKER_01** *00:28:23*

It's like, again, extrapolate. Right. The three-digit IQ humans are doing all the work, right? The 80 IQ humans are just not contributing that much to the war against the AI in this scenario, in my opinion, right? So just extrapolate. What if you had four-digit AI fighting?

**SPEAKER_02** *00:28:35*

For that, let's ignore the countermeasures. Let's ignore resilience. I want to focus on just one thing, one super thin thing, and I want to focus on what it takes to actually do engineering, which is to say to take the constraints of the physical world, mathematical reality, and make things.

**SPEAKER_01** *00:28:55*

Yeah. And again, people with two digit IQs are going to have a lot of difficulty with this kind of engineering, right? So you're already implicitly cutting off half the human species here. That is engineering.

**SPEAKER_02** *00:29:05*

And the thing about engineering, and this is kind of the question we should be asking, if we're afraid of super intelligence and super intelligent engineering, we have to ask ourselves, is engineering an act of intelligence alone? Is that what makes an engineer hyper super intelligence because there are very few engineers with an iq of 80. there are very few engineers i really can't speak to novel bioweapons i i can't speak to reviving molecular nanotechnology other than as someone who was who was kind of burned by it in the late 90s as an enthusiast i can't really speak to that stuff but i actually do have a bunch of recent experience building something really

**SPEAKER_02** *00:29:49*

big and really hard as an act of collective engineering And this is this computer company that I started, despite my inability to connect the projector. I started a computer company four years ago. I'm actually really glad that Mike Olson and Steven O'Grady are both in the room, because Mike and Steven shared a very important property when I first pitched them on Oxide. They both independently, didn't meet them at the same time, independently, and I don't think they talked to one another, I don't think they collaborated on this, so I think we can fairly say that this happened on its own independently in each. Their reactions were hard belly laughter when I said what we wanted to go do.

**SPEAKER_02** *00:30:29*

And it is a huge credit to them, and it's hard for me to emphasize this, this was not derisive laughter. It was kind of a, like, glorious laughter. Like, of course you are. You delightful fool. This is great. And it was, I mean, because what we were doing was kind of bonkers. We were the first computer company in really a generation trying to deliver the innovations to the mainstream enterprise with the hyperscalers that developed for themselves. So this is actually a tweet from one of our first engineers are in Rootsal at Oxide. And this is the literal napkin that he had as we're beginning to figure out what the network is going to look like. There's no cabling in here because all the cabling is on a cable backplane.

**SPEAKER_02** *00:31:12*

And we went from this to this. And it works. And it boots. And it's awesome. And you might look at that and say like, wow, it's awesome. That's great. I think I could do that. I mean, that just seems, it's right there, it's working. It's like, yes, that's because that glorious machine hides from you the pain, the near-death experiences, the failures, over and over and over again on the way to getting to this thing. Because there is so much failure that it took to get here. And surmounting that was more than an act.

**SPEAKER_01** *00:31:53*

You know, I hate to say it, but in some sense, it's a skill issue, right? And don't get me wrong, I don't think that I could do it better than you, but, you know, humans don't have the greatest engineering skills compared to the logical optimum, right, of an engineer built from the ground up.

**SPEAKER_02** *00:32:07*

Intelligence. So this is hard, if I need to say this. Building a new, so this is a new computer, so we did our own board design, we did our own switch, we did our own high-speed backplane, we did all the software from the lowest levels of firmware all the way up to the control plane. it is hard and it is complicated. However, it is engineering, not science. I assert that as hard as what we did is, it is easier than a bioweapon, and it is easier than molecular nanotechnology. And I also think it's something that the AI would covet. One of my favorite first replies to when we tweeted out that we had shipped our first rack and tweeted out the rack, my favorite reply was,

**SPEAKER_02** *00:32:52*

reported for pornography, which I thought was great. Our AI overlords, when they look at that rack, they're like, oh, that rack is looking... Yeah, I want that rack. So I think that the AI is going to want to actually build one of these for its own. And I got some news for it. It's going to be...

**SPEAKER_01** *00:33:13*

Well, I disagree with that because I think that there's more than enough hardware in the world to run a lot of intelligence. That seems pretty clear to me. Not the first generation that we have, right? So if we make GPT-5 and it requires 10x the scale of GPT-4, maybe it's hard to fit that in today's top data centers, so they're building bigger data centers. I get that. But at the end of the day, once you do a little algorithmic optimization, right, everybody knows that today's LLMs are just not optimized, right? They're using way more resources. They're memorizing a bunch of stuff they don't necessarily need to memorize. It's just, I mean, you know, it's first generation or it's early generation stuff.

**SPEAKER_01** *00:33:50*

The reason I know it's going to compress down besides the idea that just software in general tends to compress down is because I look at the human brain, right? 12 watts and 20 hertz, right? Compared to many megawatts and multiple gigahertz, right? With also a lot of parallelism. I mean, there's clearly orders of magnitude here that one day, maybe humans won't be alive for that day, but one day a single laptop should be enough to have a superintelligence running on it. I would be pretty shocked if the most optimized superintelligence can't run on a MacBook when... You know, a 150 IQ Einstein we've seen can run on some freaking chemical neurotransmitters at

**SPEAKER_01** *00:34:34*

20 hertz inside of a brain on 12 watts, right? That's crazy to me that Einstein can run with those power requirements using moving parts, right? Insane architecture, and now you're telling me that a superintelligence can't run on a laptop? That doesn't really compute for me. because we also know that you don't have to run the same architecture that Einstein had, right? We know that you can build it from the ground up to do, you know, reasoning well, to not have to like do a million hacks to reason well, but to have like Bayesian reasoning built from the ground up so that you don't need Francis Bacon to come and teach you the scientific method. You just, you're hardwired.

**SPEAKER_01** *00:35:07*

It's your default modality, right? To put a Bayesian probability on everything. Like stuff like that is why I think that AI doesn't need to go and rebuild hardware. Like, it has plenty of hardware on day one. It has an enormous hardware overhang, if only it has...

**SPEAKER_02** *00:35:22*

So I want to explore, and with my apologies in advance, especially to Norma, I want to go... deep for a moment into some of these failures into some because i i these bullets that whizzed over the ear i want to show you a bit of what the complexion looked like so uh first one the cpu did not come out of reset so we're this is a compute slide based on amd milan um bring up is is a very delicate task you do something called beeping it out to make sure that you've actually got connectivity where you expected no connectivity where you don't expect it before you power on but we had we had gone through all of our power on and the cpu did not come out of reset and this is

**SPEAKER_02** *00:36:04*

what this thing needs to do the cpu needs to do work it not coming out of reset is a serious problem and it's in a black hole we don't know where it is what we would know is that after 1.25 seconds of inactivity the cpu would effectively bounce and it would reinitialize its power cycle which is, say, the power sequencing. And the natural assumption, from our perspective, was the power is not good. Power is somehow marginal, but the power looked really, really good. And actually, we found places where it was like, it's only, like, really good and not extraordinary. Maybe that's the problem. We made the power extraordinary, and it still didn't come out of reset.

**SPEAKER_02** *00:36:36*

So we went down so many blind alleys to figure out why is the CPU not coming out of reset? AMD was very helpful to the degree that they could be, but we were all looking at our design, looking at what's happening. It's like, yeah, this CPU... should be coming at a reset. Where is it?

**SPEAKER_01** *00:36:53*

Okay, so only a human brain can solve it. No, I think the point is that you have to build this in the physical world, right? I think that's what he's getting at is if the AI were to only simulate the process of building this, this is such a crazy situation. And the strongest support for this point, I haven't heard where he's going with this, but the strongest support would be if there's kind of a abstraction boundary violation, you know, like, oh, reality has a surprising amount of detail. So if he's like, you know, oh, there's like a moth there, right? Or like some microorganism or something where, you know, the AI wouldn't have thought to model it or something.

**SPEAKER_01** *00:37:25*

That would be like the strongest point. But even then, it's like, okay, you know, those still aren't that hard to take guesses at when you're in the simulation stage.

**SPEAKER_02** *00:37:31*

And so we started doing these kind of almost blind experiments. And these experiments are really hard because they basically boil down to taking some of these non-connected pins and connecting them to either ground or VCC. And that's really painful. So this is a photo that we took of one of these experiments. This is a wire here. That's a dime. Unfortunately, in a world of like Venmo and whatever, I don't know if people know what a dime is anymore, but anyway, whatever. This is super small, and this is taking a line called KB Reset L, which is a keyboard reset signal, and taking that out to ground even though we knew it was non-connected for us. This should not affect it, and it didn't affect it.

**SPEAKER_02** *00:38:12*

That wasn't it. and it wasn't it, and it wasn't it, and it wasn't it, and we kept looking and looking and looking and looking and looking, and this was like weeks of desperate debugging. This thing doesn't come out of reset. We have no company. And we actually discovered that our voltage regulator had a firmware bug. And in particular, the CPU asks for voltage to be adjusted, and we have a terrific regulator, and it sets the voltage exactly where the CPU needs, but then neglected to send the CPU the packet that says,

**SPEAKER_01** *00:38:43*

okay i mean it's like just human things you know it's like wow you just didn't have a detailed mental model of your voltage regulator right but this is when you have an ai where it's just good at this stuff right it just has a pretty good mental model of all the components right and so it would enumerate a list of things to check in all the components right and so this hypothesis wouldn't have to be something that you have to bumble your way to with physical feedback you can just Check off on your checklist like this is not that unlikely of a hypothesis for an AI that's actually built to do this

**SPEAKER_02** *00:39:15*

So the CPU's like, I don't know, what's your problem? I'm gonna reset after 1.25 seconds. It's like, no, no, it did it, look! Look at the voltage, it's so good! Why are you, but it didn't have the packet. The CPU had no way of knowing it, and importantly, AMD's tool for verifying this, what we call STLE, a super cool tool that plugs into an AMD socket and shows you all the power margins. This thing's like, your power looks great. It's like, yeah, would you mind checking for the completion packet? Because it's not there. It's like, I don't care about the completion packet. It's like, oh yeah, the CPU does. The CPU does, please. And boy, when we discovered that,

**SPEAKER_02** *00:39:50*

and we corrected that firmware, so it was, I mean, ironically, one of the very few pieces of firmware we did not write, but had a bug in it, and when we fixed that, the CPU came out of reset. And we're gonna live. Well, we're gonna live until we hit the next one where we're gonna die, which is surely thereafter. couldn't get the nick to come out of reset uh extensive extensive validation again same thing you're going through the design vendors looking at it being like i don't know this should work like this should definitely work one of our double e's we've i have a terrific double e team i so i just as as a quick aside uh being we are a child of the pandemic from a company perspective

**SPEAKER_02** *00:40:28*

and we've been able to pull the best of the best wherever they live. So it turns out I got a bunch of great double E's from the Midwest where they all have left GE Medical. They all worked on, I myself am only going to go in a Siemens CT as long as I live because if I go into a GE CT, God is going to punish me by killing me in it. So I... But we've got these former GE engineers who are terrific. And one of these engineers is like, let me, I'm going to come out to Emeryville. We'll get this thing coming out of reset. This is one of the most optimistic people I have ever met in my life. Superlative engineer. And we work on it for the entire week and cannot get this thing to come out of reset.

**SPEAKER_02** *00:41:07*

And he's got about to board his flight. He's like, in conclusion, you should be coming out of reset. It should be coming out of reset. We did not understand why it wasn't coming out of reset.

**SPEAKER_01** *00:41:15*

So the part of human cognition that's failing here is like hypothesis generation, right? So something is wrong and you're having trouble mapping to candidate hypotheses why it might be wrong. So that particular cognitive skill I have news for you. Like, there's going to be agents that are better at that skill, right? And so, if anything, they might be telling you a story about how we made a list of the top 1,000 logical candidates, why this might be breaking, and then we checked off. One, two, three. Oh, and number 997 was it, right? And if it's not on their list, they could generate a bigger list or, like, do fewer experiments than you to get there, right?

**SPEAKER_01** *00:41:51*

So you're... Your humanness is kind of showing here.

**SPEAKER_02** *00:41:54*

As an act of desperation, we started taking a working add-in card and removing parts. And in particular, what we discovered is that if we change one of the pinstrap resistors, which changes its behavior, in particular to select the clock source, that was actually incorrectly specified by the vendor. And the vendor did not realize that actually you have a 499-ohm dependency there, not a 1K-ohm dependency there. we had a 1K ohm pull down. That difference of 501 ohms was the difference between this nit coming out of reset and not. Because we needed to have a stronger resistor to overcome the internal pull up. Reworking that with the correct resistor resulted in us, we're gonna live, we're gonna live.

**SPEAKER_02** *00:42:35*

Well, until we hit the next one. NIC transiently failed to train all PCIe lanes. So the NIC would come up, and this is transient. The NIC is coming up some of the time, but not all the time. And when it's coming up some of the time, it's coming up with some of the lanes, sometimes it's coming up with all the lanes. Sometimes the frequency is right, sometimes it's wrong. And this is happening way too frequently to have a product grueling, grueling bug. Ultimately, we were able to decode the link status and training state machine from the actual CPU. We were able to decode that to determine what was happening, but not why. What we ultimately discovered is that this card needed a second reset, a purged as a PCI reset.

**SPEAKER_02** *00:43:18*

It needed to be reset twice, and then it would operate. Well, how does this work on anything else? Well, as it turns out, we are, sadly, the hardest problem that we have solved, arguably, is not having a bias. We do all of our own lowest level platform enablement. As it turns out, that legacy bias has had a double purse in it for generations. And probably had a double purse due to a broken device from literally the 80s or 90s. It has been left in. Chelseo verified that they have had this issue in their neck for 19 years. All right, we're going to live. We're going to live. Well, not so fast.

**SPEAKER_02** *00:44:04*

So now things are going well, and we get a new revision of what we call our shark fin. This is the board that connects PCIE to the...

**SPEAKER_01** *00:44:14*

Yeah, so, I mean, this is getting a little repetitive because it's like, yeah, this is basically the art of debugging, right? And it's true in software as well as hardware. It's like, oh, my expectation has been violated, right? So what you do is you recursively check your assumptions, right? You try to put a box around, you know, you try to narrow down exactly where does your assumption first get violated, right? So when one assumption is violated, you go down a lower level of abstraction. The reason the high level of abstraction works is because the lower level works. Let's look at the lower level, right? And you can keep recursing down that. So like,

**SPEAKER_01** *00:44:45*

yeah, you're running this algorithm using the full domain of hardware that humans build. I get that. And the original premise is that AI is going to be good at this domain and it's going to be natively better than you. So when I try to get people to imagine what it's like to be good at a domain like this, to have an ease of thinking, the best metaphor I have is like vision. When you look around, you have the intuitive sense, like you're kind of seeing everything, which is an illusion, right? You're not really. But there's truth to that in that you're really good at reacting to anything in your visual field, and you're really good at making sense of things in your visual field,

**SPEAKER_01** *00:45:23*

right? So the algorithm that your eye is running is just really nicely tuned for a three-dimensional visual field, right? To get your high-level brain the right signal that it needs to really get what's going on in the world based on your visual stimulus. So I'm trying to have you imagine, you know, imagine looking at code, imagine looking at this computer and debugging this computer, but having that same fluency that you have when you look at visual signals, right? When you look at those colors, those electromagnetic waves coming into your eye, and you just have that fluency of, like, you see objects, if anything is vibrating or pulsing, you know, a little fly flapping its wings anywhere in your visual field,

**SPEAKER_01** *00:46:00*

you'll probably notice. So just imagine having that intuition when you're looking at this computing system, where zooming into the right level of abstraction, generating candidate hypotheses, it's just all fluent. You don't have to tax yourself. You don't have to shut out. With a human doing this, reading this talk, listening to this talk, again, it's clear that an ADIQ human being has no place in a talk like this. They can't follow. And so similarly, imagine augmenting your IQ a little bit more. Imagine having more fluency with this kind of cognition. And suddenly it's like, yeah, you just did something that's not that hard. You didn't need as many guess and check experiments.

**SPEAKER_01** *00:46:37*

You could have known exactly what to test at different times. And maybe not 100%, but my point is I feel like... You know, I just want to inject some some context into what the spectrum looks like right that it's possible to be looking at this through more optimized Artificially intelligent thousand IQ drives.

**SPEAKER_02** *00:46:54*

We get the new revision and nothing works We can talk to it. I made the layout our team wrong in it to took and then just to not pick on hardware exclusively, as we were about to ship, we had the week that we later named Data Corruption Week. And Data Corruption Week, the kind of reigning monarch of Data Corruption Week, was the fact that we got this rack-scale computer, we're dropping OS images down onto these compute sleds, and periodically they would appear corrupt. It's like, aye, that seems scary. It's like, yes, that's very, very scary. And so we did something, actually, when you have a bug that's that vexing, where I've got absolutely no idea what this could possibly be,

**SPEAKER_02** *00:47:38*

one important thing that I've learned over the years is add a half measure to the system that will allow you to better detect this in the future. In particular, the engineer there, I'm like, I'm going to add checksums to this image. This was a bug. AMD would say this is no s-bug. But that would be different than the user. AMD, we had a scale, I was like such a small sampling. There are so many of these issues that pose an existential risk for what we were doing. That is say, an existential risk for the artifact. If you don't fix this bug, you have nothing. Now, it's not,

**SPEAKER_01** *00:48:21*

Yeah, because you chose to build a computer from scratch. But I guess this is supposed to be analogous to something like nanotech, where it's really, you know, it's kind of a blank slate where you're kind of developing a field from scratch. So, okay, that's fair. Like, I agree that building nanotech to take over the world is well represented, arguably much harder. than building your oxide computer, so fair. So yeah, I mean, the first thing is I'll just remind you that there are these incremental paths, right? So there are affordances where you can just build on a lot of what already exists, right? So you don't need your own hardware, you can just run software.

**SPEAKER_01** *00:48:57*

So if the AI happens to be really good at software, terrible at hardware, That's no problem because the world already has a lot of data centers. You can start a movement by running out of a data center. So there's affordances in terms of just being software. There could be affordances in terms of putting together tech that already exists. You can do a lot of damage when you're just telling people to do stuff and not doing sci-fi. If you're just really charismatic and really determined and working 24-7 and tireless, you can get a lot done. You can be the CEO of a company without personally knowing all of these little details. If you just happen to be good at knowing the details of how to run a company, right?

**SPEAKER_01** *00:49:32*

So like I take his analogy and I get that it's applicable to something like nanotech. And I agree that by the time AI builds nanotech, it will also be good at building computers like this. And it will be good at debugging them in a way that was very hard for him and his team and would be impossible for a human with a two digit IQ. So that's fair.

**SPEAKER_02** *00:49:51*

You have nothing. Now, it's not, to put it in context, like, Tokyo's not in danger, to kind of contrast it to the Fukushima, I mean, I just wanna, you know, I wanna be clear about this, like, Tokyo's fine, everyone's gonna live, but you, oxide, might die. And so, they were an existential risk for us, and each one was an emergent property. not a design property of the system. For every single one of those, there is no piece of documentation. In fact, for several of those, the documentation was actively incorrect. The documentation would mislead you, because what you're looking at is an emergent property, and the breakthrough was often something that shouldn't work,

**SPEAKER_02** *00:50:38*

something that a hyper-intelligent super-being would not suggest, because it would not work.

**SPEAKER_01** *00:50:46*

Well, this is really underselling hyper-intelligent super beings, right? It's like you just have to redefine what the domain of your universe is, the domain of your problem is, right? So if by assumption you're only allowed to read manuals and assume that everything's working according to the abstractions, right, like the input-output and there's no unspecified behavior, then yes, you can stump it, right, the way you set up the problem. you know, it's kind of central to intelligence that you can give it, central to super intelligence, part of the definition of super intelligence or the part, the relevant part of super intelligence, the thing we're scared of,

**SPEAKER_01** *00:51:22*

is the idea to operate in a large domain, right? The same as humans can do it. Our brain is comfortable when the domain is large, when you can use English to ask it any sentence that can have any meaning, right? And similarly, if you're building a computer, just like we as humans can go outside of the interfaces specified by the manual, AI can do that too, right? So it just seems like he's short-selling intelligence here.

**SPEAKER_02** *00:51:42*

If it needs to be said, intelligence alone does not solve problems like this. Our...

**SPEAKER_01** *00:51:52*

And again, it's like intelligence doesn't solve it. Okay, great, like hire somebody with an ADIQ and whatever skill he has, I'm sure that'll solve it.

**SPEAKER_02** *00:51:58*

The ability to solve these problems had nothing to do with our collective intelligence as a team. We've got a terrific team, but it's a lot more than just intelligence. And in particular, for these problems and so many like them, we, and I'm sure for you in your engineering organizations, we had to summon the elements of our character. Not our intelligence. Our resilience. Wow.

**SPEAKER_01** *00:52:24*

Maybe the real intelligence was the friends we made along the way with our character.

**SPEAKER_02** *00:52:28*

Our rigor. Our optimism. Maybe the AI is like, I don't need optimism because I'm on computer programs. It's like, all right, fine. You don't need optimism. I don't see you exactly having teamwork, though. I mean, we talk about super intelligence.

**SPEAKER_01** *00:52:39*

Okay, teamwork, it's just because your brain couldn't solve it, so you needed somebody else to help. But if you were smarter, then you wouldn't need a teammate in this scenario, right? It's not inherently a multi-person problem here.

**SPEAKER_02** *00:52:48*

We're talking about like super collaboration or super teamwork. We absolutely needed teamwork, optimism, or curiosity. Wait, why is that wrong?

**SPEAKER_01** *00:52:58*

Optimism. The AI wouldn't sleep, dude. How about an AI that doesn't sleep? Were you sleeping?

**SPEAKER_02** *00:53:02*

Corruption problem on the OS images started because someone saw something that just looked wrong, like that data is not right, and it was their curiosity that led them to this burning coal fire underneath the surface. So that curiosity is really, really important. These are human attributes. And these values are so important to us. These extra intelligence values are...

**SPEAKER_01** *00:53:28*

Yeah, it's also a human attribute to have a brain that barely works to do engineering. Sorry for the ADIQ folks listening to this, but half the human population can't work with you, right? So you're talking about something that is pushing the limits of what humans can do, and now you're trying to sell it like, how great are we as humans that we can do this? Yeah, we can barely do this. AI is going to do it better.

**SPEAKER_02** *00:53:49*

We've codified them really explicitly. In fact, we use our values very explicitly as the lens for hiring for us. And of course, we're seeking, like, yes, intelligence, for sure. One intelligent people. It's not enough. Intelligence does not get you there alone. And in fact, intelligence in someone who lacks these other values, someone who doesn't have a sense of me, can you imagine? Like, no, no, no. Teamwork's terrible. He has got no sense of resilience. But intelligence is off the charts.

**SPEAKER_01** *00:54:23*

Yeah, it's the idea of the 10x engineer, right? So like, I think that in Brian's mind, like he just doesn't see it as a problem that a 10x or 100x or 1000 engineers can solve. And so under that constraint, it's like, you better have somebody who's a good team player. But in order to build an intuition for how the AI works, think about a problem that for you and I, let's say both Brian and I are 10x engineers, if not 1000x, so we've seen some moderately hard problems that we can kind of solve in an afternoon. And imagine hiring somebody who is the first year in an engineering program, is about to drop out, has an ADIQ, isn't really a fit for this industry.

**SPEAKER_01** *00:54:59*

They would probably tell you how their first-year assignment was so hard and they needed teamwork to solve it, but then you and I look at it and we're like, well, you just need a few lines of code. See, this trick kind of gets you through and you're done. So it's pretty clear that teamwork is a crutch. right like intelligence does this thing that you're making fun of that somebody can be so smart they don't need teamwork that really is how i work with that person

**SPEAKER_02** *00:55:22*

actually that does not sound awesome um i mean can you imagine doing engineering hiring based on like an exam that's ludicrous that's absolutely ludicrous or by the way

**SPEAKER_01** *00:55:36*

I mean, I would certainly screen out anybody who doesn't pass FizzBuzz, right? And then you can generalize that to a heart rate, Jim.

**SPEAKER_02** *00:55:41*

The other linear measure of intelligence, I think that this kind of infatuation with intelligence comes from people that honestly just don't get outside enough. They need to, like, do more things with their hands. Like, look after kids. Go hiking. I mean, it's like intelligence is great. It's not the whole thing. So there is a humanity, and in everything that we have around us, there is humanity,

**SPEAKER_01** *00:56:08*

I honestly didn't think it was leading up to a conclusion that is this weak. Humanity is necessary to understand and resolve failure. It's like, come on, man. Engineering is a nerdy skill. The most Aspie, least team-oriented person can often surprise you with how good their engineering is. I think we all know that.

**SPEAKER_02** *00:56:25*

Present in our built environment, in the machines that we use. You don't see that humanity... because it's not physically present in the artifact, but it lives in the engineers who built that artifact. This is the soul in Tracy Kidder's Soul of a New Machine. This is exactly what Kidder was referring to in the Soul of a New Machine. It kills me to quote Edison, because I'm sure he lifted this quote from someone else, but Edison's quote of 99% perspiration, 1% inspiration. This is the perspiration. This is the perspiration. That is not something that a computer program brings you. Computer programs lack this humanity. They don't have the willpower, the desire.

**SPEAKER_01** *00:57:07*

I mean, it's interesting. This talk is very much an artifact of 2023, right? Because I do think it's not crazy to think that in 2025 or 2027, you'll have an AI that's giving you step-by-step instructions how to build your own hardware like this and step-by-step instructions how to debug it potentially, right? So it's not like this moment here of what AI can do is going to be stagnant. And so it's interesting. He's kind of laying down a testable prediction, right, where he really doesn't see AI doing this. But the way he's defending humanity here, I know he's gone really deep into how he built his computer, but if this were a few years ago, I can imagine an artist saying something similar about their really elaborate

**SPEAKER_01** *00:57:45*

painting and how it incorporates many styles and how this part had to be perfect because of all these constraints that he was working under. And now here we have, you know, Dolly and Midjourney, and it's like, oh, okay, well, AI could just do that. It turns out it didn't need the humanity, it didn't need the teamwork. So I feel like he's making a pretty bold prediction here.

**SPEAKER_02** *00:58:03*

Let alone these deeper human qualities that are required to do the experimentation necessary to actually engineer. So AI can absolutely be useful to engineers, but it cannot engineer autonomously. And we do a disservice to our...

**SPEAKER_01** *00:58:23*

Man, AI cannot engineer autonomously. It's like that Kurzweil comic where all of these papers are falling off the wall. AI cannot speak like a human. AI cannot play chess, cannot play Go, cannot play video games. AI cannot make art. AI cannot make a robot play soccer. All these things are just falling off, and he's declaring, now AI cannot engineer systems.

**SPEAKER_02** *00:58:42*

Our own humanity, when we pretend that they can engineer autonomously. They can't. We humans can engineer, and we can use it as a tool.

**SPEAKER_01** *00:58:53*

Yeah, I mean, it's also worth noting, you know, I'm obviously a doomer, right? But what I'm saying, everything I've said recently in the last half hour of this video is actually something that I think a majority or at least a lot of people at an AI lab like an OpenAI would probably tell you the same thing. So there's a lot of convergence. There's a lot of mutual predictions in terms of how powerful AI can be between myself and the AI labs. So a lot of times the doomers and the optimists both agree like, yeah, this thing is huge. As Sam Altman says, it could be heaven or it could be lights out. So it seems like Brian is disagreeing with both. He just doesn't think that the AI is going to do engineering.

**SPEAKER_02** *00:59:32*

Does this mean that we don't need to worry about AI? I mean, it's all right, great. Okay, so there's no existential risk. So like AI is fine and I should be an effective accelerationist, I guess. It's like, no, no, no, no. That's not what I'm saying either. And it's unfortunate that people that are offering a counter argument to the fear of existential risk are also saying, oh, by the way, I think AI is going to save humanity and I think we should take the training wheels off and do whatever we want. No, of course not. Of course not. There are absolutely...

**SPEAKER_01** *01:00:01*

okay so i mean you know if once you're if you're gonna accept brian's premise that ai can never do engineering at this point i basically if i agreed with that that would definitely be a crux for me i would just get right off the doom train i'd be like whatever let people hash it out over how you know how ai should behave on social media and copyrights and all that stuff i'd be like all right you guys i'm going to a different industry i'm gonna go i'm gonna go get a different uh pastime right i just don't care i just care a lot more about the fact that intelligence is going to wildly surpass humans at being a CEO, at being an engineer, at being an influencer,

**SPEAKER_01** *01:00:34*

at being a scientist, just at everything, right? So I'll probably kind of skip through the rest of the talk because it's like, this is our point of divergence already.

**SPEAKER_02** *01:00:41*

So like, we're all going to be in the post-singularity afterlife. That's the actual world. We actually don't care about this world. I mean, just what Emily said about like, no, we're going to be on another planet. It's like, no, hey, some of us actually care about this planet and this life and this world.

**SPEAKER_01** *01:01:04*

Yeah, I mean, I'm a transhumanist, right? So I don't care that much about this life in this world. I just care about, you know, like the optimizing humanity or just, you know, continuing the trend of tech progress in the way that it's gotten better for humans. And if we can make it even better by removing even more physical constraints, right? Like the fact that I have to take a leak. I don't consider that optimal. I'd rather just not, if I could avoid it, you know, stuff like that. I think there's more fruit to be picked there, but I think it's all going to be cut short.

**SPEAKER_02** *01:01:29*

And we should not let fear, unspecified, nonspecific fear, prevent us from making this world better. And in particular, Steve's... We've got regulations and we want to enforce and expand those exhibits. I do think anyone concerned about nanotechnology really needs to read the debate between Richard Smalley and Nobel Prize winner who invented buckyballs. The term nanotechnology actually forked in the 90s and nanotechnology as practiced by Smalley became like nanomaterials. Okay, I haven't checked that out, that's very interesting. They had a debate, Smalley passed away, but they had a debate in which Smalley identifies some of the devastating issues with molecular nanotechnology.

**SPEAKER_02** *01:02:14*

It will hopefully help assuage some of your fears. This kills me to be recommending these four people on this slide. I just, so I'm, these are not, definitely, I'm not advocating for any of these people. I mean, you know when you're like, yes, everybody, listen to Marc Andreessen. It's like, okay, we are off the rails when you are.

**SPEAKER_01** *01:02:38*

Okay, I know, right?

**SPEAKER_02** *01:02:38*

This is part of the reason why we need more people to kind of stand up and be like, no, no, this fear of extinction is misplaced because if I don't stand up and defend humanity, we're left to Marc Andreessen to do it. But that said, Marc Andreessen does do it very well in his Lex Friedman interview. I don't know. I think I'm like, with Lex Friedman, I'm always like, Jesus, get the Narcan. But he actually... He's kind of growing on me. I'm a little bit worried about that. So actually, and then Logan Bartlett is actually a VC. It's like another kills me, another thing to recommend. But you should, Logan Bartlett's actually a very good interviewer, and Eliezer Yudkowsky is the kind of naples ultra of the AI doomerists.

**SPEAKER_02** *01:03:17*

And it is worth listening to this, if only to understand what other people are listening to, because it is troubling. And Logan Bartlett did a terrific interview. Very, very good interview with a subject that

**SPEAKER_01** *01:03:33*

Yeah, I mean, look, I would rather listen to this interview, which I did, this interview with Eliezer Yudkowsky explaining how one day AI may invent nanotech and it may have what he calls aerovores, which is nanotech that can independently live off sunlight and live in the air, and that could be how AI kills everybody if that's what it wants to do. I would rather listen to that kind of sci-fi than listen to Brian telling me that AI is not going to be an engineer, right, which is, again, more pessimistic about what AI can do than what the AI labs think, right? which is fine. I mean, I'm sure he will think that the AI labs are drinking their own Kool-Aid, but like,

**SPEAKER_01** *01:04:08*

That is a pretty limited, pretty uncharitable vision of what intelligence can accomplish when he can see for himself that he wouldn't hire somebody with an ADIQ, he wouldn't hire any species of ape besides human, he wouldn't hire any lizard, right? He would only hire the upper echelon of human intelligence and he just can't see past it to what the next echelon of intelligence can do. As if this 12-watt piece of meat with moving parts is just the best engineer that this universe is going to see.

**SPEAKER_02** *01:04:37*

I would have a hard time interviewing Cooley. And then I would also, we do a weekly podcast, which is a lot of fun. Rachel's been on it. It's been great. Stephen's been on it. It's been a lot of fun. And we picked up a couple of these episodes, but in particular, if you want more details on all of the failure that we have had at Oxide and all of the humanity that we have in our engineering. With that, thank you very much.

**SPEAKER_01** *01:05:02*

Okay, great, yeah, so I don't know if I need a closing statement, right? We kind of identified the crux, like he just doesn't think AI could be an engineer because engineering was so hard and he faced so many emergent problems and so many violations of layers of abstraction. It's like, yeah, that's what intelligence is, and AIs are going to have it, right? It's not limited to the human brain. All right, peace.

Source: https://lironshapira.substack.com/p/superintelligent-ai-vs-real-world#transcript
