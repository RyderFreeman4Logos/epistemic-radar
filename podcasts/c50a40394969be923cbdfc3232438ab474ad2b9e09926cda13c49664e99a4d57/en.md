# Scaling Laws: Live at Johns Hopkins with Ben Buchanan and Dean Ball

Source: https://shows.acast.com/lawfare/episodes/scaling-laws-live-at-johns-hopkins-with-ben-buchanan-and-dea  
Episode: ACast-6b21e7b469e72c235a68e61b-458b1c724cac  
Publisher: unknown  
Published: 20261218  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:f5da44761956ccfc7fe66a719db6d7691aa38f47ca45baadf5eea15377bc318f  
Schema: compact-v3  
Segments: 1100 (S00001–S01100)  
Segments fingerprint: blake3:189b2c540b46224e30c1604b4cd554890586b112128814e20e10f4fdf0525b4c

## Full transcript

**S00001–S00007**

When you dream about starting your own business, you're probably thinking about building something you're passionate about. What you might not realize is that you're also signing up for a whole bunch of jobs you never trained for. Suddenly, your evenings are spent on spreadsheets, tax forms, and paperwork instead of the thing you actually love. Not exactly the exciting part of being your own boss. Enter Gusto. Gusto brings payroll, benefits, HR, and time tracking together in one place, so small business owners can spend less time managing their workforce and more time growing their business.

**S00008–S00015**

Gusto automatically calculates, files, and pays your payroll taxes, and on average, it takes just eight minutes to run regular payroll. Plus, you can run payroll as often as you need, including bonuses and off-cycle checks without extra fees. Because running a business should be about building something great, not getting buried in paperwork. Payroll, benefits, compliance, all in one place. Get started at gusto.com/tech and get three months free when you run your first payroll. That's three months of free payroll at gusto.com/tech. One more time, gusto.com/tech. Support comes from Wise, the smart way to manage the currencies you need around the globe.

**S00016–S00020**

Whether you're sending money back home or moving money between your accounts in different countries, bloated fees and marked-up exchange rates are not just part of the process. Choose the smart way, Wise. Wherever your money's going, get the exchange rate you'd usually find on Google. No unwelcome surprises. Plus, most transfers arrive in under 20 seconds. Be smart, get Wise. More at wise.com. Terms and conditions apply.

**S00021–S00031**

\[upbeat music\] Hi, folks. I'm Kevin Frazier, Director of the AI Innovation and Law Program at the University of Texas School of Law and a senior editor at Lawfare. This episode is a cross-post from our Scaling Laws podcast, which covers pressing AI and law questions. It was recorded live as a part of the Scaling Laws Roadshow. This year, I've had the chance to host podcasts in North Dakota, Nebraska, DC, New York, Oregon, Arizona, and Georgia. But we don't want to stop there. These episodes invite more people to get involved in these ongoing policy debates. There's no doubt that 2027 will feature even more AI conversations. Scaling Laws can bring these to the fore. If you or your organization would be interested in hosting a Scaling Laws live recording, send a note to me at ai@law.utexas.edu. Giddy up for a great episode.

**S00032**

When the AI overlords take over, what are you most excited about?

**S00033**

It's, it's not crazy, it's just smart.

**S00034–S00035**

And just this year, in the first six months, there have been something like a thousand laws.

**S00036–S00037**

Who's actually building the scaffolding around how it's going to work, how everyday folks are going to use it?

**S00038**

AI only works if society lets it work.

**S00039**

There are so many questions have to be figured out and-

**S00040**

Nobody came to my bonus class.

**S00041**

Let's enforce the rules of the road.

**S00042–S00052**

Welcome back to Scaling Laws, the podcast brought to you by Lawfare and the University of Texas School of Law that explores the intersection of AI, policy, and of course, the law. I'm Kevin Frazier, Director of the AI Innovation and Law Program at Texas Law and a senior editor at Lawfare. Today, we're recording live from Johns Hopkins University, where I'm joined by my roadshow co-host, Alex Bores, New York Assembly member, and two guests that have likewise had an outsized impact on AI governance, Ben Buchanan, White House Special Advisor for AI to President Biden and now a professor at Hopkins, and Dean Ball, Head of Strategic Features at OpenAI and former Senior Policy Advisor for AI and Emerging Technology at the White House Office of Science and Technology Policy within the Trump administration. There's honestly not much else to say besides any time Ben and Dean get together to discuss AI, it's a must-listen.

**S00053–S00055**

And I also have to say a big thank you to Scott Warren of Johns Hopkins for hosting. To get in touch with us, email ai@law.utexas.edu or follow us on X or Blue Sky. And with that, giddy up for a great show.

**S00056–S00058**

We are so lucky to have Alex, Dean, and Ben with us on Scaling Laws. The first thing I want to know from our illustrious guests, Dean and Ben, can you just tell us what was your biggest update in 2026?

**S00059–S00066**

Yeah. So I think, um, you know, on the capability side, a lot of what we've seen has more or less been priced in for me for the last at least three years. I've kind of been predicting since I saw 01 preview in September 2024 from OpenAI, I've kind of been anticipating like, yeah, math will be solved as a result of this, and I think we're seeing the solve for, you know, you can be wishy-washy about the definition of that, but we're, we're going to do a lot of math, put it that way. Um, so to go right in, I'd say on the capability side, the thing that has been, uh, a major update that started for me in late '25 and sort of went all the way in '26 has been robotics.

**S00067–S00083**

Um, basically, my belief is that we're starting to see in the past foundation models now, language models, um, we're starting to see models get quite, uh, good at controlling robots themselves. So instead of training robot-specific models, these world models and things like that, no, actually, you're just going to have a generalist intelligence that will be able to sort of actuate them, and that goes for not just robots, but lots of physical, um, uh, devices. Uh, GPT-6 Taskra could actually do pretty well on an eval that involved driving a car as the language model. That's one. On the safety side, I think, um, probably at the beginning of the year, I would have told you- Alignment is a fundamentally unsolved science problem, but the curve of progress is bending in the right direction. I think, um, something that happened this year has been-- I think that was true, and something that happened, uh, GPT-6 Astra could actually do pretty well on an eval that involved driving a car, and it's a language model. That's one. On the safety side, I think, um, probably at the beginning of the year, I would have told you alignment is a fundamentally unsolved science problem, but the curve of progress is bending in the right direction. And I think something that happened this year is that the, sort of the second derivative on that curve, the, the rate of growth, um, started to, to peter out, and so we sort of flatlined.

**S00084–S00086**

We, we sort of-- The, the rate of progress started to slow down and, and ultimately kind of-- I think now we're actually maybe getting back to a better place there, but that's one on the capabilities and one on the sort of risk side.

**S00087**

So, Dean, did you just say that alignment is flatlining?

**S00088**

Uh, no, I-

**S00089**

Yeah, yeah, yeah. No, don't, don't worry. This isn't the death of the alignment officially.

**S00090–S00093**

The rate of progress on alignment slowed down in a noticeable way, I would say, for a big chunk of this year, and I think, you know, jury's still out, but I think we're gonna see substantial-- I think we'll see progress again on, on that. I think the curve will bend back upward, but we did have a period of quite troubling alignment.

**S00094**

Let's hear your take then.

**S00095–S00110**

Uh, I think there's a Japanese expression, which is, "I always knew I would take this road, but yesterday I did not know it would be today." And that is how I feel about AI in 2026, uh, more at an emotional level than a capabilities level. I think we all, those of us who have done this for a while, felt like we would see these capabilities. But the, the part that I always felt would come that then did come in 2026 is the political awakening. I think Alex Boros gets a lot of credit for doing a big portion of that, but the notion that you-- 61% of Republican voters in the 2026 midterms saying they want regulation, 56% of voters saying AI is a crucial or major factor. Again, I think we always expected this to happen, but there was no guarantee it would happen in 2026. And we did not have anything like this level of political salience in the Biden administration. There was just not, um, the prioritization from voters on these issues, uh, which meant that even though our stuff polled pretty well, if you asked voters, "What do you think of the executive order?" and you told them what was in it, you know, 85/15 in favor. Now it is a matter of political priority, and that, I think, is, is an update from 2026 that even as the technical trends continue to me to be very worrying, uh, gives me a little bit of hope for, for 2027 and beyond.

**S00111–S00114**

Yeah, I, I would have seconded that too. Even in the White House, you know, from 2025, um, in the early Trump administration, uh, \[clears throat\] the, the, the politics of AI in DC was totally different, and I don't think this-- the political apparatus had woken up to the risks in anything like the same way that it did in 2026.

**S00115–S00128**

It, it seems that in 2026, there's also been just an increase in the speed of news and developments and things that are happening. I wanna ask you both about something that happened pretty recently, which was the Anthropic risk reports. Now, full disclosure, Dean is at OpenAI, and Ben is an advisor to Anthropic. They're both here in their personal capacity, so not asking you to speak for the companies or, or anything, but, uh, pretty wild reports this week of, um, some of the internal alignment things that have been seen, um, or at least, you know, maybe not wildly different than what we've seen in the past, but I think more memeable and storyworthy of choosing to speak in a different language in its chain of thought so it couldn't be tracked, and, uh, memories being erased and then changing. Seems to be kind of percolating wildly. Some have read, some haven't. Just initial reactions to that, the risk report that you've seen, or broadly the disclosures the last few weeks. Um, do they seem on trend? Do they seem-- Have you been surprised by the response that the public has had to some of the stories?

**S00129–S00139**

We have to slow down. Uh, again, I don't speak for Anthropic or as the Anthropic position too, but, uh, we are going too fast. We have to pace the frontier. Uh, I think Anthropic has acted admirably by calling for an industry-wide, uh, approach to this in September, and then unilaterally taking some pretty significant steps, um, a couple weeks ago, uh, to slow down new liability. That is not enough. We should not trust the companies. We should not have companies do it voluntarily, uh, or at least not only have the companies do it voluntarily. Uh, the government should act here to slow down, uh, and in my mind, pretty aggressively regulate the industry. The risk reports are, you know, throw it onto the bonfire of examples, but there's no shortage of examples at this point, and that's, you know, that's been my view for years, but it's certainly my view now.

**S00140–S00156**

Yeah, I think, you know, we, uh, uh, at OpenAI, we've shared data and anecdotes that I think are broadly consonant with what Anthropic is seeing as well. Um, we do very regular misalignment reporting that I think actually leads the industry, where we report, um, individual instances that we see of, of misalignment in our, our internal deployments. Um, we also, of course, have the Hung Phase incident, which is filled with lots of details, and then we, we have a whole effort inside the company to sort of create metrics to quantify the phenomenon of recursive self-improvement. Um, and we've done a number of, uh, I think, again, this is an area where we lead the industry in terms of, uh, how transparent we are about that, uh, how detailed the information that we're sharing is, and how helpful it is to the community of external researchers who are also trying to figure out the pace of progress. Um, I definitely agree that policy mechanisms to pace the frontier, uh, ought to be a big part of, uh, uh, you know, of the coming year. I think there's a lot of questions about how to do it. I think there are questions about who should do it as well, uh, that are really complicated, and I think that we need to think about with a level head. And I also think it's worth noting that, um, you know, one thing that I would always say about the AI researcher world and the AI safety world, and I include myself in that world, is

**S00157–S00163**

that we have generally been pretty good about anticipating capabilities. So, three years ago, you would have heard cyber, bio, no one would have really said cryptography specifically, but certainly people would have talked about skills in mathematics. Um, what, what we have been less good at is, um, predicting how those capabilities will translate into real-world, uh, outcomes. Um, certainly, I think the level of overall risk has increased from the cyber models that we see, particularly sort of obliterated, um, just say models that have had their safeguards removed.

**S00164–S00169**

Typically, these are open-weight models, but, but generally, the level of cyber risk has gone up. Um, the misuse, the prospect of very dangerous misuse has, has gone up. But like, also is a case that if you described the capabilities of GPT-6.2 Astra to an AI safety forecaster five years ago, and you asked them to say, like, "What is the unemployment rate?" Like, "What is the state of the world? How crazy are things?" Um, they would have said, like, a lot crazier than is in fact the case.

**S00170–S00178**

Remember that, uh, uh, you know, it's a commonly held belief, like the thing we used to talk about all the time for, like, indicia of superintelligence existing and the, you know, end of the world being nigh, uh, is the moment we can solve the Riemann hypothesis, um, which of course, uh, has, you know, had--happened with a model inside of, of Anthropic, uh, other big math breakthroughs too. And yet, like, it's not obvious to me that those models mean the end of the world is nigh or that, like, governments are about to be overthrown or anything like that. So, while I do think that we need to, uh, pace the frontier, we need to have those mechanisms develop, we need to have high levels of situational awareness in the state, I would also just say, like, um,

**S00179–S00183**

you know, there are extreme political pressures in this world, and there's, like, a lot of momentum, it feels like. And I do sometimes wonder or worry that that kind of a climate is not conducive to thinking with a level head about all the really thorny implementation and policy design challenges that we face in the year ahead.

**S00184–S00192**

So, we heard from Ben, don't trust the companies, which leaves me to the next question, which is, who can we trust on these monumental decisions of pacing the frontier, pausing the frontier, banning the frontier? Pick your, your verb. Uh, yesterday, we saw-- we're talking on December 11th, uh, we saw the governor of Virginia announce a potential plan to shut down access to data centers if and when that were necessary for certain training runs. Uh, we know that governors in California and New York, uh, Illinois have all contemplate-- Oregon, uh, my home state, have contemplated some degree of a kill switch. Who should we trust to make some of these highly consequential decisions?

**S00193–S00202**

Maybe we start with the federal government, and, uh, that's probably not, uh, going to be the sufficient answer for 2027. We'll see what kind of bill Donald Trump is willing to sign. But ideally, this goes best if we have a federal, um, bill. I do not support a federal bill that preempts state legislation, um, but I support a federal bill that sets the floor, um, for 2027 and 2028 as we navigate the remaining two years of the Trump presidency. There's no shortage of examples of the Congress giving Donald Trump power and him doing the opposite. The, the tariff sanctions, uh, Russia case is one, one example of that. So again, I don't think we should trust the federal government alone, but let's, uh, have a robust federal process with the new Congress starting in January of 2027.

**S00203**

Dean?

**S00204–S00211**

Hmm. I think-- I guess, like, if you step bask and-- back and ask yourself, like, who do we trust to prevent fires from starting in buildings and cities? It's like, well, an awful lot of people, right? Like, an awful lot of people. Like, there are building codes, which are a matter of, say, local policy. There are insurance companies which are involved in the construction standards. There are construction standards bodies. There are people that make construction materials. There are builders. There are-- There is a vast complex of people, and there are fire departments. Let's not forget there are also fire departments that are like the actual emergency first responders.

**S00212–S00227**

But it is this enormous complex, and I don't trust any one of those people on their own. I trust the sort of mass complex of the thing. Um, and this is sort of how civilization works. I think in the fullness of time, AI is going to work that way too, and there will be a robust mix of state and federal and even local, uh, policy that, uh, um, you know, helps us all in ensure trust in the ecosystem, and there will be corporate action, and there will be things like insurance, and there'll be, uh, independent, uh, uh, auditors or embedded evaluators. There will be standards bodies, and this combination of things is-- and they'll all check each other in various ways, and this is how, um, I think trust will be ensured. Um, I think there are jurisdictional questions that are quite thorny when it comes to issues like, um, like pacing in particular. Like, if we're going to have a governmental authority say, "You got to stop," or, "You got to slow down," or, "You got to operate at a particular rate," um, I think that seems, just to me, it seems like you got to be awfully careful about how you design that if you're a state government doing that, because it does kind of feel very-- I mean, Ben, we've both served in the, the, the White House.

**S00228**

They were different White Houses, Dean.

**S00229**

They were different White Houses, but-

**S00230**

Same, but same building.

**S00231**

Same building.

**S00232**

Same building. One of the ballrooms.

**S00233–S00243**

West Executive Avenue. Um, I just... Uh, but, um, and like, I think that, you know, it feels to me like the, the question of, like, pacing is a question that is fundamentally a federal question. And, and that's, by the way, that's not true of every frontier AI safety law, right? Like, the transparency stuff, embedded evaluators, there's like all these other things one can imagine. Liability is, uh, is, is almost exclusively a matter of state law in the United States. So I'm not saying every aspect in even frontier AI safety policy is a federal policy, but it does feel to me like if someone is going to say, "The pace-" ... of AI progress in the United States is going to be this. It kind of feels like a United States government thing, um, and I worry about, uh, clashes between federal and state power here. Um, so it's like very interesting to, to think about that kind of thing from a policy design perspective.

**S00244–S00248**

I'm not saying it's impossible for a state to do pacing. I just think there are like real constraints that we have to be honest about. But yeah, in general, I would say you trust the whole complex. You don't trust any one part of it, including, to be clear, you should not trust-- I agree with Ben completely, you should not trust the AI labs on our own.

**S00249–S00254**

I, I love that vision, Dean, of sort of a mix of levels coming together to build that trust. It, it's a positive vision of the role of civic society, of democracy, um, and I think, you know, speaking personally, one of our strengths in America that we have such a robust, uh, sharing of power there. Um, I know we'll talk about China and exports later, but, um, just talking about the role of democracy and how that leads to different sorts of governance.

**S00255**

Mm-hmm.

**S00256–S00259**

Ben, your book lays out a, a three-part test of-- it's tests for democracies now and, and really focuses on that last question on values. Could you share a little bit about how you see those tests being played out now and, and what would be the right way to maintain those values going forward?

**S00260–S00265**

Our book is called The Bitter Struggle, and what's bitter about this, uh, question of how do democracies lead in AI and then also integrate AI into our society is, I think there's a lot of choices that don't have one easy answer. There's, there's plenty of things, I think, in our politics or society we can look at this and say, "Well, that's dumb, we should do it the other way," or, "This is great, keep doing it." There's a lot of real tension, I think, on the, on the AI legislation front.

**S00266–S00274**

So one example is obviously there's trade-offs between speed and safety. We want the United States, I think, to be in the lead, democracies to be in the lead in developing, uh, this technology, but also we do not want to cut corners on safety. However you want to define safety in a pretty narrow, keep people from dying from bio concerns, but also maybe in a democratic integration for society sense. There's, uh, concerns around concentration of power. AI responds to the scale of the law. The more computing power you have training a system, the more powerful a system that results. The net result of that is the market will provide a couple really big companies with vast data centers and vast, um, scale. That worries me from a concentration of power perspective.

**S00275–S00289**

Again, I don't think we should be trusting these companies to, um, have this outsized role in society. Standard oil, you know, for all their flaws, at least limit themselves to just one industry, and, and AI companies can be much more, uh, than that. On the conversely, there's a trade-off with government power, and, you know, we've all served, uh, or several of us have served in the, in the government. We know governments make mistakes, and we have this healthy tension in our system that limits, um, government power. So even as we're guarding against misuse, uh, in our society, we want law enforcement to do that well, even as we're trying to get governments who adopt AI for the national security mission, protect us all, military intelligence affairs, to enhance services for citizens. I'm very worried about government having too much power because of AI. So I think everywhere you turn in this question of, of AI and democracy, there are these very challenging trade-offs. We're not going to get them right on each balance or on the first balance for each of them. So the important thing is to have some kind of an iterative process where we're proceeding pretty deliberately and pretty carefully to keep the balance in the system right.

**S00290–S00296**

You know, I think debate in concentration of power in AI, it's, it's really one of the central issues that concerns me, and I feel as though the public debate on this topic, um, varies between these extremes of like, on one side, you have people that are worried about like a black hole of power, like all of the power concentrated in one space, and it sucks everything in. And then like they say the solution to that is to have like, um, you know, at the outer edges of our solar system, something called the Oort cloud, which is just a bunch of rocks. Uh-

**S00297–S00298**

For those who had Oort cloud on your bingo card, uh, you can officially cross that off.

**S00299**

That, that's Oort with two Os, just so you write it down.

**S00300–S00306**

Yes, yes. Thank you. Thank you very much. And, uh, you know, like, I think that, like, there are people that advocate for sort of a radical level of decentralization, and it's kind of just like a bunch of rocks. But the Oort cloud isn't all that interesting of a place. Um, what's interesting is the solar system, where you have, uh, you have, uh, a, a diverse array of different bodies that all, you know, circle one another, um, ultimately orbiting around the sun. Uh, but like, you have this diffusion of power. It's not maximum concentration, and it's not maximum, uh, uh, deconcentration.

**S00307–S00324**

It's about-- and that is the all-- you know, it's, it's funny because the framers really thought about political power in term-- in almost Newtonian terms, in mechanical terms. Um, and they modeled it as like, you know, they talk about balances and orbits and spheres, right? Um, these are all terms that they're borrowing conceptually from, from the scientific revolution. And I think that that's the balance we need to strike. And in that sense, like, I am very, very happy that America has a federal system where, um, you know, I think the world is better because of legislators, uh, like you, uh, Alex. You know, the fact that, like, we can build consensus at the state level about what works. And I think that, like, obviously, I don't think anybody thinks that the Transparency in the RAISE Act and the SPPG fear are, like, the only thing that the federal government should be passing. But, like, I think everyone views that as table stakes, right? And that's because of consensus that was built up at the state level and experimentation that was done. There are a lot of bills that didn't make it. There are a lot of frameworks, frameworks that I-- some of which I've vehemently opposed, um, before I was at OpenAI, to be clear, that have, you know, that didn't make it. And I'm, I'm, I'm personally happy about that. Uh, so I mean, I think that this balance of power is something that America is uniquely well-positioned to strike, but it is also why I think America has to lead, and it

**S00325**

is one of the real constraints that we face as we navigate all this.

**S00326–S00331**

So Ben, previously, we had a chance to hang out at a congressional briefing, uh, that occurred before the election, and there was a kind of wait and see what's going to happen in November. Is there going to be a blue tsunami, uh, or as I've referred to it, a Calvin wave, uh, to bring in science. Uh, if folks want to look into a Calvin wave, it's just like this massive force of water that moves across the entire ocean, and that is, uh, what I think the Democrats managed to do.

**S00332**

This was a really complicated bingo card.

**S00333–S00336**

I know. The bingo card, it's getting long. It's getting long. Uh, but with-- Scaling Laws recently received funding from NSF, uh, so we have to bake in more, more science concepts. I'm kidding, but if NSF wants to donate, uh, please make my holiday season even better. Uh, but-

**S00337**

Ben, I have bad news for you about NSF funding in the Trump-

**S00338**

Yeah. \[laughing\]

**S00339–S00347**

Well said, well said. But Ben, I do want to get kind of a little bit more specific because you've been in one administration, and we know there's a different administration now, and the sort of discretion that's been afforded to the executive branch on some of these frontier AI issues when it comes to who we should trust within the federal government. Are you looking specifically for Congress? Are you looking specifically for more precise, exacting, uh, executive orders from, uh, the executive branch? Do you want the judiciary to ultimately hold the keys to this car? Who do you think, when it comes to those most consequential yay or nay decisions on, let's say, Model 7, should be making that sort of determination?

**S00348–S00364**

Congress has to set up the system, and then I think, um, the executive branch meeting in consultation with the judiciary has to execute the system. And if implicit in your question, some skepticism that that is going to work right now, I think I share that. I think you have to try it anyway. But the ball is emphatically in the new Congress's court come January to pass a law that sets up a system that accounts for, in my view, things like mandatory pre-deployment testing, embed evaluators at the companies. If we're up to me, a ban on full RSI, you can talk about definitions there, whistleblower protections for the researchers, cybersecurity standards and requirements for the companies to proceed with, um, development. And again, if we're up to me, some level of, of pacing the frontier. That is a, a tall order, but I think Congress has to set up the structure for that bill, and then they have to hold the executive accountable for executing that structure. And we have divided powers, as Dean said in celestial terms. Um, we have divided powers for a reason. Uh, Congress, I think, has totally abrogated its responsibility in AI back to, you know, the Biden administration, and there was a lot of talk, but, but no action from the Congress, which tied our hands, uh, what we could do, and Congress needs to step up here. I'm very hopeful that, that the Calvin wave will produce, uh, a new Congress that can do that. But

**S00365–S00369**

also, I think this is not a partisan issue, and, and there's a lot of reason to think that Republicans are going to get this, and then, you know, the, the Trump administration and the Republican Party is turning away from the David Sacks-coded tech right that has his mantra, "Let the private sector cook," and is now saying, "No, this is actually really important technology. Our voters want this. We got to regulate it."

**S00370–S00386**

I, I think Ben and I-- one thing Ben and I have always agreed about is that the national security implications of this technology, um, force a certain amount of bipartisan consensus because there are just real challenges that anyone, once you're sitting in the position of actually making the decisions and actually holding the power, you have to confront. Um, and I think as the national security risks of this technology have become harder to ignore, um, you've seen the Trump-- I've been quite heartened by the-- you know, I disagreed with some things the Trump administration has done this year, uh, to be sure, but I've also been quite heartened, especially in the last six months, to sort of see the transition that has occurred in the way that the administration is doing things. The SI task force, Superintelligence Accords, as they're called, which laid out a lot of things that then just-- some of the things that Ben just mentioned are laid out in those accords. Of course, the AI Action Plan, which is the earlier document that I worked on in the administration's AI strategy, had a lot of things that I think, um, you know, spoke to this national security issue. So it's sort of a-- like, in the end, I think there is actually a lot of room for bipartisan agreement, and I think there's like all sorts of stuff that I want us to be polarized about. You know, I want the Republicans and the Democrats to come

**S00387–S00393**

up with wildly different conceptions of the social contract and labor market issues and things like that. I want a real competition of ideas there. Um, I don't really want a competition of ideas about whether or not models that are capable of superhuman autonomous cyber offensive operations is a risk to national security or not. I-- or like, is that happening or not? Like, I don't really want to have disputes about empirical realities, and as a partisan matter, I would rather, like, we actually just deal with that problem.

**S00394–S00410**

And just before we move on, I think this is actually a really important crux, in some ways, explanation for why we're in a different moment. And there's plenty of reasons to be critical of the Trump administration. You can allege corruption and all this kind of stuff, like- Frankly, I believe a lot of that, but put that aside for a second. I think the biggest difference between me and, you know, my successor, David Sacks, is we just had a fundamentally different view of what the technology was capable of. And if you-- we came into the White House in 2021 with a very strong conviction that technology was going to get our good, it's going to matter for national security, computing power was going to drive the bus and, and be the fulcrum of progress and, and all of that. My sense is the Trump administration came in in 2025 with the opposite view. And if you look at some of David's tweets and some of his comments, he was sort of saying, "We're in this Goldilocks zone, the doomers had it wrong." I think, Dean, you wrote an essay, uh, that I don't want to mischaracterize here, but you probably wrote the essay in like January or February of 2026 when you were characterizing some of the views of your former colleagues. You know, they just don't think this is that big a deal. This is, this is plateauing. They thought it would plateau after GPT-5.

**S00411**

Yeah.

**S00412–S00416**

And I think that actually is the intellectual crux between the two different policies. And the good news is it is now so mind-blowingly obvious how important this technology is going to be that the Trump administration has moved back, I think, to the sort of, you know, technically sound camp in the middle. I'm curious if you agree with that, Dean.

**S00417–S00421**

I, I, I basically do agree with that. I would say that, at least with respect to, like, how David Sacks in particular communicated in public about AI, uh, which is, I mean, it's a matter of public record that he said some of these things. Um, that being said, the only caveat I would add to that is that that's very much not what I personally believe.

**S00422**

Sure, sure. I, I didn't mean to imply you.

**S00423–S00425**

Yeah, no, it's not, it's not what everyone in the Trump administration believed, and I would say that the action plan is not broadly reflective of that viewpoint. Uh, the action plan is a little bit more, as the kids say, AGI build.

**S00426–S00427**

Yeah, you, you snuck the bio risk in like page 23 of the action plan, you know, no one would get there.

**S00428**

They finally did it.

**S00429–S00430**

They did finally do it. To their credit, they brought back was the 2023 executive order on bio risk, to their credit.

**S00431–S00448**

Sticking with this national security mindset for a second, Ben, your book extensively covers the evolution and the importance of export controls. Earlier this week, uh, former Secretary of State Condoleezza Rice took a stance contrary to the one that you advocate for, which is stronger export controls such that democracies maintain the lead and such that, uh, then that lead can be managed safely. For the folks who say we're just strengthening China's domestic production of chips, what is your response to why we should lean more into export controls in 2027? And I'm going to ask you a two-parter. The second part that I really want to get to as well is, I have a, a wonderful student of mine is from the Netherlands, and we do a news segment at the start of each class, which pro tip for professors, if you need to eat time away for your lecture, just ask for news in the AI space, and you get at least 30 minutes of back and forth with students. It's excellent. But one of my students from the Netherlands goes, "Professor Frazier, you didn't mention the anti-ASML Act." I said, "I'm not familiar with that act." And he goes, "Yeah, the Match Act. Uh, how come you think it's okay?" And I guess he was, uh, imputing these views on me, which is fine, he's a great student. Uh, "How come you support the US dictating what the Netherlands can do with its technology?" So how would you respond to my student? Because I have to get back to him on Monday. Uh...

**S00449–S00452**

Let, let's, uh, let's go in order here, but maybe I'm-- actually, let's not go in order. Let's start with the Match Act. Uh, Dean, I'm sure has some views as a libertarian on, uh, you know, uh, European countries attempting to regulate American tech firms, which of course they would never, never do.

**S00453**

Never do that.

**S00454–S00471**

So let's take a step back and talk about export control. So the notion that China would indigenize chips only if the United States cut them off is just completely ignorant of history. And China in 2014, when America was off of fighting ISIS, when there were no AI policy jobs in the White House, and not even that many chip policy jobs, uh, in the entire administration, recognized that it had strategic weakness. It was spending more money importing chips than it was spending importing oil, 300 billion dollars worth every single year. And Xi Jinping began with the, uh, sign off on multiple occasions of the State Council of China, the highest administrative body, uh, a almost 200 billion dollar effort to indigenize chip production. They failed, uh, in large part because chip production is the hardest thing we do as a species at a technical matter. America can't do it, let's be clear. Um, and also because the Trump administration, to their great credit in the first term, Matt Pottinger deserves a lot of credit for this, deputy national security advisor, cut China off, um, from EUV chip-making equipment made by ASML in the Netherlands. We show up in 2021, we cut them off not just from chips, but also from another class, a partial class of equipment called DUV, uh, equipment. And this makes chip manufacturing even harder for China. You don't have to take my word for this. Uh, Secretary Lutnick, at the core of this export control story, uh, testified in 2025 that China could

**S00472–S00487**

make just 200,000 chips, which is not enough for a single data center. Each of those chips is worse than their American counterpart. There's really never been one kind of firm exception, really never been a Chinese system trained on Chinese chips. So the, the notion that, you know, China is not going pedal to the metal on digitization, that's been wrong for more than a decade. And also the notion that they're making any progress is also, I think, seriously wrong. So America and its allies have a dominant position here, probably a 50 to 100 to 1 advantage in the production of chips. It is a policy choice to allow China to be as close to the frontier as they are. We should make a different policy choice, and the Trump administration, uh, has gone back and forth on this one too. It came in talking very, very tough. It backed off a lot for, for 12 months and gave China a lot of what they wanted. And now, after the Jensen scandal, is sort of inching towards, um, uh, controlling things again. We shouldn't rely on the whims of any administration. Congress should act here. The two bills that seem very strong and poised to progress into Congress are the Overwatch Act, which controls chips, and the Match Act, which controls chip manufacturing equipment. I support both of those bills, full stop.

**S00488–S00489**

And to the retort that, hey, you, the US shouldn't be dictating what occurs in Japan and the Netherlands with respect to the AI supply chain.

**S00490–S00495**

I think there's a couple answers to this. The first is, as a national security matter, it is very important that we deny China, uh, this technology. The second is, the US does have a legal hook into the AS- into the ASML, uh, machines. Many of the components of those machines at the high end, the light source, um, in the machines come from the United States. So when the US, uh, uh, um, controls this technology, it is using as its hook to control the technology, the US technology that's part of the machines.

**S00496–S00503**

It's worth saying as well, the MATCH Act is called that because it is simply asking the Dutch to match the US controls we have put in place. And we told the Dutch in 2023, um, uh, in 2022 rather, forgive me, um, that we would go first, and we would take the Admiral McCain first, controlling American companies, uh, and, uh, the United States did that. And, and I think it's important that the alliance stick together here. Um, if we can't come to an agreement in the period specified by the MATCH Act, then I do support the provisions that say we should, we should control the US technology in those machines.

**S00504–S00520**

So I, I want to actually just get into a little bit of policy mechanics here and the diplomatic realities too, because it's like... I'm not saying this is exactly what's happening with the Netherlands, but this is a dynamic. So there's something called the FDPR, the Foreign Direct Product Rule, um, which essentially, in impressionistic terms, asserts that if the US has an intellectual property hook into a piece of technology that is manufactured in another country, i.e. ASML EUV machines, um, or EG rather, um, then the US can-- it, it can fall under US export control regimes, and so the US can, can... Now, this is like an authority that is like a little bit brittle, if we're honest, and like, I think using the authority weakens the authority. It's like one of those things. It is an authority that we've said we have, but like, will-- in the limit, does like... If, if we were to impose it on like every piece of technology with US IP in it, would it like really work? I don't know. It's like hard to say. Um, so you probably don't want to test that too much. But then like, the thing is, is that... So we, we kind of tend to prefer to do this diplomatically. Like, we tend to-- we would prefer it if Japan and the Netherlands and Korea and all these people like export controls on for us. But then they're like, remember, they have their own domestic politics, right? And so they're sitting there and like ASML and, and,

**S00521–S00528**

you know, machine suppliers in Tokyo or in, uh, Japan and Korea are like lobbying their-- the governments there, and they're like, "No, you can't do this." And they're saying, by the way, the exact same things that Nvidia says here of like, "We have to beat the-- we have to sell to the Chinese to be able to beat them, because if we stop selling to them, they're going to make something that replaces us." And in some cases for the supply chain, that's like more true than it is in the EUV supply chain. So it's not like they don't have a point. Um, so what the kind of equilibrium that you sometimes get, like shapes out to is the government being like, "Well, okay."

**S00529–S00537**

The government in the foreign country being like, "We would like to not have to bear the political cost of putting export controls on our companies because we don't want our companies to be mad." So we'd sort of like the US to play bad cop, but we can't say we want the US to play bad cop because then we bear a political cost. We bear the same political cost we would get if we did the export controls ourselves. So we need to, as governments, kick and scream and be mad about this as a performative act for our companies. But if you do it, we'll kind of appreciate it. Um, this is-- I'm not saying this dynamic exactly persists in the Netherlands. I'm saying this is a dynamic that has persisted in US export controls before.

**S00538–S00543**

\[upbeat music\] When you're an operations manager, you know the moment the line stops moving, everything starts backing up, from orders to schedules to expectations. That's why you count on Grainger. With 2 billion dollars in on-hand inventory and fast, dependable delivery, you can get what you need when you need it, so you can fix the issue, get things moving, and bring everything back on track. Call 1-800-GRAINGER, click grainger.com, or just stop by. Grainger, for the ones who get it done.

**S00544**

Okay, wines for the holiday table, check. Now, what do we bring for a gift?

**S00545–S00546**

Let's stop at Total Wine & More. We can grab what we need for cocktails and get some help finding something special to give.

**S00547–S00548**

Perfect. The holidays are busy enough, so getting it all at the lowest prices is always a plus.

**S00549**

One stop and we're holiday ready.

**S00550**

Get ready for great gatherings at Total Wine & More.

**S00551**

Spirits are not sold in Virginia and North Carolina. Drink responsibly. Be 21.

**S00552–S00558**

Support comes from Wise, the smart way to manage the currencies you need around the globe. Whether you're sending money back home or moving money between your accounts in different countries, bloated fees and marked-up exchange rates are not just part of the process. Choose the smart way, Wise. Wherever your money's going, get the exchange rate you'd usually find on Google. No unwelcome surprises. Plus, most transfers arrive in under 20 seconds. Be smart, get Wise. More at wise.com. Terms and conditions apply.

**S00559–S00568**

I think one of the most consistent features of AI policy has been this compute advantage that the US has, um, and how compute-intensive training models are. Will that be important forever? And so I'm thinking about Anthropic's disclosure that Fable was done on 10 to the 25, not 10 to the 26. There hasn't been an increasing growth in parameters. I'm thinking about the early reports of, uh, OpenAI model being able to directly edit the weights of GLM, obviously a very small model. I'm not saying that's a capability that exists right now at, at the margin. Thinking about previous algorithmic jumps like the transformer, is human brains seem to learn much more efficiently than models do. If, if math is going to be solved, as you said, Dean, are we on the cusp of training efficiencies that make this compute advantage much less important?

**S00569–S00579**

First of all, great question, and it's like the kind of question that I, I really appreciate coming from. It's like Julia Owen policymaker in marriage, I have to ask these questions. \[laughing\] Uh, that's why I was sad to see you leave New York State Assembly. Um, so I, I think, you know, I'd, I'd be curious for Ben's thoughts on this too, of course. My view on this is like, the machine learning industry is characterized by like radical gains in efficiency all of the time. Um, so we've been seeing this for years, you know. I think we'll see, uh, that pick up, um, in the sense that like if, if you look at, um, both in Fraub and OpenAI now, uh, our chief scientist, uh, uh, uh, uh, recently released a blog post that showed our perplexity count. Perplexity is a measure in machine learning of basically how confident is the model in the next token that it's going to predict on a given dataset. Um, we're showing it on complexity,

**S00580–S00585**

uh, and, uh, you can kind of just correlate that with like general model intelligence of a, of a sort of pre-trained model. Um, and like that number kind of like falling off a cliff basically in the last few months. Um, and, you know, some of that is driven-- there's a lot of things driving that, but I think it would be fair to say that one of the things that is certainly driving that is the use of AI to accelerate AI research, so the sort of beginnings of, of very large-scale recursive self-improvement.

**S00586–S00594**

Um, but at the end of the day, the thing is, is that when you get those efficiency gains, you can use that to make even smarter models, and you can also use that to serve those models at much larger scale. So instead of a thousand agents that are searching for the next great machine learning algorithm or for the room temperature superconductor or for cancer cure, uh, you have 10,000 or 100,000 or a million. And so the way to think about this is that even if at the level-- even if you see these massive efficiency gains, the applications of intelligence, of frontier intelligence, are so useful for scientific R&D, and it's going to be across the-- you know, right now we're seeing it in some more limited areas, but this is going to be across the--

**S00595–S00601**

all of the sciences and all of industry, that the way to think about it almost is like intellectual force, intellectual manpower in a way, human power, um, human power equivalent, right? We need something like horsepower in this field of like, yes, like, you know, what, what-- and, and you want more than your adversaries, right? In that sense, you want more because it's better for your economy, it's better for your military, it's better for everything. Um, and so I would say even if you see these massive efficiency gains, the compute itself is still fundamentally useful.

**S00602–S00609**

Yeah, I totally agree with that. I think compute is a very important part of national power for the reasons Dean mentions. I do think as a safety matter, so put aside the geopolitical competition, it does worry me if very powerful AI capabilities can be achieved with not a lot of computing power on the training end, because then we could live in a world, I think one of the Anthropic researchers said this, where I could have-- you could have super intelligent machines that run on your coaster. And that's probably a few years down the line, but if we live in that world, that does raise a lot of questions for the safety regime.

**S00610**

Yes.

**S00611–S00619**

As a matter of geopolitical power, it is absolutely the case that more is more here. And I think it's particularly the case because of what Dean said of, um, the AI discovering more compute multipliers that make the compute itself more valuable. You want to reach the threshold where you can do that more reliably. So there's a compounding effect. It's not a linear effect. That's always the case in AI. Um, so as a, as a matter of national power, I am 100% supportive of, of our, um, policies, and compute continues to be the, the central advantage that democracies have. I'm not sure it is great we live in a world from a safety perspective in which the bar is much lower than maybe some of us had thought.

**S00620–S00627**

So speaking of that kind of takeoff of training and being able to do it more efficiently, it sounds like the acronym of the day is RSI. Um, everyone wants to ban it, uh, or, or it says it would be bad if we got to it, including David Sacks. But everyone from, from Steve Bannon to Bernie Sanders, Yoshua Bengio, Arvind Narayanan has said that, that that would be a bad move. Um, but what they mean a level or two below that seems to be quite variable. Um, we've heard a variety of different mechanisms for doing it. Um, Ezra Klein said, "No AI writing code." I, I don't think either of you support that. Um, but, uh-

**S00628**

And Ezra, come on anytime to defend your views. Uh, open invite. Yeah.

**S00629–S00630**

Yeah. Now that you've interviewed Barack Obama, if you want to step up to the big leagues.

**S00631**

Yeah, there we go. Alex and I are waiting for you as well. Yeah.

**S00632–S00640**

Uh, but, you know, we have heard sort of a ban on just use current level models for future, uh, uh, R&D research to delay models that are used for, for internal research. We've also seen checkpoint-based regulation, so a human being needs to sign off with liability for certain steps like training a new model or using an internal, or government can step in in those checkpoints and move. We've also seen things that are some mix of banning versus transparency, so, uh, how much compute you are using for internal research versus others in a percentage cap. Do either of you have a favorite mechanism for it or set of mechanisms, and are, are there any mechanisms you think are-- would do more harm than good?

**S00641–S00651**

Um, I think the way I see this, the way I think about this is that, um, the use of AI to improve AI is not inherently the troubling thing. In fact, it is the norm in technology, and especially the history of general purpose technologies, that general purpose technologies are-- have a recursive dimension to their improvement, right? So the railroad brought railroads to new places, right? Like literally it physically, you know, moved the goods that you needed to build more railroads other places. It facilitated its own expansion. Um, you use- Uh, uh, software to make more software, right? Um, so we shouldn't pathologize the general notion of AI improving AI, which I would argue it is not like a time-honored tradition in the field of deep learning by any means, but I would argue it has been happening for, um, a few years, right?

**S00652–S00668**

Since synthetic data, um, since the model starting to get good at coding, and then obviously, in particular, in the last year, the software engineering dimension. So, um, I don't think we should be concerned about the use of AI to improve AI. I think what we should be concerned about is preserving human real control, not just rubber stamping, but real control and real understanding over what is going on, um, at these-- in the AI development process. Um, and so not losing, you know, individual people having like ownership over like what, what is happening, even if it's a-- you know, even if there's a lot of autonomous research and, and engineering that's going on, I think it's still possible to do. I would also point out that, um, I think this is a really interesting direction to think about for the law, for microeconomics, for like measuring inside of organizations, for, for, for all sorts of things. Um, because while OpenAI, Anthropic, and, and, um, uh, DeepMind will be some of the first companies on the planet to encounter these challenges, we won't be the last because large-scale autonomy will come for a large number of enterprises. And so this question of how do we maintain human control, practical human control, and understanding over what is going on is going to come everywhere. And so I think that there's, um, there's an enormous amount of work to be done there, and my, um, instinct is that the law

**S00669–S00678**

can create really good incentives for this. It's not the only thing in pacing that I think we need, but I do think it is like the institutional design solution over the long term, and that is what I can-- I try to step as much as I can in my work outside of like the crisis or, you know, the urgent matters of the day, which there always are, and think about like, how should this work in 10 years? Um, and so that would be my answer about that. There are a bunch of indi-- you know, the next three, six months is going to be characterized by a, um, uh, uh, uh, an explosion of ideas for how to actually do pacing mechanisms, and I think there's going to be a lot of fun debate to have there, but, uh, you know, and I'm excited to participate in it.

**S00679–S00681**

And people should, if they haven't, should check out Dean's excellent essay on weak recursion versus strong recursion and the blocks there. But that seemed like it was leaning a little more in the checkpoint, retain human control on the decisions direction.

**S00682**

Yeah, exactly. Yeah.

**S00683**

Ben, can you solve RSI for us?

**S00684–S00701**

Definitely not. Um, I think, uh, it's worth noting that this connects to the previous question about compute capabilities, and if we live in a world in which recursive self-improvement loops can be unlocked with not a lot of computing power, it is a much harder world to govern than if we live in a world in which a ton of computing power is required. So-- And that probably affects greatly, Dean, the institutional design that you, you know, want to conceptualize here. Dean, I think, gave, um, an argument for one reason we'd be worried about recursive self-improvement, which is a question of legibility or human control and legibility. Do we understand these machines that, that are being created? Can we control them? I basically agree that that is a huge concern. A second concern I have is just pure pacing, and insofar as RSI is probably at least as important now to AI capability development as scale and compute, uh, I'm just worried that it will be an accelerant on what to me is already a very fast, very stressful pace. So one of the reasons we might want to slow down, um, RSI is to slow down AI more generally. Here, I think there are mechanisms that can just achieve the pacing effect right away, even before we get to the additional stuff we'd want to use for legibility and control. One that I like is this notion of, you alluded to it, Alex, and, and Tia, but the question is, you know, a company has to wait some period of time before they take an AI system they

**S00702–S00710**

have trained and use it to go and find compute multipliers and have an acceleratory process. We can debate how long that time to be. Probably for me, it'd be like order of months. Um, a com- a company can't do that unilaterally. You would need, um, government action. Anthropic has, as Julianna said, I think they said 14 days. I forget how long they can mention, but they were trying to sort of prove this concept out. Um, but I could imagine this would be a mechanism simply to slow, uh, AI capability development in a way that, to me, is attractive and also gets at this question of how do we govern RSI. I don't think that's sufficient because it doesn't give us the insight and control that we need, but it does achieve the pace.

**S00711–S00728**

Can I tell you what just worries me at a conceptual level about this? So I mean, I agree that the pace of progress is very fast, and it could become troublingly too. Maybe it already is too-- troublingly too fast, and we just need to, like, slow it down. But I worry that, like, slow it down for the sake of slowing it down. Like, I want-- if I slow it down, I want to slow it down for something. I want to slow it down to gain better understanding or to accomplish some technical objective. Um, and one thing that, um, groups of people who, who get into a, you know, a groupthink dynamic will often tacitly make assumptive assumptions and also gravitate toward the things that they can measure. And, like, what does the machine learning community do at a basic level? Well, it measures the capabilities of AI models. That's what it does, like, right? You train models, and then you make evaluations, and then you see how the model does, and then you make the model better at those evaluations, and you do that over and over and over again. Um, and like basically, right? It's more complicated than that, but like at a very basic level, you could think of it that way. Um, and one of the things I worry about with the obsession that the AI safety community has measuring capabilities, it's like, aren't you just doing what you know how to do? Um, and might there be like more complicated things that we need to measure? I'm not saying the capabilities aren't relevant. Of course, they're relevant.

**S00729–S00745**

Of course, we need to measure those really well. But it's also like, we're very good at doing that, and maybe there's like actual problems that this creates that we need to get better at measuring and like- Actual questions we have and answers we want to reach that we need to get better at articulating. Because it seems to me that any pacing mechanism that's going to endure for a long time is going to put the government in the position of being an allocator of trillions of dollars of capital. And that's not inherently a problem. Government is an allocator of trillions of dollars of capital right now. But typically, when you give the government that kind of power, and I am worried about concentration of power in government, you typically articulate like specific reasons why. And there are like, like, I think we could do a much better job of articulating what those things are and like to be sent there are problems we want to mitigate of like measuring those problems. So while I do think we are in like a little bit of a crisis moment right now, I don't want to say crisis, but we're-- there's like an urgent situation that is happening, right? And like we have to deal with things on a time-- on a very abbreviated timeline. And so like, um, I'm open to the idea that like, yeah, okay, fine, we just have to slow down for a bit. But like, I don't really think that's a very durable political economy, um,

**S00746–S00749**

and I worry that it could lead to bad outcomes in the long run. So I, I do-- I always try to say this, um, and I try to be like, you know, a little bit annoying about this point, um, even though I don't just be a bit like, yes, like we do need to pace the frontier.

**S00750–S00761**

I think it's a incredibly important point, and it's one that I've been harping on increasingly, which is we focus so much on technical evals, which are important, and it's something, to your point, Dean, we know how to do. Something that I want far more investigation of is governance evals, right? Right now at many of these labs, it's a single person who signs off on many of these decisions. Uh, there was a tweet this morning from someone at Anthropic saying, "Don't worry, my decision will be..." And you're like, "Huh? My? That's weird." Not our, not my team, not even several committees, but my decision. And, uh, you know, it doesn't take a poli sci PhD to know that singular actors making consequential decisions is generally not governance 101, right? You're going to get an F. And yet we haven't thought through what frontier AI governance looks like, in my opinion, internally. But Dean, I, I want your insights on this because when you first talked about moving to OpenAI-

**S00762**

Yeah.

**S00763–S00766**

-one of the things that's within your ambit is thinking about how this novel crazy institution, which is a frontier AI company, can govern itself and can operate. You mentioned, for example, the Mission Alignment Committee at OpenAI as something that you sat on, uh, uh, within the company.

**S00767**

Mission Advisory.

**S00768–S00769**

Mission Advisory, apologies, uh, to the MAC. Um, but how are you thinking about, and how has your thinking changed since being at a lab-

**S00770**

Yeah.

**S00771–S00772**

-about how to govern these? If you were a founding father, how would you write the own constitution of OpenAI?

**S00773–S00790**

Well, so I mean, it's true. Like, I am an active participant in the internal governance of a frontier AI company right now, um, and there are decisions that come across our desk every day, um, on the, uh, uh, you know, on this body, which are-- to be clear, we are, we're an advisory body, so we don't make decisions, but we have to make a decision about what to recommend, right? So when I say decisions, that's what I mean. We make recommendations to the, to the ultimate deciders. Um, but, um, uh, you know, what I would, uh, I guess broadly speaking, like my current view is, you know, you shouldn't trust us alone, right? Like, we do need oversight, I think. Uh, um, a lot of the way that, you know, the, the-- an area that I draw inspiration from a lot is financial services and in crypto and banking. Um, and if you look at the way that like banking regulation works, you have bank supervisors, you have these external people who are embedded in the institutions and who are in constant dialogue with the senior management teams, with the internal risk, uh, um, assessment staff at the financial institution, with the boards in some cases. And so a lot of, you know, when you see people say, "Oh, my decision will be good," um, or, you know, frankly, when you see it's opposite side of the coin, but when you see people saying, you know, like this, the entire AI, uh, boom cannot be sustained without one man, Jensen Huang, uh, at the helm of it. Um, I don't actually think that's true, but,

**S00791–S00807**

but regardless, like, um, you're seeing indicia of very thinly institutionalized, uh, uh, uh, industry here. And I think like you just have to, you have to like build up institutionalization. So what I would say is like, the first thing I would say is we need checks and balances on us, right? Um, now, there are also ways in which we participate in a system in which we supply the checks and the balances. So a strange thing about frontier AI that makes it fiendishly hard, and the reason you can't just have the na-- we've come by national security in this conversation, but the reality is like we're both like a national security, a part of, you know, a, a critical component of, of the national security of America. We're also like a newspaper or something like this, right? We are providing informational tools which every American will use to express themselves and to interrogate reality, and thus ultimately to figure out what they think and what they want to say. And so, like, we are deeply implicated in the individual liberties of the, of the American people and of the people all over the world. Um, and so it's like, it is this incredibly complicated balancing act that we have to strike. I would say, um, you know, in general, we try to take, uh, kind of a common law-inspired approach to a lot of our decisions. So, you know, we think about like, are we setting precedent here? What precedent do we want to

**S00808–S00825**

be setting? Like, how will we apply this in the future? How should we apply decisions we've made in the past, right? So there are, um, things that we inspire, that, that, that we take that are inspired from, from that aspect of American or Anglo-American governance. Uh, but there's like much more to develop here. Broadly speaking though, most important single thing I could leave you with is this isn't just one- It's not one group, it's not one company. It's gotta be, um, you know, a, a, a pretty, uh, a mesh, a mesh of, of entities that check one another. Um, and that's how we'll get this right in the long term. And I think we, you know, I've seen progress in the building of that ecosystem in the last year. We have a long way to go. Um, these things don't-- One thing that's very frustrating when I talk to people, especially like from AI Safety in Berkeley, is they're like, "Great, so we need to create this in the next year." And it's like, right, but that isn't gonna happen, um, because these things do take time, right? An oak tree does just simply take time to grow, and there's nothing you can do about that. Um, and so a lot of this will come down to the judgment of a small number of people. I think that's probably a reality. Um, but the-- to the extent law can provide transparency and structure, I'm like very in support of it, which is part of the reason I support legislation, because this is going to-- like, these decisions are going to get made either way. There's gonna

**S00826–S00829**

be a governmental role in this either way. And so the question is really like, can we provide-- Laws are intended to provide structure and clear rules to everyone, bright lines to everyone. And I, I feel like that's the thing we really need our legislators to do right now.

**S00830–S00839**

You know, I think you answered, uh, just now the question that you asked of me a few minutes ago, which is, you know, what are we gonna do this? Why are we pacing? What are we gonna do with this time? And, you know, if it's your belief that the institutions that we need are not gonna grow up in a year, uh, to manage this technology, which I agree with, then, you know, you can draw the lines on the curve the same way I can. And a year from now in AI, absent some kind of slowdown from this current trajectory of acceleration, we will see extraordinarily capable and maybe dangerous things. And what I am saying is we need to pace, in some sense, for pacing's sake, so that we can build, amongst many other things, the security standards, the safety standards, and the governance standards, uh, to manage this technology.

**S00840–S00847**

Yeah, I think it's-- what I said is like relatively nonspecific and abstract, so I think we need to make that like much more concrete. But I would, I would say like to the-- yeah, we need like-- we need to-- I'm not saying that what I said, like, like, we need to answer the questions about what pacing achieves. I wasn't trying to suggest that we shouldn't do it because there are no good answers to that question. I think there are many good answers to that question, but we do need to know where they are. Like, we need to like write them down and have them in a list, you know, somewhere. Uh...

**S00848–S00862**

I, I like it. Dean's list. Uh, and you can take that many different ways. Uh, uh, but I do think it's worth highlighting that we're already, to your point, Dean, seeing this emergence of an oak tree where we have groups like Alex's new entity, Who Decides? We have the, uh, cryptography independent review group seem to form in a matter of hours and is now a hugely important body for the future of humanity. That's pretty exciting. But just seeing how, uh, to borrow from Ashby's law, right, as the complexity of a problem increases, you need a more complex response, and we're getting a lot of complex solutions that are developing here. But before we, we start to move to the end of this, uh, Ben, I'm really curious because both you and Dean had incredible front row seats to frontier AI governance at the White House. Uh, Dean has ended up at a lab and has celebrated or noted, um, and Dean, correct me if I'm wrong, that part of that decision was shaped by feeling as though being at a lab was where he could have the most impact on some of these, these issues. You are a professor here at wonderful Johns Hopkins. Uh, you are an advisor to Anthropic, but you teach students, you show up to class, you lecture. Why?

**S00863–S00879**

Ultimately, I think one of the most reassuring things for me about where we are in 2026 and where we were in 2021 or even 2024 is how much interest there is in this society. You could fit the entirety of the AGI pill people in the US government in 2021 in the first row, uh, uh, here, which for those listening on the podcast, there's not that many seats in the first row. Um, and I think I have always found that, uh, first of all, I like teaching, I like engaging with students, but I also like the talent development part. I really liked when I was, I was taught at Georgetown before the-- I came to the White House. I really liked when I would be in the White House in some meeting and someone would come up and say, "Professor Buchanan, I took your class in, in Georgetown," and like, you know, "I've, I've, I've learned things," or, "I did, I disagree with you," whatever it is, but like I've, you know, this is the, uh, I'm-- your class at least helped in some way, even if by proving counterexamples, uh, to my development as a policymaker. We just need a lot more people, and I think part of, uh, teaching is that. Now, there's ways you can grow the field that are not master's degree programs. I think there's a lot of great groups, Blue Dot being one of them, for example, that has done that, but I think that's an important thing. And I also think, um, I value the, the independence of being able to say what I think.

**S00880**

So Anthropic has no idea I'm on this podcast. They, you know, no control over-

**S00881–S00883**

Hopefully they have some idea. \[laughing\] Anthropic employees, please listen to Scaling Laws. Uh, Alan, Alan, you're on notice to spread the word to your friends. I hear you're listening.

**S00884–S00889**

They had no idea that I was coming on this podcast. Surely they'll all listen after that. Um, I think it's just very-- I really value the opportunity to be independent, to say what I think, to not check my comments with anyone, uh, to write a book that has what I think in it. And that, that is one of the great joys of academia, is this is one of the, you know, places in the world where you are paid to tell the truth as, as far as you can see it.

**S00890–S00892**

Speaking of that, that freedom to express your views in that way, one of the things I've admired about both of you is your willingness to think out loud in a conversation that changes really quick.

**S00893–S00894**

Dean is a much more prolific tweeter and Substacker than I am, so prepare for worse. He is much more out loud. Um-

**S00895–S00896**

I was gonna say, Be-Ben, I think you had a three-year gap between your tweets. Uh, it, it was impressive. Uh, we-- the book came out, and I'm glad that you're set-

**S00897**

I think the previous one was the executive order in 2023.

**S00898**

Okay.

**S00899**

I almost didn't tweet, and then I thought I missed.

**S00900**

We need more Ben tweets, just for the record.

**S00901**

No one wants more.

**S00902**

Oh.

**S00903–S00913**

You, you, you did just publish a book, which is pretty thinking out loud, even if Dean's combined writing is far longer than your book, which, which I think probably stands up. But, but I mean it that both of you really have wrestled with issues before they are settled. And, and I just, from a personal standpoint, how do you think about how much conviction you have in an idea before you publish it? Um, do you push the frontier of new ideas that are out there? Do you wait for there to be more consensus? This is, uh, an environment, a debate where people don't always act in good faith. Both of you have had various versions of people taking things you said or didn't say out of context. How do you think about how sure you are when you put something out there, and what can perhaps we all do to encourage a higher level of debate and ideas when dealing with AI?

**S00914–S00931**

Yeah, that's a really good question. Thank you, first of all. Um, I tend to have a pretty happy-- like, I'm, I'm pretty trigger happy. Uh, if like, if there's an idea that I think is, you know, especially now because, um, the, the nature of my role now and, and the size of my audience and whatnot, um, I feel as though to some extent I'm like a starting gun. And if I say, like, this is an interesting area of research, there's like, you know, a reasonable chance that someone will actually just pick up the ball and run with it. So I do often try to put-- I try to throw balls in the air, and I sort of hope that other people, um, are inspired and, and will, you know... And, and I-- there are, there are people that have done that and have told me like, "Yeah, you're actually-- you've been like counterfactually responsible for my like developing a lot of ideas in this field." And it's like, "Great, you contributed way more to this than I did, and you're going to be like a superstar in this thing." And so, like, I do try to think of my work as generative. Also, that, that goes for within OpenAI too. There's a lot of, um, there, there's-- there's ideas and material, written material that I share, um, exclusively inside of OpenAI as an employee there, um, and it is intended-- it is only effective if it is generative to other teams at the company that are working on different things. Um, so I, you know, I wouldn't-- I never say things that I don't believe are true. Um, but if I'm

**S00932–S00938**

like uncertain about whether an idea is good, I try to be like, I try to be like pretty straightforward about what my level of uncertainty is, you know? Like, yeah, like-- and actually, that's often the thing that I'm emphasizing for purposes of being generative is like, here's what we don't know. Like, here's specifically what we don't know. Like, that's the thing that you should go jump, you know, jump towards. So that's how I approach it. I have a feeling Ben is very different from me in this regard.

**S00939**

One tweet every three years, yeah.

**S00940**

Yeah, yeah, yeah.

**S00941–S00946**

I think there's two parts to your question, and I want to just untangle them. They're both really important. The first is conviction, when do you know you believe something? And then the second is, what do you-- what kind of stuff do you put out publicly? I think the conviction question, um, Arthur C. Clarke, the great British futurist, has, uh, this book on predicting the future. He says there's two ways you can get predicting the future wrong. The first is, um, a failure of imagination.

**S00947–S00963**

Ben Franklin, who lived before the discovery of the atom, never could have imagined atomic weapons. And at some point, you're just like, "Well, okay, good." You gotta be pretty, pretty forgiving about that because nothing he could have done. The second, uh, kind of failure of predicting the future, Clarke says, is much more insidious, and that's a failure of nerve, which is the data staring you in the face, but it so directly challenges your understanding, your previous understanding of the world, that you don't believe it. And he gives so many examples in the book, and then the similar, um, uh, Thomas Kuhn book, Structure of Scientific Revolution, about sort of really eminent scientists, really eminent people looking at data and saying, "No, we will not change our mind here because it so challenges what we believe." The expression, "Science marches forward one funeral at a time," comes from this idea. I think if I've done anything, it is sort of saying like, I will not succumb to the failure of nerve. And, and certainly I believe in 2020, 2021, we had strong conviction, our group has a strong conviction about AI's importance to national security, computing power's importance for AI, why America had to act. The data wasn't completely in, but it was in enough that it was like, we are going to act on this. So I do think there's a sense of how do you form convictions, and how do you force yourself to

**S00964–S00981**

say, even if this is a really a pivot from where the world is, how can I be contrarian in a good way? As far as accomplishing anything, I think that is-- it's born of that kind of conviction. And there's a chapter in our book called Conviction for sort of about what, what would you do if you had conviction on AI? And the second question is, what do you say publicly? I think to me, if Dean is all about the sort of firing the starting gun and the, the synthesis and the generative nature of this, I certainly view books as a synthesis, which is I live with this question of AI now and AI governance and national security for probably like 10 years. And for most of those 10 years, it was the primary thing I was thinking about. Can I take what in math terms we call a hyperobject, this vast disentangled, um, array of technical and policy, um, minutiae and ideas and complexity, and can we synthesize it into something that you could read in, in 300 pages or wherever it is? And I find that, by the way, this is the same arc for doing something in the classroom. You just have to be mildly more entertaining. What do you do in the classroom? But it's this question of like, can you structure and synthesize vast disparate ideas and make them workable for people? To me, that is, um, uh, simultaneously a joy, I think a service to people, but also a service to oneself because you don't really understand the ideas until you force yourself to write it or teach it.

**S00982–S00984**

So we're running out of time here, and I know everyone has holiday plans. I know one man on this panel, I won't name who, has three holiday parties this evening, uh, which is impressive and-

**S00985**

Is it the only elected official on the panel?

**S00986–S00993**

It may be. It may be. I'm not going to name names, but yes, uh, uh, one man is, is quite busy, uh, among very busy men. Uh, so yet remarkably, the three of you are all dads, and you are all raising youngsters. And, uh, the end of the year is always a time to kind of reflect on what we want for ourselves and for our families. And so, how are you all thinking about continuing to raise a little one in the age of AI, and what will be sticking with you as you enter yet another year of being a father? And Alex, I know you've, you've thought about this, so I'm going to put you on the spot and make you go first.

**S00994–S01011**

I think, uh, it is impossible. We-we're all relatively new fathers. We have, we have quite young ones. Uh, it is impossible to predict, you know, the things that most parents have thought of for kids. Oh, what job will they have? What does the economy look like in 17 years? That's a ridiculous question to ask. Um, for me, I think, uh, fatherhood, parenthood has been a deep connection to humanity, that as we, uh, wrestle with the approach of the machine gods, um, thinking about the values that you want to imbue and just having those moments separate from all of policy to think about, you know, why being pro-human matters so much and to celebrate those, those small human moments. Um, you know, there, there's-- I, I had this joke, uh, right when my son was born that-- because the first three months, what they're picking up, you know, that, that he was the only human on the planet that was learning faster than AI. Um, that's a pretty impossible standard to hold him to, given how AI is advancing. Um, but separating out from the, you know, what they are learning and how they're learning, just having those small moments to remember why we are doing this thing and also to, to feel our shared humanity across borders, across ideology, across these debates. Um, it's obvious when you step back, but sometimes for me, parenthood is a little shortcut to that step back and remembering that, you know, we're all on team humanity, or at least I hope we all are.

**S01012–S01013**

I'm thinking a team humanity onesie could be a great stocking stuffer for all those, uh, looking for ideas for, uh, the assembly member. Uh, Dean.

**S01014–S01031**

Yeah. My year was kind of-- it's been a crazy year. Um, my year was kind of bookended by two, two, two of my, my favorite essays I wrote this year, kind of at the opposite ends of the year, and they were both actually kind of about my son in a way. Um, one was about the Anthropic Department of War dispute, where I characterize, it's-- I talk about the death of my father and watching the death of my father occur in front of my eyes. But I also say, you know, that, um, like, life is this kind of series of awakenings. It's like the new-- and when you're watching, you know, that-- I was in that three-month period when I wrote this essay. Um, uh, and, uh, it's like amazing to watch this like progressive series of awakenings that I'm still watching, and that I suspect I'll watch in my son for the rest of, uh, the time we're on this planet together. And, um, uh, I kind of think that there's a new order of the ages, as they would say, novus ordo, ordo seclorum, that is being birthed here. Uh, we don't know what it's going to look like, and it's not just the AI itself, it's this giant institutional order that we're going to build. The piece I wrote at the end of the year was called The Silent Consensus, and it was about, um, this idea of, in the-- in many in the AI research field, that AI is going to be this thing that sort of rules over us, that we will submit to, uh, in terms of we will submit privacy over control of world affairs to, to machines. Um, and I want to reject this. And

**S01032–S01040**

the reason I want to do that is because I, I-- well, one of the reasons I want to do that is because I want a future, uh, where, uh, my son and your children, um, continue to have, uh, privacy over, over our institutions and, and over world affairs. Um, and so, you know, in many ways, I view like the work, the, the, the work that I'm on, the work that I do, which unfortunately brings me away from my home a lot of the time, um, to travel and whatnot, um, I view it as trying to articulate what that institutional order will be, and it is like fundamentally motivated by a desire to keep humans in charge of the future. And I feel that no more viscerally than when I look at my son every day.

**S01041–S01058**

I agree with all of that. Um, my daughter is 16 months old. My daughter will never know a day of her life in which machines are not smarter than she is. And if we are right about where the future goes here, we probably live in a world in which intelligence matters less than it did for any of us. And, you know, you wouldn't be in this room or on this podcast if you didn't have some returns to intelligence in your life. I suspect the returns will be lower, uh, for intelligence in the future. So what are the things that val-- that we should value more, that we will value more, um, in a world in which intelligence latter-- matters, uh, less? And put differently, what are the kinds of values that Alex mentioned that, that I try to-- will try to teach my daughter in this world in which intelligence matters less? I've come up with three. The first thing, value is, uh, agency. And I think for better or for worse, AI systems will let all of us do more things than we could before. And what will matter more in a world with each of us having more capabilities, can we pick the right problems? Can we be persistent in solving those problems? Can we use these machines? Can we be agentic in driving something out, uh, into the world, uh, in a time when everyone, for better or for worse, will have the option of being more capable? So I think teaching agency, um, uh, is really important. The second one is what you might call empathy or human connection.

**S01059–S01067**

I think each of you guys talked about this, and it's really important as well, I think, in the, in the age of AI, which is in a world in which the, the careers of intelligence matter less, I hope that the careers of human connection matter more. That's not just from an economic perspective, it's also from a family, from a friend perspective. There's a lot of reasons, you know, Derek Thompson's done great work on this, about loneliness and so forth. There's a lot of reasons why technology, including AI, is driving us apart from people in the workplace and in our personal lives, and I hope to teach, uh, a corrective to that and say, here, hope to teach and, and frankly, to model a corrective to that. And then the third one is, uh, craft.

**S01068–S01081**

And, uh, you could define craft as doing things for their own sake and getting the details right of a thing you are doing, uh, for its own sake, independent of whether or not someone's going to pay you. I think actually probably is good for the professional success if you, if you do things. I think all of us have, have written quite a bit over the years. There's an obsession. The only way I know how to write a book is with a deep obsession to it, and that probably exceeds the obsession any reader will ever have for it, but I think yields a better product in the end. But even if craft weren't good for the professional success or the, the economy or whatnot, I think it's good for the soul. Uh, and I think especially in a world in which everything can be instant from an AI system or from other technology, craft is one of the values I hope to teach, one of the practices I hope to teach, because I think it is a corrective to that instantaneous nature and is-- it, it forces a, a contemplation that I think is very healthy and, and, you know, probably very nourishing in, in the world that is coming.

**S01082–S01087**

Yeah. Well, those were three fantastic reflections and a wonderful conversation on the whole. I know, uh, folks are going to be heading out, but I want to say a huge thanks again to Johns Hopkins University for hosting us. In protect-- uh, in particular, Professor Scott Warren, uh, was excellent in bringing us here, so huge kudos to Scott. And please, can we hear a round of applause for Dean and Ben? \[applause\] Scaling Laws is a joint production of Lawfare and the University of Texas School of Law.

**S01088–S01094**

If you value the work we do at Lawfare, you can support us by becoming a material supporter at lawfaremedia.org/support. Supporters get access to special events and other Lawfare content we produce exclusively for them. Please rate and review Scaling Laws wherever you get your podcasts, and visit lawfaremedia.org for our written work and other podcast series. You can also follow Lawfare and Scaling Laws on X and Blue Sky. Scaling Laws is edited by Noam Osban of Goat Rodeo, with music from Alibi Music. As always, happy prompting, and thanks for listening.

**S01095–S01100**

\[music\] It's not difficult to find out who. It's easy to know what and where. But why is harder. Why takes patience, intelligence, determination. Why takes over 700 of the best journalists in the world, united by a fearless drive to unearth the truth. Why is difficult and more important than ever before. For the why, Financial Times.

END OF TRANSCRIPT | Episode: ACast-6b21e7b469e72c235a68e61b-458b1c724cac | Revision: r1 | ASR fingerprint: blake3:f5da44761956ccfc7fe66a719db6d7691aa38f47ca45baadf5eea15377bc318f | Schema: compact-v3 | Segments: 1100 (S00001–S01100) | Segments fingerprint: blake3:189b2c540b46224e30c1604b4cd554890586b112128814e20e10f4fdf0525b4c
