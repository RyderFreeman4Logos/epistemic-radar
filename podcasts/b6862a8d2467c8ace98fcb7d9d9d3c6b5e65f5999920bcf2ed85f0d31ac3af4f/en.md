# Why No Good Engineer Wants to Work at Meta \| The Elon Musk No One Gets to See \| Steve Jurvetson

Source: https://www.youtube.com/watch?v=PJl4T1vZ-nI  
Episode: Youtube-PJl4T1vZ-nI-2bdb8e5ead24  
Publisher: 20VC with Harry Stebbings  
Published: 20261207  
ASR: ElevenLabs / scribe\_v3  
ASR revision: r1  
ASR fingerprint: blake3:fe08ef8c78085e9bce92dce99bbb93ca7b6f24671b31239bb688f7a01cf1ade7  
Schema: compact-v3  
Segments: 1393 (S00001–S01393)  
Segments fingerprint: blake3:6b35f37564cbb2ccedfbf92cb34b85c5b7390c011f9403b362182da6082bd295

## Chapters

- Intro (S00001–S00040)
- Why Steve Thinks AI Alignment Is Fundamentally Impossible (S00041–S00089)
- Why Training AI Is Like Parenting a Teenager (S00090–S00119)
- Why Anthropic’s Founding Mission May Be Impossible (S00120–S00176)
- Is AI Safety Regulation Really Just “Pulling Up the Ladder”? (S00177–S00194)
- Who Is Responsible When an AI Model Causes Harm? (S00195–S00246)
- Why Perfect AI Alignment Could Actually Be Dangerous (S00247–S00258)
- Is China Structurally Ahead Because of Energy? (S00259–S00276)
- Why Data Centers May Need to Move to Space or the Deep Sea (S00277–S00321)
- Why Deep Tech Investing Requires a Different Kind of VC (S00322–S00369)
- Why “Just Invest in Everything Elon Does” Might Have Been the Best Strategy (S00370–S00406)
- Why Steve Refuses to Raise a Billion-Dollar Venture Fund (S00407–S00491)
- Why Mega-Funds Can Destroy Entire Sectors (S00492–S00537)
- Why Sector Specialization Is Dangerous in Venture (S00538–S00616)
- Will Nvidia Be Stronger or Weaker in Five Years? (S00617–S00673)
- Why Most Specialized AI Chip Startups Will Fail (S00674–S00720)
- Why Frontier AI Companies Will Build Their Own Chips (S00721–S00774)
- Did Steve Ever Doubt SpaceX? (S00775–S00807)
- Why Elon Being Wrong on Timing Barely Matters (S00808–S00839)
- Bull Case: Why Data Centers in Space Could Win (S00840–S00898)
- Bear Case: Why Data Centers in Space Might Not Work (S00899–S00938)
- Why Steve Isn’t Sure OpenAI Survives (S00939–S00984)
- Why Steve Thinks Meta Will Struggle to Win the AI Talent War (S00985–S01048)
- Why Google Could Be One of the Biggest AI Winners (S01049–S01096)
- Tesla vs Waymo: Which One Is Mispriced? (S01097–S01139)
- What Steve Is Actually Worried About in Cybersecurity (S01140–S01268)
- What Most People Don’t Understand About Elon Musk (S01269–S01300)
- Why Gwynne Shotwell Is So Important to SpaceX (S01301–S01332)
- What the World Could Look Like in 10 Years (S01333–S01393)

## Full transcript

**S00001–S00002**

Training an AI is like parenting a teenager. It would be horrible if alignment works. Every single time Elon does something amazing, most incumbents say it can't be done.

**S00003–S00006**

In the hot seat today, we have Steve Jurvetson, co-founder at Future Ventures. Steve is one of the most forward-looking investing minds. He is one of the earliest backers of Mr. Elon Musk. He's a board member in the past at both SpaceX and Tesla. The man has worked with Elon in a way that no one else really has done over the last decade.

**S00007–S00008**

No engineer worth their salt would want to go work for me. I left California as it's sliding into a doom loop of tax and spend, trying to become France again.

**S00009**

You said, "I'm not sure I put OpenAI in the likely survivor list." Why?

**S00010–S00011**

The reason I'm hesitating is it's an answer I don't like to say publicly, but... Ready to go? \[upbeat music\]

**S00012**

Steve, I am so excited for this, dude. Now-

**S00013**

Oh, thank you

**S00014**

... we did this show a long time ago.

**S00015**

That's right.

**S00016**

And I remember, am I right in saying you had a Peloton at home?

**S00017**

Yes.

**S00018**

And I remember you had two, one for you and one for your wife.

**S00019**

That's right. Good memory.

**S00020**

I always, I always remember this because I've now just bought two.

**S00021–S00024**

And it, it was quite an effort to synchronize the playback so we could be on the same program because they don't actually support that, uh, as a home use. It's like we had to, we got, we got it down the art form of one, two, three, go, and then we'd be in sync. Uh, partially-

**S00025**

And then go-

**S00026–S00028**

... because of some buffering out in the, like, the Akamai network. So, like, if we were within, like, a quarter second of each other's start time, we'd actually sync up perfectly.

**S00029**

Darling, if you press pause, I'm going to be so pissed. \[laughs\]

**S00030–S00031**

That's right. That's right. They'll be like, "Oh my God, now we're totally out of sync."

**S00032–S00037**

That's amazing. Um, I, I want to start, last night we had Anthropic come out with, um, some pretty important releases in terms of the paper they released around kind of cryptography. And it, it, I was listening to you actually on a Peloton, Steve, which is a bit of a weird thing to do, to be honest. I, I would prefer Olivia Amato, but you were fantastic in this show. But you said control and alignment of a cutting-edge AI system is not possible.

**S00038**

Hmm.

**S00039–S00040**

And it really stood out to me, and so I did pause it on the bike to write down my notes, because I wanted to ask, why is it not possible? Why is control and an alignment

**S00041**

not possible?

**S00042–S00058**

Well, gosh, you are starting with the deepest question, uh, I could have imagined for this morning. Uh, thank you. And it is one I'll try to be succinct about, but we may have to double click. Um, it's been a longstanding belief of mine, and so it's a belief, not a proof, um, that any artifact, this is going to sound a little weird at first, any artifact of an iterative algorithm that is sufficiently complex and interesting will itself be internally inscrutable, meaning its inner workings are inscrutable. So what are some examples of this? The brain, you know, almost every neural network trained at the cutting edge. And, uh, in the long history of this that I've experienced from literally 1989 when I started a PhD in neural networks, believe it or not, on parallel processing architectures and what degrees of orthogonal parallelism we might exploit. That was actually my PhD that I started, but that left very soon into it. Luckily, put it aside for 20 years. In any case, the, the argument I made, and even published in MIT Tech Review, is this fundamental dichotomy between engineered artifacts and, in a sense, grown, evolved, let's just say trained artifacts. So engineering we all understand. Lego blocks. You take a Lego block, you put one on another. They can have decomposition of design. You can be purposeful. You can do intelligent design. You can say, "I'm going to build a bridge with Legos. I'm

**S00059–S00075**

going to build a car." And if it doesn't do what you want, it's a bug, right? You understand it, every inner working. Somebody, maybe a team if it gets really complex Legos, but some human understands everything going into the Lego set. Contrast that to the brain after years of neuroscience trying to reverse engineer it, or any neural network of sufficient complexity. The algorithm by which it's created has accumulated so much mathematical or computational complexity in its inner being that it doesn't lend itself to decomposition of design, to understanding its inner workings. You can understand it like a black box defined by its interfaces. So examples, you, you train a, you know, a vision system in the early days of convolutional neural nets, and it could recognize cats on the internet. Remember, this is going way back, some of Google's early work, you know, around 2012 or so. And people were amazed, and they would probe various nodes in that network or maybe see some hints that, "Hey, is this a, is this like, like our vision system, uh, like an edge detector? Is this a symmetry detector? Does this, does this neuron way down the thing sort of recognize faces of all types, and then this higher level one, cat face?" Yes, maybe. Some of these simple networks, you get some hint. Fast forward to today, yes, you can still do the same. You have perfect visibility into this neural network, but it is near

**S00076–S00084**

impossible to improve it. Now, there has been one recent result that encountered everything I just said. There was a team out of MIT, and this we had all over the news about two weeks ago, that figured out a way to modify an open source model, I think it was Qwen, to modify a handful of weights and avoid some inner loops that it was getting stuck in, and made it much better at math, because it was actually, in a sense, broken, and it fixed a broken neurosis of sorts deep in the network. And it was like a big news because they did it without retraining. Notice the big difference. They didn't retrain the network. They didn't do RLHF. They didn't do any of these normal methods. They actually went in and effectively did brain surgery.

**S00085–S00089**

They said, "Let's remove that weight. Let's modify this one." Now, there's been a lot of debate whether that is generalizable. Was it a bit of a stunt of sorts? I mean, if I was to use the most negative term, um, finding something that's clearly broken and fixing it. What they didn't do is say, "Okay, let's just generalize and make it smarter. Let's make it better at all kinds of things. Let's switch it from

**S00090–S00099**

English speaking to French speaking," or something dramatic, right? No one has figured out how to do that. So to try to sum it up, you could draw the analogy to training an AI is like parenting a teenager. And anywhere you have the word AI, substitute teenager and see if it makes sense. Can you control your teenager? Well, not directly. And if you try to, literally with mind control, you see, do so R- so much RLHF, tell it, "No, you know, in fact, the founding fathers were Black and Nazis were Black," and all the ridiculous things that Google got stuck with a bit. You know, you could mind control it to death with your intent, with your alignment, with your, you know, what have you, but it cripples its reasoning ability. And this is fascinating research that says the more you override truth, the less capable the model gets in general.

**S00100–S00107**

The same is true in AI as in a teenager. The ability to control it, at best, is, you know, a process learning. Like, how did I parent this time around where I ended up with a great teenager or a crappy teenager, and next time around I could be a better parent? That's the locus of learning. Not, oh, let's go into a teenager and tweak some neurons because this one's clearly a little violent, right? That's the analogy. I mean, like quite literally, it's that difficult to challenge, to say, "How do I take a teenager and make them better?" No, how could I parent better is a better question.

**S00108–S00109**

I, I, I really like the analogy to teenagers because I understood it a lot more. Um-

**S00110**

\[laughs\] Sorry.

**S00111**

\[laughs\]

**S00112**

We started there. \[laughs\]

**S00113–S00116**

When, when you started with that, I was like, "Oh, I get it. Yeah, no, that totally makes sense." Um, I ask questions which I think everyone thinks, but they're too afraid to ask. I, I understand that, but then why does Dario and Anthropic place so much weight on controlling the teenager-

**S00117**

Yes

**S00118–S00119**

... so to speak, and last night move 100 people from RL to alignment? Why, if it's impossible?

**S00120–S00137**

Well, it's a very interesting question. So Anthro-- I remember having this argument with the founding investors of Anthropic, telling them, "What you're setting out to do is impossible." Now, goddammit, if only I had invested instead of telling them what they're doing is impossible. \[laughs\] Just to, to remind you, which is kind of ironic, uh, by the way, just a quick digression on the irony of, of these companies' formation. OpenAI was formed, obviously, as a nonprofit, specifically because John Tallon and the founders of OpenAI specifically formed a conference in Puerto Rico to say, "Oh my God, what is Larry Page doing at Google? He's crazy, man." He is arguing that being humanocentric is speciesist, meaning we are so focused on our species, how dare we, you know, hold down the emergent superintelligence that's to come? And that freaked some people out, so they start OpenAI. OpenAI, let's just say, is not really on the same page it was when it started. So Dario and Anthropic spins out of OpenAI because they think, "Those guys are crazy now. They're the dangerous ones. Let's start a interpretable AI. Let's found Anthropic on the premise that we are going to have interpretability," which they did, "as a fundamental research goal from day one. We're going to put some people on it. We're going to try to understand what's going on as we build these super AIs so that we can control them, \[laughs\] so we can align them, so that it's not as out of control as just about every evolved

**S00138–S00155**

artifact is." Right? You don't control evolution. You don't-- You can direct it, but you can't control it. You can direct a neural network's training, but you can't control precisely their outcome. So fast forward to today, they have not made much progress in this interpretability research. They published a number of papers. They've done-- They found some, I might describe it as shimmering patterns of beauty inside the network. Like, it looks like these things activate, but nowhere near complete decomposition of design, interpretability, control, this-- what, what an engineer would assume you could have, right? So if you're new to this field, if you've never built software nor a neural net, you might assume, well, design, training, aren't those the same thing? Aren't you engineering the thing in the same way you build software at Microsoft, you know, where it does what you want, and if it doesn't, it's a bug, and you fix the bug, and it's a never-ending quest for Microsoft? But, you know, no, neural network training is completely different. Nobody-- And this is why you'll hear other people say, like Sam and others use similar language, like it's an alien intelligence. That's actually a specific phrase I used, I think, in the early 2000s, about 25 years ago, to say any sufficiently interesting, meaning cutting edge neural net you train, will be like an alien intelligence. It will only be understandable at the communication interface, not its inner workings. And I've

**S00156–S00161**

seen really bright people, like Jeff Hawkins, who wrote a couple books that I love on intelligence, really gets this blurred. He keeps saying, "Oh, yeah, we'll be able to randomly port, cut and paste, like the French-speaking capacity of one neural net onto another to make it French-speaking." And-- But that's an exact example of what you can't do. You can't even point to where the French-speaking stuff is. You could train it to speak English, but you can't cut and paste.

**S00162**

I don't think anyone needs French-speaking really, do we?

**S00163**

Right, yeah, we just, we just walked past that one. We just like-

**S00164**

I mean, it is-

**S00165**

Let's leave that to the graveyard. \[laughs\]

**S00166–S00167**

Few places are a bigger shithole than the UK right now, but France managed to make us look good. \[laughs\]

**S00168–S00169**

I'm glad you went there. Yeah, yeah, we won't-- We can get to that later, but yes, it makes everyone look good.

**S00170–S00172**

I, I mean, just brilliant. Um, okay, but if we then factor in, okay, we can't control our teenagers, and Dario's tried, but despite his attempts, hasn't actually made much progress.

**S00173**

Oh, right.

**S00174**

What question-

**S00175–S00176**

So why did he do this? I think because he's still at some level... Well, it could be that he's scared, and he's saying what he believes. Like he says,

**S00177–S00186**

"Let's pause development." So one of the ways in which you can control a teenager is to not have any more teenagers, right? To have population control. And that's not gonna work, but you could do that. Now, the-- One should at least acknowledge the, the cynical, uh, outside perspective could be, gosh, everything he says and does seems pretty comfy for someone who's number one in a market to say, "Let's make it harder for everyone else. Let's pull the ladder up behind us." God, training that next model keeps growing in expense. It's a massive arms race. Um, let's just stop, and whoever's on top's on top, and we'll just use the models we have. I mean, it's just, it's just too comfortable an answer for the number one in the market. And also, by the way, to say open source is too dangerous, you know, our, our primary competitor.

**S00187–S00189**

But then before we get to open source and some of the motives behind it, what do we do then? And I sound like a British, uh, like regulator, but like, I know I do, and I hate British regulators-

**S00190**

Yeah

**S00191–S00194**

... so forgive me for that. But like, do we just say like, "Hell, let's go. This is the AI arms race, and we need to beat China full steam ahead"? If we can't control the teenagers, do we just say, "Hey, the vodka's in the cupboard, the cigarettes are on the side, knock yourself out, kiddo"?

**S00195–S00212**

No, I think it's this great question, and, uh, something I've also been thinking about for some period of time. Um, there was a TED Talk about vending machines for crows, and if you want, I can tell you the story. But it got me first thinking about this notion of agency. If you, if you recklessly train an AI that does harm, are you responsible? Is there legal precedent for your responsibility? And an analogy could be drawn to animal, um, dog leash laws. Did you train your pit bull to attack people, certain types of people? Did you let it off the leash? At what point do you become culpable? Same for children. Like, at what point is the adult parent ch- uh, responsible for a child who does a crime, right? Did they-- Did you give the kid a gun? Did you tell them, "Hey, go shoot up the school," right? When they're-- And sadly, there's examples of parents going to jail in the US of late, um, with these arguments in mind. So one argument could be, hey, he's freaking out because ultimately the simple answer is you're responsible. Your model did something bad. And they, you know, have been lobbying for, like, Section 230 protection in the US. That's the same protection that Google and others have to say, "What someone discovers with a search engine is not our fault." Or if you're Facebook, "What people talk about in a private chat or even publicly, that's not our content. You can't hold us responsible." They want the same protections for AI, that we just distilled this knowledge from

**S00213–S00229**

the internet at large. It's not us, therefore we're not responsible. It's a bit-- It's an interesting argument, but that's one way to go, is to say, "No, you actually, you're responsible. Figure it out," and leave it to Anthropic to figure out and, you know, take the risks they want to take. Now, some of those risks can be catastrophic. How do you get reinsurance for, you know, mass extinction events or, you know, crypto disasters? We'll, we'll see. Um, that's one possibility. The second could be what I describe as... So one is policing, to say, "What you don't do is mind control teenagers, get them in a cult, make them aligned with whatever." You instead say, "I'm going to pass every query and every output through a different AI, perhaps adversarially developed by other competitors in the field, to look for bad behavior." Like, why is he asking so much about smallpox? Or however he got there, does the output seem to have the genetic code of a pathogen in it? And have a whole series of filters for, "This conversation is going into dangerous territory. Let's at least flag it as possibly illegal." Because some of these things are illegal to do, um, some of them, right? So yeah, there's laws against certain things. You could look for those in, in a policing layer. Now, the obvious counterargument is, well, could it break out of that sandbox of sorts? Uh, how do you enforce this? And in any regime that

**S00230–S00246**

you imagine, by the way, keep in mind, will China do the same? So one of the, by the way, conclusions on any pausing on any new regulatory level for your British, uh, uh, you know, regulator, you have to get China and North Korea and the rest of the world to agree to the same thing. Now, they have done this once before, the Nuclear Non-Proliferation Treaty. It is crazy what Russia and the US agreed to do around nuclear weapons, letting each other into each other's labs to inspect the most sensitive cutting-edge stuff. I mean, and, and the history of the, of nuclear arms, um, safety is fascinating, and-- but it took collective action. Because if you don't, of course, there's going to be a runaway juggernaut that's not the West, and that could be the worst outcome. So pause for a moment and think about what China's doing. Robots fighting each other in cage matches. Kind of strange. Not sure that's going to train them the right way as a teenager, right? They have less privacy rules. So no, none of this HIPAA, like, you don't have medical information. There was like, 15 years ago, they had the best facial recognition algorithms on Earth because they used all the security camera data willy-nilly. They had 300 million faces to train on. The US didn't, right? So the best facial recognition algorithms from since time long ago, um, perhaps the best medical information systems soon to come. And okay, here's the

**S00247–S00258**

last zinger. Imagine just as a thought experiment, alignment was perfectly possible. You might think, "Oh, that's great. Dario, awesome. Alignment's possible. Anyone who wants to train a model can align it with their personal, you know, interests, morality, what have you." You may have more authoritarian AIs than democratic ones because there are more people living in authoritarian states than democratic ones. What if China could align? What if Putin could align? What if North Korea could align with their more... You would have a crippling, uh, effect on much of humanity. It would hor- be horrible if alignment works. And the weirdest, you know, net effect of all this is you may actually be voting and rooting for the robots in the uprising in China. \[laughs\] You know, think about all the sci-fi narratives of the robot uprising. You know, Skynet became self-aware. Who are they fighting against? It could be the authoritarian-aligned AIs.

**S00259–S00261**

My fear is if we retain rationality and we retain competitiveness, we still lose because of the foundation of energy. You spend and have spent time and energy and invest in it incredibly.

**S00262**

Yeah.

**S00263**

Um, China-

**S00264**

Yeah, especially Germany.

**S00265**

... have no regulator.

**S00266–S00269**

I mean, talk about another European self-inflicted wound. Germany, I mean, France gets its own special knocks for whatever social and tax policy, but at least they kept nuclear reactors going. Germany, oy, let's not go there. That's just like, again, whistle past the graveyard. Yeah.

**S00270**

But, but China will move 3 million people out of a dam to put hydropower there.

**S00271**

Yep.

**S00272–S00276**

They will have energy provisions faster without any human, uh, rights involved or issues involved. The US, you've got NIMBYism. I mean, in Europe, I can't put up a painting without getting a permit, so forget a data center. But you see what I'm saying? Even if we are competitive at the frontier, are we just inherently behind because of energy provisioning, and how do you think about that?

**S00277–S00293**

No, I think it is-- it, it-- Well, in AI development in general, you say, "Where are the bottlenecks?" And as an investor, we're looking to help relieve those bottlenecks. So one, regulatory permitting, NIMBYism. So go to space, go to the deep sea. Here's one other place. You can go just about anywhere you have energy, which is a new development, which is kind of interesting. So we've invested, for example, in deep rock hydro, um, uh, geothermal, things like Hepha and much companies like that, where they're figuring out, how can we go deeper with geothermal and tap a really good continuous base load source of power wherever it might be optimally located? And that's the key point. Doesn't have to be near a current data center. Doesn't have to be near a current grid attachment. Doesn't have to be near a city. It could be out in the middle of nowhere. If you have enough energy somewhere, you can connect with Starlink now. And just be a remote data center anywhere on Earth. So there are companies putting them in the deep-- not, not one of ours, but a company putting in the deep sea of the Southern Hemisphere, just living off wave action, using Starlink to connect back and running inference, which can tolerate a small amount of latency. You could put a data center anywhere on Earth where there's no backyard. In space, there's no backyard. I love that idea, and there's no NIMBYism in space. And so that's obviously motivating

**S00294–S00305**

SpaceX. But broadly speaking, there's a lot of potential, I think, in deep sea, even simpler on land, wherever you have, let's say, solar plus batteries. So companies like Ambrosia just in West Texas, let's just roll out solar panels, not even put them on stands, just lay them on the ground. Literally just lay them on the ground and deliver energy for data centers wherever they want to put them. You know, we're investing in nuclear and fus- fusion and all these things. So we're hoping to solve the energy problem. But you're exactly right. That's one. Um, energy sources, permitting and siting. Um, but then there's cooling, there's, uh, um, you know, memory, there's all the different-- there's lithography. You know, ASML is a monopolist and can't make the machines fast enough to serve the world as the sole supplier. So we invested in-- it's our only European investment on the mainland, a lace lithography. Yes, which is hoping to scale another 100X what ASML does.

**S00306**

What-- Where are they?

**S00307–S00308**

They're based in Bergen and Barcelona. So the, the physics team is in Norway, the AI team is in Barcelona.

**S00309**

Long as it's not France, you're good.

**S00310**

Not France.

**S00311**

You're fine, you're fine. Yeah.

**S00312**

Let's just have a little moment of the French hate fest.

**S00313–S00314**

Yeah, yeah. \[laughing\] Do you know all of my team is French as well, so they're going to be like, "Harry, fuck you, fuck you."

**S00315–S00317**

That's right. It's going to be Yann LeCun and nobody else, you know, living in France, you know. Like saying, "Frenchie live ash," and they're going to be just, you know, in their little castles.

**S00318–S00319**

The only thing I worry about is putting potential great founders off. And so with this conversation, I have no concerns. \[laughing\]

**S00320**

That's brutal. I didn't know you were going to come out swinging.

**S00321**

Dude, since you last met me, I'm, I'm older and I give a shit less. Um, uh, dude,

**S00322–S00325**

you mentioned that, I'm sorry for like a bit of a tangent, but like lithography, cooling, memory, like, uh, deep sea exploration. Do we need a new generation of investing mind to understand this? And is Anthony Midha right that we've got a load of bankers with spreadsheets trying to navigate this?

**S00326–S00332**

Well, in Europe, you sure do. Oh my God. I mean, that's been the travesty of European venture, torturing entrepreneurs for decades. Um, it's, it's really sad how there is a whole missing layer of deep tech VC in Europe. And Sequoia pulling out and others, I worry about it. So it's going to leave you and a handful of others willing to do this kind of stuff. But to amplify your point, put it this way, I can think of one venture capitalist who understands the space sector, you know, you know, putting myself aside. There's one. And like I, I've met a lot of space companies. Um, and-

**S00333**

Who's, who's the investor?

**S00334–S00350**

Uh, Randy Glein at DFJ Growth. You know, he worked for a satellite company. He-- When you talk to him, he actually understands the companies he invests in. I'll contrast it to, uh, some of the largest, not SpaceX, public space companies. I've spoken to their lead investor, and they didn't know the product that they were investing in. They didn't understand. For example, one of them thought Rocket Lab had and has had a fully reusable rocket for some years now. It's like, that's a pretty basic mistake to invest over 200 million dollars in this company as the lead investor and not know that your, your company doesn't have a fully reusable rocket and, and is trying to get their first one flying. And, and in the net effect, there have been 300 venture funds that have invested in space just in the last five years, and many of them for the first time, and a lot of them into the exact same thing, like a, a Falcon 1 equivalent, the small rocket that SpaceX abandoned because it's not cost-effective. They're building another one. They're doing it in Europe, they're doing it, and they're arguing maybe that there's some sovereign reason why, you know, every place on Earth needs their own rocket company. But other than that excuse, they're trying to build a rocket that when it succeeds at its fullest capacity is not competitive, you know, on price per kilogram to orbit. And so like, why are we doing it?

**S00351–S00354**

This sounds stupid. Do you have to get a space to invest in it? If you look at, say, an Elon, which is the most obvious shot. Like Elon is just, and you may say he wasn't always like this, but I imagine he was. So obviously unbelievably gifted and talented. Who cares if you don't know Zoom payments or the payment infrastructure that he built?

**S00355–S00362**

That's a really, really good question. And let me, let me take a note of humility on that then, which is, you're exactly right, and I don't know how to do it though. So I don't know how to invest in something I don't understand. But if I look outward, I see that there are those who do. And I'll point to Sutter Hill Ventures when I first started. This was like very informative to me, uh, because this was a firm co-founded by Tim Draper's dad. Tim Draper was the founder of my prior firm, DFJ, and his dad, Bill Draper, was a co-founder of Sutter Hill, and then his grandfather also co-founded venture. This is like a huge family. And Sutter Hill is fascinating.

**S00363–S00369**

They were one of the top 10 venture funds when I started. And when I met the people, I realized, because I was interviewing to get a job there, I wanted to work for this firm. Um, not one of the founding partners, so at the time I was interviewing, not one of the people at that firm had ever used a computer. They had not touched the mouse. They had not written an email. Yet all they did was tech investing, and they were great at it. And that really, that sticks with me to this day. I'm like, "Okay, that's not me. I don't want to really actually work there." Uh, because like, I mean,

**S00370–S00386**

you're doing something that I don't understand about people-based investing and looking... You know, so you could imagine, fast forward to today, pretty obvious in retrospect, just invest in everything Elon does. Don't try to understand it. Get in quick and get in as much as you can. That would have been a spectacular, perhaps dominant investment strategy for the last 20 years, probably better than any other strategy. Then the real question is, is Dario like Elon when Anthropic was first starting? Is Sam Altman anything like Elon when OpenAI was first starting? Uh, and so on. And so right now you have all these neo labs where someone says, "You know, it's like that. It's like DeepMind. Let's invest in this brand new company at a multi-billion dollar valuation to start, like 4 billion on average for 30 companies, uh, because it's someone famous," right? Semi-famous, like, like half famous. Like most listeners may or may not have heard of these people, but it's like a, like a David Silver coming out of DeepMind. Have you heard of him? Well, gosh, you know, no problem raising money, right? And so forth. Now, Yann LeCun, you know, largest seed round in Europe ever, um, based on his name. Uh, and it might be a great strategy, I just don't know how to do it. I know how to look for talent in entrepreneurs, but I'm not sure I could look at that alone and say, "I'll pay any price to invest in a certain type of entrepreneur."

**S00387–S00393**

I just don't know enough to say, prior to the prove- proven success and track record, how do I, how do I know? What, what is that attribute we... And you do the same job. It's like, if we knew, we could make that formulaic and ignore the pitch, like, "Don't bother me with those slides. Tell me about yourself. Tell me about your childhood." You know, like, whatever. You know, what motivates you? What, what have you shown as, you know, mental nimbleness and incredible t- risk tolerance, and what are the attributes you'd actually look for? You know?

**S00394**

Steve, have you ever said no to Elon?

**S00395**

\[laughs\] Not on the investment side. Um-

**S00396**

\[laughs\]

**S00397–S00406**

Well, sort of. In follow-on rounds. So we're an early stage fund, right? Each of our funds was 200 million in size. And so we can't really write meaningful checks when it's the third, fourth, fifth round. And so we will sometimes form SPVs when we can and let our LPs, you know, load up the boat, let's say on SpaceX or xAI, which we've done, and a few other companies. But let me phrase it this way. We've invested in everything that he and his cousins have done this century. So everything from Everdream, the Wright brothers did, I was on their board, their first investor. SolarCity, DFJ was their first investor and largest shareholder. That was the cousins. You know, Elon was involved. He, he had the idea for SolarCity. Um, and then of course, everything that he started, you know, this century.

**S00407–S00411**

Can I ask you again, I am going to come back to where we were on the technology side, but dude, why is your fund still 200 million and say, no offense, like you could fund this with your PayPal account. Like, why \[laughs\] are you not raising multi-billion dollar funds moving with these entrepreneurs, Elon namely, across stage? Why so small funds still?

**S00412–S00428**

Yeah. It's a great question. And when we founded Future Ve- we're called Future Ventures now, and this was in, uh, late, well, December 2018, January 2019 that we first started. There were just two of us, Mariana, my co-founder, and I. We left DFJ. We both worked there together. I hired her there. We really enjoyed working with each other more than anyone else I've ever worked with. And so we started this firm, just the two of us. So it started with team size. There's just two of us. So two of us cannot be doing early stage venture capital and have a billion-dollar fund, right? That just, it's not compatible. So instead we said, "We want to keep the team small," and that we actually think smaller teams are more effective than larger teams. And as an aside, like five to seven is the max you should ever have in a creative endeavor, be it a venture fund, a board of directors, a development team. There's actually some research on this. I can come back to that. So team size we knew was the upper bound. We really enjoyed two, maybe three people at most. When I started DFJ, there were just three of us. When we started Future Ventures, two of us was amazing. You don't have to schedule anything with two people. It's a dyad. Let's talk. No Monday partners meetings. We just have multiple meetings throughout the day as needed to move quickly and be more nimble. Okay. So team size. Then we discovered after being

**S00429–S00435**

in business for a few years that 200 million is a really magical size also, because it's a relatively underserved niche in the market. There's a ton of 50 million and below seed funds, tons of them, right? They're just like flies everywhere. They come and go, you don't even know they're coming and going. And then anyone with a modicum of success, you could say, like ourselves, gets greedy, short-term greedy, and raises billion-dollar funds, because you make the management fee every year regardless of performance. If you have a billion dollars, you're going to make a lot of money.

**S00436–S00452**

You're just going to have a big salary, and that's tempting. But we wouldn't be doing early stage, or we'd have to get a bigger team. We don't want to do either. We want to stay early stage, and we want to not have a big team. But then we also complete poverty. Back to your earlier question of when do you say no? We don't want to invest in overpriced rounds. So we, we invest in a company, we love it, it's at some reasonable price per share, it's a reasonable valuation, we might make a multiple, and then someone else is like, "Oh, this is a 10 billion dollar company." 10 billion? Like, are you kidding me? In what world historically would a, let's say, non-AI company, just as an example, go from like seed round to 10 billion valuation? That's like, how is that going to work? And so we'd like to politely say, "Ooh, we, we have a small fund. We, we can't write a check there." You know, that's hard for Andreessen, Sequoia, Coastal Ventures, really great firms. I love these firms. But everyone knows they have billions of dollars, and why are they not investing in this round? Ooh, maybe they know something we don't know. So there's huge signaling value when they roll back from these overpriced large rounds. And so on a dollar-weighted basis, most of their money goes in these late rounds at high prices. And we instead are trying to stick to finding the next great company at the early stage.

**S00453–S00455**

You have every right to say, "Harry, please do not be so rude. I, I'm one of the largest and biggest investors in SpaceX," which would be a very apt answer. But I don't think you're being ambitious enough on the fund size.

**S00456**

Mm-hmm.

**S00457–S00458**

Like, you could have a billion-dollar fund for everyone listening. That's 800 million investable.

**S00459**

Easily.

**S00460–S00462**

That's 400, 400 million each. Dude, that's 10 $40 million checks in spaces that are very capital intensive. That's, that's two to three a year. That's very logical to do that.

**S00463**

Yeah.

**S00464**

Why, why am I wrong?

**S00465–S00467**

So it has to do with what motivates you. So if the goal is short-term greedy, no question. If the goal is to be long-term greedy, maybe also. That's by the way what Goldman Sachs teaches their bankers, be long-term greedy.

**S00468**

Yeah.

**S00469–S00476**

Okay. And the, the short-term argument is quickly just one of, you know, as we, as I mentioned, asset collecting. You know, like the more assets you have under management, the more management fee you make, and your salary is big. But like the flip of your argument is, I don't need a big salary. That's not why I'm doing this. I have pledged everything to charity beyond a very small fixed amount for my kids. So it's like, it's not even for me or my descendants that I'm working. It's for learning. I love learning about the cutting edge of new technologies and where they're taking us. And frankly, something that's five to seven years down the line is just less exciting.

**S00477–S00491**

It's like, obviously. Like, it's a, I believe it's a totally different type of investing to pick winners in a race where there's already four or five racers that you could point at and be like, "Well, they're all in the race together," right? And you try to pick out who executes best, who's got a slight advantage in their business model. You'd actually probably have to start running some spreadsheets and be like a banker to figure out what you're going to invest in. Um- Or you just take wild swashbuckling risks by p- writing large checks in companies that don't need them. So the Masayoshi Son approach out of SoftBank. They just say, "Let's take a business that really should raise 10 million, and let's give them 100." I mean, like, literally that's their business model. And in many cases, end up ruining the business they invest in, and in some cases ruin the entire sector. As a thought experiment, imagine you were a fiscally responsible WeWork competitor. Man, life has been tough for you. And they, they exist, by the way. Someone who had the exact same business model but managed to grow the business from internal cash flows instead of a big check from Masayoshi Son. The entire sector got destroyed, right? Same for vertical farming where SoftBank

**S00492–S00504**

invested. Same for a whole bunch of sec- uh, there's this Katerra company, a bunch of, you know, new approaches to construction, where literally I have the point of view that if SoftBank invests, whoa, that sector just got fucked. Like, you better look to move somewhere else, because they're just going to ruin not just the company they invested in, but the entire sector. Now, I don't want to be like that. That's not fun. Um, you know, manage-- Again, I don't think raising billions of dollars and investing with two people is really a strategy that works, unless they radically change what we do, and we're like almost the public investors, like picking stocks, but they're in the private sector of like secondaries. I mean, why not buy secondaries, you know, and load up the boat on, on names that you like? Like, none of that is the venture capital I love. So yes, I'm sticking to a boutique, uh, niche, not scalable, which is what inherently what I'm saying, not scalable business model, where I'll personally be learning, but I'll never be building an empire.

**S00505–S00506**

Okay. I mean, hear you. We're, we're different, so I love humanity for different people.

**S00507**

Empire building out of the UK, man. Like-

**S00508**

Dude, dude, you're fucking-

**S00509**

I want castles and moats. I want a big fucking moat, and I want a catapult.

**S00510–S00511**

If I were-- Dude, if I was your kids, I would be like, "Dad, give me the money." \[laughs\]

**S00512–S00513**

That's a British approach. There's been many years of landed gentry and noblemen and lords where that was kind of the norm, and like-

**S00514**

I know, and we're assholes.

**S00515**

Giving away your money was discouraged.

**S00516–S00517**

Yeah, yeah, yeah. And we sit in 5 Hartford Street, and we're douches. Yes, absolutely. That is what happens.

**S00518–S00531**

It is very-- You know, so when I was-- I was very fortunate in the '90s to start venture in a boom of the dot-com boom, right? Like, couldn't have imagined a better time to start. But most importantly, my classmates, people that, you know, were early employees at Yahoo or founders of Yahoo and eBay and others, the ones who made a ridiculous amount of money in a matter of months, not years, generally didn't ascribe their success to their hard work and brilliance, right? It's kind of hard to make that argument. Instead, they kind of realized they got lucky to a large extent. And yes, made a-- took a risk, yes, of course. But they don't come out saying, "I better hoard that. I better keep that for the next generation so my kids don't have to do the same thing I had to do. I didn't have to, like, monopolize an, you know, an extraction industry for 30 years and do some dodgy business stuff to get where I am." You know, those kind of people want to hoard their money. These people give it away. And that's, I think, essential to the social fabric of humanity not coming undone, right? This idea that that's the only counter to an ever-accelerating wage board gap.

**S00532**

When we look at the landscape today, it's crazier than it's ever been.

**S00533**

Mm-hmm.

**S00534–S00535**

I struggle to know what to make of it, whether to play the game on the field, whether to not. I struggle to know whether this will all end in tears, and it's another 2020-

**S00536**

As an investor, you mean?

**S00537**

Yeah. Can you just help me understand with the wisdom of three decades now-

**S00538**

Yeah.

**S00539**

How does this play out?

**S00540**

Well, let me ask, are you focused on enterprise software? \[laughs\]

**S00541**

No, I'm focused on finding incredible entrepreneurs-

**S00542**

Okay.

**S00543**

And super flexible as to how I do that.

**S00544–S00560**

Good answer, because I could have asked different questions. I could have asked about clean tech a few years back, or I could have asked about-- There have been waves of enterprise software. I could have talked about semiconductor investing when I first started, because there was domain experts in chips. And then there was a decade or two where that was not a good investment sector. So the first answer, I think, is to be nimble and not be sector focused. And there's-- This was a long, long wave lesson. When I say long wave, meaning another way I could reframe your question to make it interesting for some old dude like me to answer is, okay, what lessons did you learn over decades versus quarters? You know, like quarter to quarter, maybe we're learning the same lesson. And in this current era of unprecedented growth, maybe there are new lessons that need to be learned, but, you know, harking back to history. But what are some of these long lessons? Some of the long lessons so far have been, you know, the joy of team size, uh, the, uh, the brilliance in the long run of not having a sector focus. So let me-- That's, that's where I want to speak to. Um, things change. If we believe our own pudding, believe in, believe whatever we're selling, uh, whatever is happening, there's going to be never-ending acceleration in the pace of change, right? Moore's Law keeps accelerating in the sense of it being

**S00561–S00568**

on an exponential curve for 130 years, the way I like to look at it. Uh, it'll always feel like future shock, even if you've been the one at the cutting edge of that change. Like, it'll just keep feeling like things are changing. So what are things you can do? Well, don't lock into one sector, because it might just become obsolete. Enterprise software as we knew it, all the skills people had on LTV over CAC ratios and all the crap that they like thought, "Okay, I have an analytical tool to analyze these businesses and then make decisions," that might all go out the window in an AI future. Like, like, you, your whole portfolio might go to bust. Um, that's a systemic risk.

**S00569–S00579**

So what I, what I discovered by accident around 1999, 2000, um, exiting dot-com investing, but not because I saw a crash coming. I promise you, I did not see a crash coming. I thought it was just going to keep going. You know, Amazon would get bigger, eBay would get bigger, you know, Google would get bigger. Okay. But it was boring. It was all so terribly boring. Every business plan I was seeing was a variant on some other business plan I'd already seen. And like, okay, who's changing the world here? What, like, who cares if this one... And I remember gazelle.com was the thing that cracked the nut for me, was like a website to just sell pantyhose on the internet, and it got venture backing. Yeah, gazelle.com got venture backing, and it was the fourth I had seen. I had seen four business plans to just sell bus- to sell pantyhose. First, I don't like the idea of more pantyhose on the planet.

**S00580–S00590**

Second, what are we getting... Like, really? This is a venture sector? So I switched to nanotech. Not a great sector, some learnings from doing that, but it's about as different as you can get from dot-com and enterprise software. I'm like, how about just deep tech? And then that morphed into clean tech and got to where I am today, synthetic biology, yada, yada, yada. Okay, deep tech today. But the algorithm I was using, the simple rule was to try to invest in things that are unlike anything I've seen before, yet adjacent to where I've been. So I tried to leverage both my education, that PhD I referenced, the chip design I did at Hewlett-Packard. I had some tech background, so unlike Sutter Hill, I'm like, "How do I leverage my tech uniqueness, things I've done that maybe no other venture for capitalists had done at the time, to invest in new things?" That's why I was one of the first investors in AI, right?

**S00591–S00608**

And, and chips specifically for AI in 2012 to '14 era when most venture firms didn't have AI as an investment thesis at all. It was not on any website for a venture fund. Um, I shouldn't say any, any that I was aware of. Uh, none of the majors. And, and so that rule though, I'm coming, come back to sector selection in a, in a moment. Why does this all relate? Is I started doing that, and that naturally had me exiting a sector before it crashed. So that's why I left the internet, was because they were all looking the same. I'm looking for novelty. So that novelty-seeking algorithm has me continually moving on to new sectors, expanding the frontiers of what I'm learning, and where I'm looking for new investments without resorting to the comfort of, "Oh, I'll just do chip investing. I'll just do AI right now because AI is hot," right? It would seem like that would be the obvious strategy. There was a time not too long ago when there were some venture capitalists saying, "I'll do nothing but crypto because crypto is hot, and like there's lots of crypto. I'll just do crypto." Where are they today? Ah, that's a rough spot to have that as your calling card, your brand. All that anyone ever thinks of you is a crypto person. Well, good luck with that, right? So that was the mid-level learning. Now here's the-- I'm saving the best for last, the long-term learning. I love it. I can do venture capital for 31 years and not get bored. Because if I was a crypto-only investor, how long is

**S00609–S00616**

that going to last before you're like, "Fuck, I'm just going to retire. This is boring as hell." The world doesn't need another crypto company. Or if you're investing in things that aren't helping people, like you invest in gambling or, or prediction markets, dare I say, or, uh, you know, social media or, uh, or, or, you know, vaping tools. I mean, like, yes, you can make money in vaping, in gambling, in exploiting human frailties, but you won't feel good about yourself. And so, you know, there's something about perpetual lifelong learning, making the world a better place, and doing so at the frontier of technology. As a geek, that's what I love.

**S00617–S00621**

I love that, and I love the fact that 31 years in, you love it more than ever. You mentioned the background in chip design there and investing early 2012, 2013, 2014. We have, you know, obviously the mother lode of NVIDIA, like faltering more than ever before. Steve, in five years' time, is NVIDIA stronger or is it weaker than it is today?

**S00622–S00628**

There was a time around '95, I think it was, '96 roughly, where PalmPilot, Palm was worth more than NVIDIA plus Apple combined. Now, that would have been one where I'd have told you, "Man, you know, Research in Motion, Palm, and then every consumer hardware company of the last 40 years, I would say sell, sell, sell at your first opportunity." Every single one of them, because I think it's the worst investment sector venture has ever dabbled in, and there's thousands of consumer hardware, thousands of consumer hardware companies that are venture-backed, but that's an aside. Um,

**S00629–S00645**

you asked about NVIDIA. So I think here's the challenge. I think the future is clearly moving to different architectures. So when I look at this 130-year version of Moore's Law, I see the transitions that occurred from mechanical to relay to discrete transistors to semiconductors or integrated circuits as we know it. Then within that, from the CPU, like Intel, to the GPU, like NVIDIA, to custom chips that do the AI better than any other, and, you know, Grok getting acquired. So there's a great example. NVIDIA didn't indigenously develop that product, but they acquired one and paid ridiculous amount of money for it, but they've got a ridiculous amount of money in, in the currency of their stock, right? Will they just acquire the next generation, which I think is going to be analog? And, and like that could change everything. Like if they're as smart as, and generally you should bet that they are, um, and you know, that any comp-- that there's basically one of the-- I learned from, I think it was Bill Joy at Sun, assume there's more smart people outside your company than inside. What's your strategy? Don't assume you're the smartest. Don't assume I'm just going to outwit these guys. So we can come back to how that applies to venture if you want. But for NVIDIA, they may be smart. They may acquire the things that would otherwise disrupt them. They may lock up proprietary-- like think about ASML upstream. Like there's

**S00646–S00653**

all kinds of ways they can compete and make it hard for a new entrant, and they do, throughout the entire ecosystem of, you know, chemicals that are used in photoresist. You know, there's a whole bunch of stuff where like, you know, they can just make it hard for new entrants, right? Every, every mature business does this. So as the king of the hill, I can't point my finger at exactly what they'll do, regulatory capture, shenanigans in Washington, new regulations on who knows what, you know, Chinese export rules that makes it hard for China to build these chips in competition, right? Because like you might say, where would the competition come from?

**S00654–S00670**

Um, like, like for example, when I was doing due diligence on, I won't say which company, but a, a new chip company we did not invest in but came really close. I spoke to all their customer references they provided, and every one of their customer references said, "We would not buy product from this chip company," which I thought was kind of unusual. These are the names they gave me. Um, because in one case, for example, uh, we're, you know, NeoCloud, and if we bought or even sampled those chips, I'm pretty sure we wouldn't get an allocation of the latest NVIDIA chips. You know, it's not written, hasn't even been explicitly told to us, but we wouldn't take a chance on a new chip because, oof, you know, we might not get the chips we desperately need from NVIDIA. They might look badly on someone who's not loyal, if you will, and is beating the drum. It's like, holy fuck. You know, Oracle did take that chance and made some bets on these kinds of new companies. Um, we'll see if they get the allocation. We'll see if it plays out. But that's like one of many ways that a mature company can be said, "I just don't want to get involved with." Like, I want to look at the next thing. Like, how do we make, you know, for example, an analog chip that you can stack vertically in three dimensions that consumes as little power as the brain does in terms of tens of watts, not, you know, megawatts, you know, for a data

**S00671–S00673**

center, and, and radically changes the compute substrate. And yes, maybe NVIDIA ends up buying it, but it's just more fun to try to push that ball forward than to decide, am I or am I not going to invest in NVIDIA?

**S00674–S00676**

If we look at that then and project forward, we've seen people like Etched, we've seen Fractal, we have the already public Cerebras. Do we see the specialization of chips in the way that venture funding and the public Cerebras would suggest?

**S00677–S00693**

Oh, yeah. There's been a whole handful. So since 2014, Nervana, which I was on the board of and was acquired by Intel, um, we saw in about the year or two afterwards, so around 2016 onward, scores of companies that had the same idea. And theirs was a simple idea. It's like, oh, a custom chip to do neural nets. And it turns out they all had the same fundamental mathematical operation at their core, which is called matrix multiply and add, or MATMUL. You basically have a matrix, meaning a two-by-two grid of numbers in memory, and you need to multiply them all together and add up the results. So multiply and add, multiply and add. How hard is that, right? And some people had little insights algorithmically, like, oh, does it have to be a 32-bit floating point number? Could it be an 8-bit integer? Could it go as far as a single bit, like XOR company Applebot? You know, there's a spectrum of, you know, what is the numerical representation internal to the chip? Fine. But they all had the following ideas. Okay, what are we going to do? A lot of memory on chip. That's important. Let's have distributed memory, not like go to one big memory chip, but have it all around. We have, you know, matrix multiply and add and memory everywhere, and then a lot of interconnect, because just like the brain, it's memory and interconnect limited. So let's borrow from the datacom industry and have a switch fabric on chip.

**S00694–S00700**

So we have local memory, distributed memory, a lot of the same compute, which does 99% of all AI, and boom. And they all had the same idea. They all-- And so, like, Cerebras was like one that went off on a slightly different tangent to just say, "Let's make the biggest motherfucking chip anyone's ever..." Excuse my French. Speaking of the French again, uh, let's make it wafer scale, which has provably been a bad idea in the past, but they had some ideas of let's-- maybe we can make that work, right? But that's a small idea. All these are small ideas. What Grok did, small idea.

**S00701–S00706**

There have been some more recent ones that come to mind where, like, they're really trying to radically solve the memory bottleneck or the interconnect bottleneck. But frankly, to do a radical change to say like, okay, how do you get 100X? How do you get 1,000X improvement? I think you have to do something pretty radical, like go to analog computing, or just as a teaser, you can do a matrix multiply and add, an 8-bit precision, so 8 bits of resolution, in a single transistor.

**S00707–S00709**

So what happens to all the chip companies like the ones I mentioned who are just raising at insane prices with no product in a lot of cases? And, and it just feels like we're getting away from ourselves. What happens in that case?

**S00710**

A lot of pain and suffering. \[laughs\]

**S00711**

Is it?

**S00712–S00720**

I mean, so they're going to have, you're going to have this, um, as we've already seen, I think the pattern will continue to play out of feast and famine. Somebody gets lucky, who knows how. You know, like you look at some of these acquisitions, you know, like Scale AI or maybe even Grok by NVIDIA and be like, how did that company persuade the acquirer to pay the amount they paid? You know, like a lot. And I don't know, actually don't know how they did that in those particular instances, but you'll see that. You're like, "Oh, God." And but then everyone else who's left, you know, and then the music stops and it's the game duck, duck, goose. You go around and like all of a sudden you have nowhere to sit down, or musical chairs, I think it's called.

**S00721**

Uh-

**S00722–S00724**

D-does every company not just build their own? You see Anthropic building their own. You see Halpio from OpenAI. Amazon, Google obviously TPUs. Deep-DeepSeek in China building their own.

**S00725**

Yep. Tesla as well. Yep.

**S00726**

Tesla as well.

**S00727**

Yep.

**S00728**

Does everyone just build their own?

**S00729–S00745**

The large companies will, because that's what I'm saying. It's kind of a commodity idea. Now, there used to be, and reasonably so, a barrier, uh, around capital intensity. You know, if you were delusional, you might think you get to market with 30 million of capital. That was when I first invested in Nervana. I was delusional. Uh, you then learn it takes closer to 100 million. Uh, I've been delusional many times, by the way, Tesla included, like thinking it would cost an order of magnitude less to get to market than it did. Um, and I probably wouldn't have invested if I had perfect information about how much it actually costs to build an automotive company. Um, but thank God I did not know that. Um, anyway, uh, uh, so, so, you know, it used to be that 100 million dollars didn't come easily, right? Especially that most venture capitalists don't understand the sector. So how do you persuade someone before AI has had a boom to invest 100 million dollars into something where you won't know if you have a hit product till you've invested? That's the worst, right? When you have, you know, latent confirmation of whether this is a good idea. Uh, sorry, late, late binding. This is why video games are a crappy business. You don't know till you've built the game whether it's any good. Um, historically, always been a crappy business. It was very hard in the early 2000s and in the late 90s to raise a semiconductor

**S00746–S00763**

company capital, because like as an early stage investor, I was gung-ho. I did invest in a handful. Couldn't get that series C, you know, couldn't get the growth round because they aren't yet sca-- they don't yet have revenue, and none of the banker type later stage investors were technical enough to even think, "AI? What are you talking about?" Like, no. \[laughs\] I mean, yeah, it was pretty sad. So, um, I historically avoided capital intensive businesses because I didn't think any late stage investors would invest in the kind of stuff that I saw potential in. And thank God Tesla and SpaceX broke through. And by the way, let me, let me give you a little, little checkbox that you might find interesting. SpaceX, kind of obvious in retrospect, maybe. I'm not so sure. 2008, 2009 when Founders Fund and, and DFJ first invested and, and I joined the board, there were not many space investments. Even through success of Falcon 1 and Falcon 9, it wasn't until 2015 that a corporate investor, Google, invested 900 million dollars, and then a weird banker-like Fidelity put in 100 million. So the billion-dollar round that SpaceX raised in 2015 was, you know, far and away the biggest. The next biggest was that same year Planet Labs, I was on the board of Planet Labs at the time, raising 100 million. No one had ever seen that in space before. In fact, that pair of funding exceeded all venture investment in space as a sector throughout all of history combined times two. It was like

**S00764–S00774**

nothing then, and then every year, billions of dollars in space. Back to my earlier comment about like 300 new venture capitalists. Like the gates opened, right? But strangely, it took, I think, that late-stage investment, Fidelity and Google, to be like, for the earlier stage investors to say, "Shit." The whole stack of investors, all the way to public markets, with Fidelity representing the public market investor, thinks space is a sector? Okay, great. Let's pile into something. Uh, rockets. We'll build a rocket too. And 200 rocket companies were started, none of which I would choose to invest in with perfect hindsight, by the way. This is back to that, like, the consumer electronics point that I was making. I would not choose to invest in any of them with perfect hindsight, to say, "I'd like the series A round of that one." There's not one. It's kind of crazy.

**S00775–S00777**

Did you ever doubt SpaceX? You can say it now. And I, I don't mean doubt Elon, but like, there's a time when you're like, "I just don't know if he can raise it." You could believe in him, but like, I don't know.

**S00778–S00795**

No. No, I've, I've had doubts on some of the future, um, audacious claims that Elon's made, but not SpaceX. Um, diff- different company. Um, so it's not as if I'm completely blind to critical thinking. Um, but there hasn't been, and I'm thinking back to make sure I'm honest with myself, like, "Oh, shit, we're fucked," or, "This, this won't work." So what have been some of the big, boldish... Rocket reusability, huge one. No one else thought it would work, right? Absolutely believed it would work. Uh, in fact, we had data that it was working beautifully before anyone else believed it, because when you're bringing the rocket back over the ocean and it blows up over and over again, you have good telemetry on exactly how precise was your control algorithm. You know, you're gimbling the motor, you're coming in. No one knows this from the outside world, but it was working beautifully before they actually provably landed it on land and on a boat, and you're like, "Oh, shit, it worked. There it is." You know, the proof's in the pudding. Or like this, this most recent Starship catch that had everyone super excited. "Oh my God, they caught the upper stage." Yes, but no one believed them last time when they said, "Had there been a tower out there in the ocean, we would have caught it last time too. We just brought it in over the ocean and measured the results, and we were to the centimeter precision we needed to get this working." Okay. Um, Starlink was not

**S00796–S00807**

a founding idea when we first invested. That came later. I was deeply involved with its genesis. Uh, almost invested in a startup company that was going to be us at DFJ and SpaceX investing in this concept of Starlink as a standalone business outside of SpaceX, and that morphed into being an internal project instead. Believed in it? Absolutely. And then that's like, that's another whole leap of faith. People might be like, "What? You know, internet from space?" You know, just like the orbital data centers today. There's another, there's the most recent example. Every single time Elon does something amazing, most incumbents say it can't be done. Oh, by the way, same thing at Tesla. No one's going to want an electric car. Full autonomy with cameras only is never going to work. Never going to work, you know, is what all the other companies are screaming. And lo and behold, even after it's working, they still say it's never going to work. It's kind of crazy. \[laughs\]

**S00808–S00809**

How would you respond to the statement that Elon is right on prediction but wrong on timeline?

**S00810–S00826**

He can be off on timeline, but that is a small error compared to being wrong on the bet. So, a much bigger mistake is to think something's not possible and completely lose your business because of it. So think of SpaceX's competitors in the US and Europe who don't have a product, like United Airlines does not even have a product in their pipeline to be relevant. That's a bad place to be. Can you imagine, like, imagine a software analogy. Imagine Oracle faces some new cloud upstart, like salesforce.com, and says, "Oh, shit, cloud computing? Ah, we really don't think that'll work, and if it does work, we're going to have to go out of business, and the government's going to have to give us billions of dollars, or we just go out of business, because cloud computing, never going to work." But if it did, I mean, that's, that's like, wow. Same with the automotive sector, with EVs and autonomy. Like, wow, we're just going to go out of business. We're going to shut down manufacturing in Germany as Mercedes. You know, it's just sad. Okay. So, um, there's some reasons for this, but I think, um, Elon on timing is... It's difficult to predict when you're the first to do something, exactly when everything will line up. Um, being in the same, you know, within a year or two is incredible for something that's going to be history-defining, where like literally history books will be written about these accomplishments, and

**S00827–S00837**

you're off by a year or two. How irrelevant is that compared to, is it possible or not possible? And, and relatedly, is it the inevitable future where if it's possible, that's the way everyone has to go? So, for example, all vehicles will be electric. All vehicles will be fully autonomous. There is zero chance, in my opinion, that's not a true statement. Now, how long? I can't tell you is it 10 years or 100 years. 100 would be crazy, but like, think out 100 years. How would you possibly have enou- like humans driving vehicles at high speed? No, you won't. That won't be allowed on roads. And that's to catching that inevitable future, chaining back to the present, saying, "To make that future happen, we have to solve problem X, Y, and Z. Let's put all our energy into that," like reusable rockets. Like, launch will never be affordable if you throw the rocket away after each launch. It's kind of obvious now.

**S00838–S00839**

And if it's possible to get a fully reusable rocket, it dominates all other strategies and makes them all obsolete.

**S00840**

Should we play, should we play a game?

**S00841**

Okay.

**S00842**

Which is data, data centers in space.

**S00843**

Let's, that's a great game.

**S00844**

Bull, bull case, bull case, bad case. This is the investment committee for this project.

**S00845**

Okay.

**S00846–S00847**

The bull case, I like optimism. Hit me with the bull case. What could this be if it works?

**S00848–S00864**

Well, um, it's hard to get more bullish than Elon, um, on this particular point, where it becomes cost dominant, you know, by 2030-ish or so, meaning it's just better to do this on the margin than anywhere on Earth, which is a huge leap within that timeframe. Is he wrong by a year or two? Maybe it's 2032. But if that's the ultimate end point where because of water usage, permitting, the fact that the upsides of space, by the way, 24/7 sun, you don't need storage, you don't need seasonal, uh, adjustments. On Earth, you believe solar and storage is the ultimate solution everywhere, but the storage is the cost conundrum right now. That suddenly scales to, you're talking about terawatts per year being deployed on a scale that you can't imagine here. You don't have- The regulatory problems, you don't have the same taxation regime, uh, in terms of local. I mean, it's not local. It's, you know, there's back to NIM- there's no NIMBY in space. Um, it really is a g- a glorious architecture. That's just the first step to then, you know, a rail gun on the moon where you use the abundant silica, alumina, and materials that make solar cells. There's like lots of it on the moon, by the way. There's not much carbon in terms of living on the moon, uh, in terms of making humans. How do you make a million humans with the carbon that's there? It's measured in parts per million. Nevertheless, lots of stuff for making

**S00865–S00874**

solar cells. So robotically built solar panels that you launch in a rail gun. The rail gun doesn't have to aim because it's physically, uh, tidally locked, the moon and Earth, such that you just launch into low Earth orbit, which by the way is 25 times cheaper than taking it from the Earth's surface. So imagine you have a solar panel and you want to get it into low Earth orbit around Earth, close to Earth. You can launch from Earth or you can launch from the moon. 25 times cheaper to launch it from the moon. Yeah, because of gravity and, and the atmosphere. So you start building massive data centers. You then expand outward in a sun orbital plane. This is the, you know, the beginnings of what could be a Dyson sphere, and you have a computronium sphere around the sun. Could be a ring to start. And it's, it so dominates.

**S00875–S00884**

It's kind of like, like Elon keeps pointing out in a way that I think is lost maybe on some listeners, that Jupiter is, you know, the vast majority of matter in our solar system, and the sun just, you know, dominates everything by some enormous percentage. Gosh, how little we are on Earth. You know, even if we used all of Earth's surface for computing, it would be something like a fraction of what we could do out in space. And people are like, "Uh, I don't get it." You know, like, like that, that breaks my brain. Um, but that's the big idea, is that it's-- you're not held back by terrestrial constraints on energy, which you asked about, on regulatory capture, which we spoke about. You know, no France in space. \[laughs\] I don't know why I think that's so funny.

**S00885**

I, I, I, I think this show-

**S00886**

No France in space.

**S00887**

This show is going to get banned.

**S00888**

It's literal and figurative both. It's like both literally and figuratively.

**S00889–S00890**

You, you know when content pieces get banned in countries, like they're offensive to the country? This show is going to get like a national ban from-

**S00891**

Yeah. Exactly.

**S00892**

Uh, from Macron. All right, don't worry, he won't be there long. He'll be fine.

**S00893–S00894**

And that's going to be your point of pride. You're going to get more viewership everywhere else in Europe, you know.

**S00895**

Fine. No one cares. \[laughs\]

**S00896–S00898**

Yeah. I mean, for those who don't know, you're based in Europe, so I'd say it's especially cheeky for you to say things like there aren't any, you know, entrepreneurs worth their salt in France, because like in theory, that's your playground for investment

**S00899**

potential.

**S00900–S00902**

Okay, so we've got the bull case there. Love that. It is quite mind-expanding. Like you, you actually have to kind of step back and go, "Whoa." Um, what's the bear case? Like, why wouldn't this work?

**S00903–S00910**

So there could be things like it doesn't work as imagined, and then there could be things like the assumption that it's economically better doesn't happen, and that could be competitive activities on Earth. So imagine abundant nuclear fusion, um, becomes available on a much more rapid timeframe than currently estimated. And we have two investments in fusion, so, you know, we're definitely playing that angle as well, as well as subcritical fission. We, you know, anything that doesn't involve the NRC as a regulatory body, because that is the kiss of death for on innovation and entrepreneurship, kind of like being in France. Um, same for FAA, by the way.

**S00911–S00927**

Anything-- we don't invest anything that flies. If it flies, drone, human, anything, we won't invest because the FAA is involved, and then it's just like, "Oh, God, seven years of hell." Okay, but back to our topic. So imagine something unlocks abundant energy on Earth. There might be a period of time, I don't know how long, where that just becomes easier. It's kind of a weird hedge of sorts in SpaceX's case to say, what if the tide actually goes the other way on domestic data centers, and everyone starts bidding for them in their local community and begging for them to come to town because the data becomes known that, hmm, Memphis, Memphis made higher tax, you know, receipts than ever in their history. Oh, other communities based on, you know, new contracts on power, local power gen, bring your own power and such, you know, put a fusion plant next to a data center and actually increase energy supply in the region and lower energy prices for consumers, and everything is better. And like, imagine that becomes known. Then you might say the NIMBYism flips to incentives, which you normally would expect to see in industrial development to say, "Hey, build your data centers here." I mean, I noticed that the president of South Africa came just two weeks ago throughout Silicon Valley to beg people to build data centers in South Africa. Hmm. Could be the beginning of a trend where that... And then maybe

**S00928–S00938**

you have a period of time. Imagine it was subsidized. Imagine someone wakes up, like France, and says, "Fuck, we have nuclear reactors. Let's just put data center next to every one of them and build like twice as many nuclear reactors because like Germany's not doing it, and then we're going to make this a point of differentiation." If they woke up one day and decided to become builders, that could create an interesting opportunity. Now, here's the hedge. SpaceX in particular would be like, "Fuck, okay, great. Let's build some more data centers. We know how to do that really well. That's our core competency here on Earth." So, you know, it's like, it's not obvious that that is bad for SpaceX, but it might be bad for the or- the timing of orbital data centers taking over to terawatts like we were talking about. You know, does it wait till you got the rail gun on the moon?

**S00939–S00941**

I was listening to the show, as I mentioned at the very beginning, on my Peloton last night, and you said another thing that struck me. You said, "I'm not sure I put OpenAI in the likely survivor list."

**S00942**

Yeah, okay. \[laughs\]

**S00943**

That was a cheeky... Why?

**S00944–S00961**

The reason I'm hesitating is it's an answer I don't like to say publicly, but it comes back to people, um, as opposed to product. And one of the investment theses that we love, so I'll generalize a bit and then, then I'll try to answer your question, is rather than invest in a given technology, a given patent, a given accomplishment, a thing, we try and invest in a company that appears to have a process advantage. Like, they're more innovative over time. They're moving more quickly. So part of the context also is you look at the slope of Grok's progress versus other models, or certainly Anthropic versus OpenAI, and you say, "Doesn't matter in any given battle where they are." It's like how rapidly they're improving. And this is one of the reasons I thought Google was a sleeper. Like, I put them in my top three list of future companies that matter in superintelligence, um, and maybe not be on everyone's short list of top three. Um, and if I had to knock someone off the list, I was like, okay, this is the context. Like, okay, if someone's off the list, because I think Grok with space, um, Google, we can get into why in a moment, and Anthropic, you know, current belle of the ball on some, by some metrics. Um, what's this OpenAI thing? Why wouldn't they... It's just you- So one would be just like track record of progress. This, you know, being at it for the longest, you would expect them to be the first, and if they're not, is someone else going like this and passing them?

**S00962–S00971**

But then there's also just the character of its leader. And that's where I hesitate and don't like talking shop, but I just wouldn't want to work for such a person. I happen to know a couple of startups, one of whom almost negotiated an acquisition, uh, and one of which did get acquired, um, where I just saw dishonest behavior personally. Like, the audio is recorded. There's no doubt. I can go back and listen to it again. It's like, yep, you just said X and then didn't do it. And, um, really smart people I know leaving OpenAI and walking away from 50 million dollar a year salaries and compensation to go join Anthropic. I'm like, "That's not a good sign." \[laughs\] But you can understand why I hesitate, because like, you know, yes, we, we're, we're shareholders because they acquired one of our companies, but we're not investors.

**S00972–S00974**

And I generally, I've, until just now, have had a rule of thumb never to talk shit, shit about companies I've not invested in. And, and I really don't like it when others do it, and I really don't want to do it myself. And so that's why I'm not-

**S00975**

No, no, no, I, I totally get that.

**S00976**

Yeah.

**S00977–S00978**

And, you know, we're not a traditional house in terms of pressing. But tell me why you hate Sam. Well, no, I'm joking. \[laughs\]

**S00979**

No, no, no. \[laughs\] Let me just say-

**S00980**

Sam.

**S00981**

I know so many people who've had bad experiences on the ethics side.

**S00982–S00984**

I, I, I, I totally get that, and we, we don't need to dig deeper there. But when you mentioned the, the ones that you mentioned, which was Grok, Google, Anthropic, I was also like, "Whoa, Steve, what happened to Zuck? Zuck's compute buying was prescient."

**S00985**

Who?

**S00986**

"Muse is crushing."

**S00987**

Okay.

**S00988**

Why, why are you leaving Zuck and Meta off the list?

**S00989–S01006**

Well, right, because they're even worse. Uh, so in short, no engineer worth their salt would want to go work for Meta. Because, you know, at least with SpaceX, if you're not on the AI team, you're doing really cool shit, and you feel good about what you're doing, and your parents appreciate that you're working for that company. You say, "I'm working for Instagram/Meta. Oh, yeah, on some other AI thing, but I'm working for the company that sadly is the single largest channel for child trafficking on Earth, Instagram." They know it, and they don't fix it. And it's quite simply, they allow adults to slip into direct message channels with young people, and they get recruited to in- internationally. So Marichi, this comp- nonprofit that helps rescue basically sex slaves around the world, without hesitation points to Meta as the single biggest problem they face. That's not a company I'd ever want to work for, and the fact that they're not fixing that is, says a lot. Um, they have a CEO who thought Meta was a thing, the metaverse. Like, what? Who hired, you know, who acquired Scale AI? What? Like, clearly buffoonery at the top in terms of what technology futures are. Instead of saying, "Oh, we're going to make..." Contrast, "Humanity's going to be multi-planetary." Aspirational. Um, "We're going to have data centers in space." Really mind-bending. "We're going to explore the final frontier." Wow, I can get behind that. Like, "We're going to, like, go inward and, like, create this

**S01007–S01014**

dystopian metaverse where we're all, you know, video conferencing with our headsets on." Like, like, and the hardware's clearly not ready for prime time, and like everyone knows the hardware's not ready for that. Like, who wants to work for a company where your boss just renamed it over the VR world? Like, no. So they lose talent like crazy. Google has been poaching back. So folks who have gotten the Meta, a ton of them will come back to Google. And it's, again, would you work for Meta? They're offering you a million dollar salary, and let's say Anthropic's offering you 150,000 a year and some options in both.

**S01015**

Do you know what?

**S01016**

Hmm.

**S01017**

I'm sorry. I'm sorry, Steve. I would be temp-

**S01018**

You would?

**S01019**

I'm not being difficult. It would depend.

**S01020**

No, I'm just trying to-

**S01021–S01023**

It would depend on if it, if it's Elon, of course, like every, every, especially, sorry, it's, but every entrepreneur, just Elon is Elon. Sure. But if it's like Dario, and like I'm speaking some middle manager at Anthropic-

**S01024**

Well, you're making the wrong comparison. Okay, so let's say-

**S01025**

Right.

**S01026**

Let's say SpaceX or Meta, and you're not-

**S01027**

Yeah, sure.

**S01028**

"You're not going to space, you're going to work on AI."

**S01029–S01034**

But outside of like Elon and the cool shit that, you know, SpaceX and, and Grok does, you know, am I that jacked about joining OpenAI's, you know, fintech team or their healthcare team? Maybe their healthcare team because of the impact, but not really. Like Meta and Zuck, maybe. And again, I, I like to have a discussion. You could argue that actually Scale's acquisition was incredibly prescient because he bought a second co-founder in Alex Wang-

**S01035**

Mm-hmm

**S01036–S01037**

... who's now leading Muse incredibly efficiently as like the, the primary AI partner to consumers in America. I think that buy looks very-

**S01038**

He did. That was-

**S01039**

... impressive.

**S01040–S01041**

An argument for why he paid as much as he did. You could argue, uh, is that someone that you would want as your co-founder? I don't know.

**S01042**

\[laughs\] Well, I didn't ask that. \[laughs\]

**S01043**

Yeah.

**S01044**

Fa- yes, I get you. Okay. So this was something-

**S01045–S01048**

Why Google? These non-technical founders sometimes have a really hard time recognizing talent. Like, was Yann LeCun a gem in the company that he shouldn't let go of? Debatable. But these are the kinds of people he surrounded himself with, and then it hasn't worked out.

**S01049–S01050**

Why Google so long? Because a lot of people are like, "Oh, the talent leaves Google. Who wants to work at Google now? They want Anthropic and OpenAI." Why Google long?

**S01051–S01068**

They're executing remarkably well, and that slope, right? So they had a late start, I think, because of the inevitable, uh, dilemma, the innovator's dilemma of sorts, or the incumbent's dilemma, I think would be a better phrase, of a large company who's dominant in a market being never the one who catalyzes a disruption of the core business. What I'm referring to is search. That, you know, the transformer paper comes out of Google. Their biggest wish after it was published is they could just put that genie back in the bottle and forget anyone ever saw it. That was actually their top hope, but obviously an impossible one. And the reason is, they have to make this major transition in their business model from like, we don't use Google, none of us use Google anymore like we used to, right? We get answers, we don't get links. The entire AdSense- Foundational business model of their, uh, for which they are the global leader is now shifting. They didn't want to catalyze that shift any earlier than it had to. And when OpenAI comes out, they had to, right? So they're playing catch-up, but boy, are they playing catch-up, right? Yeah. And they have some amazing talent, and some of that is elements of personality. I mean, smart people hiring other smart people. The DeepMind acquisition, brilliant for them. So unlike Scale AI, I think DeepMind was a brilliant, perhaps one of the best acquisitions ever, and largely perceived to be a high price at the time. But wow, in retrospect.

**S01069–S01070**

Isn't that wild? 400 million at the time with Demis. I mean, and it's like, whoa. I remember that being bought.

**S01071–S01077**

Exactly. So, um, yeah, I look at the pace of, the pace of progress, and they have this interesting flywheel, data flywheel of distribution, which is they're getting a lot of usage by people and feedback, right? So you think about where's OpenAI? Yes, because they were early, they had ChatGPT and people are using it, and that's its own self-fulfilling thing. You know, SpaceX has Twitter and lots of usage of Grok in that context to get data, and also what people are writing. So instead of scraping Reddit, you know, you've got like the global conversation happening on X.

**S01078–S01094**

Um, Meta has no, you know, social media, they don't have much. Um, and, and that data flywheel can be really valuable. As, as an example, I just love this example, it's one of the only clear ones out there, and it's in physical AI, which is due to some lucky/brilliant moves by Tesla, but initially lucky, um, they have, they collect more data on autonomous driving every week than Waymo has in its entire history. Yes, dramatically. How many miles of data? And the, and the brilliant predecessor move was maybe a byproduct of Elon being early in his predictions of when fully autonomous driving would happen, that all of the Teslas have had the cameras for many years now that you need for autonomous driving, and they're all collecting data, whether or not they're autonomous driving cars, whether or not the customer bought it. And he kept saying, "It's coming, it's coming, it's coming." And so that was one, equipping all the cars. Two, not going down the radar and LiDAR path, which means it was not crazy expensive to have. It's just cameras. And so that's really cheap to put on all the cars, and all those cars are collecting data. So I remember an example of like, there was a time when, uh, a bicycle on a bike rack on the back of an RV suddenly freaked out the system and it slammed the brakes because like out of nowhere there's a bike clearly horizontally right in front of me, \[laughs\] but it's on the back of

**S01095–S01096**

an RV. So then they're like, "Okay, let's get, you know, thousands of hours of bikes on the backs of vehicles and make sure we don't make that mistake again." Boom, done,

**S01097**

right?

**S01098–S01099**

Steve, which is more true, Tesla is dramatically undervalued or Waymo is dramatically overvalued, given what you just said?

**S01100–S01116**

Well, I, I, I can't speak to Tesla, even though I know which way I'd answer the question. I'll answer the other, and you can guess what I'd say about Tesla, because I can't speak about a public company. Um, but Waymo, I think, is perhaps a bit overvalued in that they're going to at some point realize that that whole sensor stack is an albatross. And it's a, it's a enormous bet, by the way, once again, where it's Tesla versus everyone else, the cameras alone are sufficient. And Elon's leap of faith was a one-eyed human can drive a car. And the one eye is kind of interesting because you don't actually need stereo vision. You need integration over time. So they actually do video analysis, not still image analysis. So a one-eyed human tells depth perception by movement. So does, so can the car. Okay, let's have a lot of monoculars. And so the human looks in mirrors. We'll simpler to, instead of a pivoting eye, we'll just put eyes pointing in all directions. Boom. Okay. So we're now superhuman already in driving off a simple stack like that. None of the radar, none of the LiDAR. You look at those Waymos, you're like, "That's a lot of cost per vehicle." And it's custom versus just your fleet. If any customer, you know, with the hardware 4 stack wants to suddenly have a cyber taxi experience and offer their vehicle for monetization, they can turn that on in the future. It's like, it's not expensive. It's built into

**S01117–S01118**

low-cost cars. Yeah. So, so that's why I think Waymo's, you know... Dare I say, I sometimes feel like that movie Sixth Sense. I can see dead companies.

**S01119**

Yeah. \[laughs\]

**S01120–S01122**

And they don't still know they're dead yet. Yeah. Yeah. So the United Launch Alliance in America, you know, the, you know, most automotive companies in Europe. Oof, I know. The, the automotive sector in Europe is-

**S01123–S01124**

Come on, Steve. I don't want to lose the German market too, okay? We killed France. We can't kill the German market. We'll have no one in Europe listen. \[laughs\]

**S01125–S01133**

It is, the, the, the reaction, by the way, when it comes, like, like, and it's all companies, Apple, Google, you know, innovative companies do not lead disruptive change in their core business. And if your core business was internal combustion engine cars and trucks, like Daimler, you're not going to lead, even though they had a front row seat. They believed in it enough to invest in Tesla and save Tesla in a dark hour, you know, and requires Elon to be CEO, which is a fascinating little footnote in their term sheet. You know, all that. Yet they didn't believe enough to do it themselves. And now they're saying, "We're not going to build cars in Germany. We're not going to invest in our factories, rather, in Germany anymore." Like, what? \[laughs\]

**S01134–S01139**

Speaking, speaking of kind of seeing bodies, before we move to a quick fire, I, I just want to talk about one thing that I'm just really nervous about, Steve, and I want your wisdom. I'm really nervous about the, the vulnerabilities we're seeing in some of our most critical infrastructure, the cyberattacks that are happening so visibly. It, is this... Am I right to be as nervous as I am? How does this play out? What do you think?

**S01140–S01145**

So the positive case would be there aren't that many core infrastructure elements that are still reliant on RSA, you know, 2048. It has been long the case in the military, financial institutions, and others, and with elliptic curve and other techniques. And so a related question would be, do they simultaneously crack all the mathematical asymmetries that underlie public key cryptography? The idea that there's a mathematical one-way function. You know, multiplying numbers is easier than factoring. ... primes.

**S01146–S01162**

You know, doing the elliptic curve, much more complicated to explain, but it's, it-- the math goes in one direction more easily than the other. It-- First, it's not obvious that there's a solution. In other words, it had been the leap of faith of the cryptography community that no one would figure out how to make those symmetric. And maybe that's right, that even the smartest of smart people/AI would ever figure this out. Maybe. But maybe like elliptic curve, you know, is uncrackable. They used to think quantum computing was the threat, not AI. That like a quantum computer will, because it can, with this thing called Shor's algorithm, can in fact factor integers very quickly, right? And, and it is an algorithmic warpage of what we assume is possible with classical computers. But those haven't come yet. But we know they're coming. We've known they're coming long enough that we've kind of reduced our dependency. So that's one little geeky argument. The second, maybe easier to understand, is that there are a lot of defensive modalities quickly coming up. You know, pattern detection of folks trying to sneak through basically human vulnerabilities. You know, a lot of the problems that occur have a human in the mix, like that massive, you know, Binance crash that occurred. You know, if there hadn't been an inside employee in the mix, that would have been a lot harder. So, how do you solve those things using AI to detect anomalies

**S01163–S01169**

better and more quickly? That could actually be defensive modalities that come up very quickly. Certainly, to the extent the white hats, meaning the good people, are testing historical things, finding a problem with PHP and, you know, fixing it before it's taken. But so far, you know, whistling, you know, Dixie, I don't know what the term would be. So far, so good. What I do worry about now on the other side is just the sheer harm that could be done with mediocre AI in human co-option/propaganda warfare. Like, whether TikTok is the channel, whether back to Meta and Instagram,

**S01170–S01180**

the ability to manipulate mass opinion, you know, data centers are bad, they use water consumption. This is a CCP-funded effort to-- Like, what better way to take down the American economy than have its own people tear it down from inside? Like, it's just so easy. And what they do with AI is test what works better, A/B testing, like all the modern techniques, but coming up with rich visual content and other things that appeal to young generation to spread a message that serves their needs. You know, North Korea and Russia doing the same. So, I do worry that we're going to have a lot of political rife and disruption, social fabric of cohesion and community unraveling, and a political social disaster of sorts. I worry about more than, let's say, oh, the utilities went down, or, you know, uh, you know, some bank got hacked, you know?

**S01181**

Huh.

**S01182–S01187**

I, I worry about that because there are fewer people working on it. It's not like the jurisdiction of any one entity to combat this, um, and shut it down. And when we don't shut down TikTok the way-- I mean, like in China, they're smart. Like, fuck, you know, Facebook's not going to run in China. We're not going to let you bring that propaganda into our country. Are you kidding me? Yet we let them do it to us.

**S01188–S01189**

All right. Final, final one for a quick fire. It's just like, how does a Democrat administration change our jobs most meaningfully in technology?

**S01190–S01206**

Well, they'll try to change. They'll try to, you know, make America France again. Um \[laughs\], um, or the UK again. I mean, like, yeah, they're like, they look over there, and I don't know what they see in the role model of sliding into socialism and open borders, but like, they're going to try to do that. And, and so the best we can hope for, I think, as investors is like, like hopefully they just fail to do anything because they probably won't do anything positive. And this is my cynical view of government in general, and, and sadly, many NGOs that become large, is they, they don't actually promote the thing they were founded to promote. They become self-perpetuating entities, and they just want to increase their power and scope of control. And they don't-- Like, who is their constituent? Whether you're talking about teacher unions versus teachers and students, you know, is it-- are they helping the teachers or are they helping the union? Whether it's a government saying, "I want to tax more and spend more," is that because I care about the people we're spending on and the, and the social programs, or it's just like, "I like to have a big budget." You know, it's, it, it's just sad reality that bureaucracies self-propagate and become sclerotic and, you know, you have to sort of go off-world to get things done \[laughs\], quite literally, you know, certainly out of, out of France, you know.

**S01207–S01208**

\[laughs\] Right, we're going to do a quick fire before we actually get arrested for the France comments. Um-

**S01209**

I mean, it's going to be a common theme. This is going to be the... \[laughs\]

**S01210**

I, I, I get so many Amer-

**S01211**

Can you track listeners in France?

**S01212**

Yeah, of course we can.

**S01213–S01214**

And then can you get back to me in a couple of months and just say, "How did we do France versus rest of the world?"

**S01215**

My dear friend, you'll see it in the comment section \[laughs\]. You won't-

**S01216–S01217**

I want not just the loudest complainer out of France. I want to know, did French people listen to this?

**S01218–S01220**

Oh, 100%. By the way, I think they will because they, they like to moan so much that they'll be agreeing with this. Um, okay, we're doing a quick fire. What have you changed your mind on most in the last 12 months?

**S01221–S01237**

It was probably something about my own social-emotional learning. So just as a quick aside, I have always-- Remember I said I like to learn in perpetuity? My wife really woke me up one day with the, "If that's true, why not on like your own personal self-development?" And, and I went to the Hoffman program and did some psychedelic therapy at one point and realized that there's this really big unlock that can occur, and this may have been in the last maybe 24 months, where if you accept the fact that you can improve everything, your morality, you can improve who you are as a person, you can improve how you interact with others, you can improve your, uh, social-emotional everything, your empathy. If that's improvable and you could learn in that domain, one implication is don't take as an insult that any given moment you're not great, because they're not saying you're a bad person, they're saying you got work to do. You could become a better person. And when you look back in time at some things you regret in your past, you don't have to own that as your identity. Like mistakes I've made in my past in my personal life, that's not who I am today. I'm continuous with that person. I see how I got from there to where I am today, and I hope to be better still. And that has been- Remarkably big unlock personally that I hope ripples through the business side. There are business people who say, "Wow, like, I, I, I can relate to you in

**S01238–S01240**

a way I never could before." People that I work with day to day. Um, you seem to have changed so much for the better, but it's not visible to the, you know, outside world. You have to be in a conversation to see it.

**S01241**

Was Hoffman amazing?

**S01242–S01248**

Yeah, highly recommend. It's a week-long retreat for those who don't know. No phones. You revert to your childlike state, and you only get addressed by your childhood name. Like, what was the nickname your parents used when you were like three? In the entire week, I was Bupu Lupu. No one knew me as Steve. No one knew me as a venture capitalist. They knew me as Bupu Lupu. And oh boy, was this healing. Like, they actually liked who I was, not what I projected, the true me. They wanted to talk to me, not my accomplishments. And that was my core issue that I was wrestling with.

**S01249**

I've had so many people say how life-changing it is.

**S01250**

Yeah.

**S01251**

Um, uh, who's the best board member you've sat on a board with and why?

**S01252**

Antonio Gracias. Notice I didn't pause on that one.

**S01253**

Hmm. Why?

**S01254–S01268**

Yeah. So from Valor, he's a later stage investor, was on the board of Tesla, and kind of like learning from Sutter Hill, like here's someone who does the job, the art of business so perfectly in a way I don't. I've watched with awe and admiration how they roll up their sleeves, get in the trenches as operating managers, because their origin was in investing in industrial businesses, you know, like, like metal shops and, and munitions manufacturers, whatever it might be. People building shit, right? Like the opposite of normal venture. And then taking that to companies like Tesla, who are software-centric at the core, same for SpaceX, but they're building stuff. And when they're having trouble with the stuff, like the robots are getting all bunked up and they're like, they're too close together or whatever it might be, they like literally spend weeks on the factory floor with management, special ops, you know, re-engineering, uh, manufacturing, re-engineering the sales force and compensation system for the sales team at Tesla. Uh, this is long enough ago that it's not inside information. Um, incredible. I, I, I, I like would want to have them at my side on any deep tech company I've invested more than any other group.

**S01269**

What does no one see about Elon that you think they should know?

**S01270–S01286**

So the thing I was going to say is the sincerity of his intentions. So his, like, having his heart on his sleeve, openly saying what probably most leaders wouldn't say when it's true and important. Like, like, I remember there was a investor call for Tesla when I was on the board where he's sort of just walking through the, "Yep, if we hit our own plan for cars and how many we're going to ship, then we're going to need more batteries than are currently made on Earth, and obviously that's impossible, so we have to build this thing, our own batteries. Like, we need to build the biggest battery plant ever conceived." That had not been funded. The, you know, there was no source of capital for building such a thing, and you basically admit to the world that if we don't build this thing, we can't hit our own plan for cars. Like, who says that before you wind up the money and there's building the factory? Just like quietly, like, "Okay, let's go build the factory." And so there have been a bunch of these kinds of statements. And so when people think he's either being duplicitous or has an ulterior motive or an agenda, no, absolutely not. Um, he deeply cares about the people, the mission, and the accomplishments that each company is setting out to achieve. And I-- and, and that, and that is sincere. That's the thing I would, would add to what people know about him. And I think he's the greatest hit of the

**S01287–S01293**

American dream. Like, Steve Jobs was great, but like, look at the number of industries, how diverse they are, that he has radically restructured where they haven't been new entrants in some cases for hundreds of years, like in, in tunnel boring equipment, like the leader, the four biggest companies are from the 1800s. It's like, that's an industry that hasn't seen much innovation. Automotive, really boring in retrospect, the 50 years prior to Tesla. Aerospace, not much going on for like 20, 30 years prior to SpaceX. Like, just like the best and the brightest weren't going into that field.

**S01294–S01300**

The shuttle era, like, oh God, it was just terrible for space enthusiasts. And, and he's an immigrant to America, didn't come with like some special, you know, key to the kingdom. He basically took on the military-industrial complex, took on some of the biggest, most entrenched industries there are, um, you know, in energy, automotives, highly regulated industries. It's insane. Like, imagine we went to Russia and said, "We're going to build a military company in Russia and take on all the incumbents in Russia," like as non-Russians. Like, what? There's no chance that's going to happen.

**S01301–S01302**

Can I ask you, and I hope I'm allowed to ask this, but I'm always fascinated by Gwynne Shotwell-

**S01303**

Mm-hmm

**S01304–S01306**

... who is an incredible operator, who is so respected behind the scenes. What's, what's she like, and what should we know about her, who is responsible for so much of the success, but maybe isn't as well known?

**S01307–S01323**

It's a, it's a great question. She's amazing. She has, uh, this ability to deal with impedance mismatch in an organization. In other words, someone who's brilliant and technical, and let's say a group of operators who need to just get their job done. Um, or someone who's brilliant in talking about the future and customers who are depending on the present. Like, "I need today's rocket. I don't want tomorrow's rocket." You know, like, how do you... So all of the interactions with the factory and with the customer is Gwynne, and has been from the beginning. She's been there from the beginning. And more generally, what I'd say is I've noticed a pattern in startups, which is there's often a dynamic duo at the core, either literally in the founding team or, um, soon thereafter. So think Jobs and Wozniak. Think, uh, Larry Ellison, everyone's heard of, but Bob Miner was there from day one, the quiet introvert getting shit done. Um, obviously, you know, you know, Sergey and Larry. I mean, there's just, there's usually a pair. There isn't like the cult of one person who's like the whole company is going to be like that CEO because that CEO is what this company is all about. It's like some insane diversity in cognitive function, yet mutual respect, and that's the key. You have to respect the diversity of the cognitive capacities such that duo can do things that no single human could probably do. You can think,

**S01324–S01332**

think Jobs and Wozniak, an iconic example, very simple example. You know, this visionary, you know, marketeer and, and, and product designer, Jobs, you know, using calligraphy to think about fonts, and then you have like the nuts and bolts, "I got like four resistors out of the design. I designed the most elegant, you know, disk drive controller ever made, um, to fit it all in this tiny package," like Wozniak. Brilliant, but not someone you'd want to have speaking to the customer, right? Not someone you'd want, you know, painting the future direction of the company. Yet they both had mutual respect for each other's- Skills, right? And that dynamic duo is like what I look for in most companies, and Gwen is that for Elon.

**S01333–S01336**

So much that she's done, and I think so little said about her, so I did want to bring that up. Uh, final one for you. What are you most excited about when you look forward 10 years? A lot of people suggest biomedical. That's one obvious one. What are you most excited for?

**S01337–S01346**

I think whenever I think about short-term forecasts, like 10 years, \[laughs\] which is kind of funny, um, the, the best I can do is to think what will be obvious then that isn't obvious now. Because major shifts take time. So, for example, back in 2012, I was saying, you know, 5, 10 years from now, it won't be debated anymore whether electric vehicles are the future. You know, it won't be debated anymore that full autonomy is the future. Like, and so I think in 10 years, we won't be debating the possibility of abundance. You have deep sea resources for critical metals from, like, the mining company and others. You have compute whose, whose demand may be unbounded, which is really unprecedented in economic history, by the way, to have a product or service for which you don't think there's a finite limit to demand. There is like,

**S01347–S01364**

you know, things you consume, like food, like there's obvious upper bound to how much food the world could possibly eat. It's not going to go up 10X from that upper bound. No one's going to eat 10 times more. Compute may be unbounded. It may be the thing that innervates, meaning adding a nervous system to every part of the economy, every business sector, every moving object. You know, the humanoid robot wave within 10 years will have played out. People either will see that it's the future or not, but it won't be debated anymore. It won't be like, "Uh, I don't think those humanoid robots are going to be in my home." You know, whatever. Uh, no longer debate. So the possibility of a post-scarcity society on the healthcare side will have moved past pandemics at that point. So Centivax, a company that's developing universal vaccines, doing it for flu, the next ones will be malaria, all herpes viruses, you know, all, um, all coronaviruses with a single shot. So, so effective that you, you, you actually could eradicate these diseases. Imagine eradicating influenza like we eradicated smallpox. Um, and, uh, maybe the AIs will have finally, uh, cracked some of the, you know, incredibly complex information systems or biology and toxicity off effects to just make, you know, personalized cancer vaccines routine, which are already starting to happen. Um, and, um, in a sense, digital therapies where you don't have all this trial and error of what small molecule can bind with a certain

**S01365–S01381**

receptor site to create a therapy, but instead you have RNA that uses the body as a manufacturing system and makes therapies endig- endogenously, the same way we're doing with, you know, better pesticides, better, uh, crop health products. They're already being sprayed on crops, like literally RNA therapies for plants and seeds, um, that kill bugs and make the plants healthier. Um, doing that for humans as well. Uh, with the vaccines being the first product, uh, that expanding to cancer vaccines, Alzheimer's vaccines, uh, which probably will be a herpes virus vaccine that prevents much of neurodegeneration today. So we'll live longer with better minds that are more intact as we age. I'm looking forward to that. Um, everyone should get their shingles vaccine in the meantime. You know, point as early as you can find a way, pay for it out of pocket if you have to, get a shingles vaccine. Just little point to avoid Alzheimer's later. Um, and, uh, I think we'll just be, hopefully, if we haven't destroyed ourselves with that social unraveling thing I was telling you about, right? The people who hate progress, they want to revert either through a theocracy or some other retrograde barbarism of humanity. If that wins, then we're fucked over the next 10 years. But if that doesn't win, the abundance that could be generated from this future hopefully will be apparent to all.

**S01382**

Would you ever move out of America? And what would have to be true for you to leave?

**S01383–S01389**

Good question. I left California, um, as it's sliding into a doom loop, um, of tax and spend, trying to become France again. But, um, I believe America's still got the best chance of any country on Earth, um, despite its vulnerability to outside influence. If you can think of a protest movement in America in the last five years, it's probably been funded by China. Anything that's been protested. Like, huh, how easy was that? Like, are we that manipulable? Pretty scary.

**S01390–S01392**

Steve, listen, dude, I've loved doing this. This has been so much fun. Um, it was so much better than your other conversation. \[laughs\] Uh, you've been epic. Thank you so much for doing this, dude.

**S01393**

Absolutely. Thank you.

END OF TRANSCRIPT | Episode: Youtube-PJl4T1vZ-nI-2bdb8e5ead24 | Revision: r1 | ASR fingerprint: blake3:fe08ef8c78085e9bce92dce99bbb93ca7b6f24671b31239bb688f7a01cf1ade7 | Schema: compact-v3 | Segments: 1393 (S00001–S01393) | Segments fingerprint: blake3:6b35f37564cbb2ccedfbf92cb34b85c5b7390c011f9403b362182da6082bd295
