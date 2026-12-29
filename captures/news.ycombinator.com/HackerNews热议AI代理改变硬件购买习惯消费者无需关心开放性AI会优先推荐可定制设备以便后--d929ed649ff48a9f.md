# Summary

Hacker News热议AI代理将如何改变硬件购买习惯。核心观点认为，消费者无需关心设备开放性，AI代理会优先推荐可定制、可修改的硬件以便后续维护。支持者以Vizio电视为例，展示AI通过安卓流媒体盒和自定义启动器实现个性化定制的可行性，并预测此类案例增多将影响训练数据，使AI更倾向推荐开放硬件。反对者则持怀疑态度，认为当前LLM主要依赖提示词和搜索数据，除非用户明确要求或评论提及，否则不会主动

Source: https://news.ycombinator.com/item?id=50510799


---

> This changes how people buy hardware. Ask your agent which TV, router, or synth to get, and it will lean toward the one it can change, because that’s the one it can fix later. The buyer never has to think about openness for it to matter.

It's just sci-fi and has nothing to do how the current LLMs work.

It’s not science fiction, this just happened to me: I asked Claude to find me a way to customize my Vizio tv, it said it wasn’t easy but that I could get a cheap android based streamer instead and use that with a custom launcher (which it built).

Imagine now a future where more people do this, more search results as evidence to help future agents find similar solutions.

Today’s proactive frontier agents are very capable of this kind of thing.

> "Rather than trying to produce the actual meaning step by step from the input text so that we build up the model of the world and then can answer the question asked at the end, it does the inverse of that and says: 'I am going to build the world in reverse, tracking only the pieces of information that will affect the answer.' In a way, it's ray tracing it backwards... We're going to start from the thing we wanted to know and we're just going to follow back the bounces that are necessary to get that piece of information. We're not going to care about everything else that was happening in the world at this time until somebody asks about it."

The seemingly assumed chain of events is: hackable hardware becomes more popular -> lots of online articles etc get written about it -> it floods training data -> agents start to prefer hackable hardware.

Of course, that ain't happening... Just because something became "easy" doesn't mean it'll get popular, and an average person doesn't know what the hell "firmware" even is. The author is very much leaping over the very first step of the chain there.

Something becoming more affordable (“easy”) is very often associated with increased demand for that newly affordable thing (see: jevons paradox). My point here is that you don’t need to know what firmware is or even that your tv is hackable in the first place because your agent will do all that for you.

Imagine everyone in your life suddenly has a very capable hacker friend with lots of free time and loves helping out.

"The agent will do it for you" implies you have something you want out of a device that it doesn't do in the first place. You're operating with hacker brain even at that base level, the general public -- at a scale which would be needed to "infect" LLMs with this as a priority -- does not.

With something like a TV, okay, I could see that happening -- in a vacuum -- those bloody things need adblockers, right? So hey, agent, put one on there for me... but think about how many people don't even install one of those on their goddamn computer or phone. Ones that already exist. People will simply not consider using a device outside of its default configuration.

And specifically in the realm of hardware purchasing decisions, the popularity of the iPhone should also point you towards this fact. People don't want customization, they will often actively resist it for something that "just works". All the complaints about the device's limitations, all the discussions of "sideloading" and browser/JIT limits and whatnot they impose, all the talk about app store content restrictions and moderation problems, all of that? It has done nothing to harm them being a popular device, nor has it prevented LLMs from recommending them to the general public.

I do not see this changing. People, quite simply, do not care.

I agree with this take but I think you underestimate how many people ask Google really naive questions. All it takes is someone asking for a better version of product x and an ai that knows how to find a solution.

Sure, yes! I can definitely see someone coming up with a question that is simple on the surface and complex under the hood, and then just finding a simple answer. That isn't really my point. It is possible even now.

For it to be a default, though, for it to affect product rankings outside of very specific requests? That is what I don't see happening.

Humans can’t explain how humans think. We can tell you what we thought. And how it felt to think it. But we can’t explain the mechanics.

LLMs will be able to explain how they think or come up with their conclusions. Once that information is pulled into their data model. And it recognizes that the how LLMs think info usurps the decades of computers can’t think reality of the past.

It does if you bias it that way. If the memory is full of IoT RE projects, home automation, and whatnot, you'll no doubt see remarks "since you value openness" or "because of your DIY attitude".

But yeah, I doubt LLMs tend to lean so with a blank context. Not in my experience either. Not that I'm saying they don't (maybe some biases had emerged, it's not impossible), just that I doubt it.

If we'd to expert how it will work in the future, a lot more likely possibilities are that it'll tend to recommend either sponsored or spammed/crawler-bombed products. There's just too many opportunities to pass on for too many financially-motivated parties for any LLM's "own" "emergent" bias to not get messed with.

This strikes me as one of those moments where the distinction between "will" and "shall" is important, and it's not clear whether the author intended to make it.

"Ask" heavily implies present tense. So even if author means it is a future prediction, they are being intentionally misleading to get a clickbaity title.

I believe there will be two kinds of people. People who want to have a device that just works and people who want to Play with a device. The latter will probably steer their LLM in the direction of hackable devices and the rest will just follow general buyer recommendations, probably through an LLM. That will create an ecosystem arround these hackable devices. In general the conclusion won't hold, but for a few hackers it might.

I think it’s a forward looking article so if you aren’t seeing this today, I think we all will in the near future. It’s early days for agent search optimization and even earlier for people who want to do this type of customization.

As this practice becomes more common, the ai will pick up on that and start to recommend this path for those that would benefit from it.

Agreed. I love the optimism of the author, but people who'd update firmware on their e.g. tv, even if it were a simple ask to a future omniscient LLM, are vanishingly few. As well, when control of firmware and data is a massive part of your ROI, manufacturers will fight changes tooth and legal nail. We need to distinguish between the world we wished we lived in (and here I'll 172.2% agree with author and fellow HackerNewsers), vs the one we actually live in - where most people are apathetic to most things. Even going to the setting menu and unchecking "destroy my privacy with massive data sucking" is too much for most people (including my intelligent and educated significant other, despite more than a decade of attempts :).

The mwave fm1 already targets a particularly nerdy, tinkering crowd in a very niche segment. No way Samsung and Sony relinquish their grip on TV, fridge or washing machine firmware :-(. I suspect instead the arms race between manufacturers trying to lock up and control their system, and hackers trying to breach it, will simply move up one level until it resembles Neuromancer AIs fighting that much more :).

And for a really cynical take - given LLMS will recommend the way they've been trained to recommend, how much longer until organic LLM agent recommendations are sponsored at the training and system prompt and harness levels?

Edit / update : not to mention, I think there are already more than 200 firwmares available for the fm1. How long until one or more of them is malicious or just bricks your device, giving most people reason to not dabble, and manufacturers the obvious scapegoat double down on "security".

Yeah that's not at all how llms work. It will just recommend what is in its training set. Now maybe open source hw means it is part of the training set, but it depends on how the model is trained whether it uses that in product recommendations. This will likely be pay to play for commercial llm providers soon.

ChatGPT at least has largely stopped relying much on factual knowledge in its training data. Nowadays it will likely assume that it’s out of date and do a web search, so it will be biased by whatever product listings and reviews it can find. That is, you should consider it a smart web search tool. The information is only as good as whatever it can find on the Internet.

I think it depends on how many more these 'I reverse eng'd my proprietary appliance' articles are authored. Most of them tend to be more substantive and in-depth than the vast majority of consumer review articles and it wouldn't surprise me if both the data collection and post-training parts of LLM training decided to focus on them more than, say, the vague and wholly subjective review processes of most ad-rev generating sites like GearLab or Tom's Hardware.

I don't think this is necessarily a bad thing. Closed source proprietary software systems are anti-consumer as hell (why do I need a proprietary code scanner from GE to figure out what error code my dishwasher has?) and personally I'm hoping that intrepid hacking becomes far more normalized and popular.

The interesting thought to me is not (at all) that "my agent may pick the hackable one", but rather that LLMs will make it a lot easier to reverse-engineer stuff and actually own our devices.

> Then M-Vave did something uncommon for a hardware company. In October it published its own firmware as open source under GPLv3

They did it after the alternative firmwares were out of their control. What I take from that is that there is a big need to reverse engineer firmwares, because by defaults companies really don't want to open source them.

Ironic how the company released it as GPLv3. Like "we really wanted to keep it proprietary, but now that we feel like we should open source it, we really wouldn't want for a competitor to change it and keep their changes proprietary".

A less cynical view could be that they didn't realise that people _wanted_ to hack their budget synthesizers in this way, but reacted positively when they realised there was a spot in the market for an open(ish) synthesizer. And I mean it's working for them, their device is selling like hotcakes, largely off all of the available community firmware

The truth is that unless you have very, very few sales OR nerds are over-represented in your customers, nobody will care about the firmware being open source. And in the latter case, someone would have to somehow prove that it would increase the sales.

When in doubt, the business people always choose to keep everything as closed as possible. I have had a boss ask me if I could encrypt some metadata "so that competitors cannot read it", for something trivial that I did in an hour.

> This is a pretty cynical view.

Well, they could have gone "okay, there are many open source firmwares for our device, we may as well use a permissive licence". But they went "actually now we care about the freedom of our users" with GPLv3.

You could say "they don't know about open source and they just picked a random licence", but I wouldn't believe it. EVERY company in the world knows that they really don't want to get close to GPL.

You could say "whatever they did, someone would have complained, and it is better than nothing". But it's not better than nothing: the firmware was already de facto open source, nobody needed theirs. Still I don't complain, I just think it's ironic.

I would actually respect it if their next products had an open source firmware (GPLv3), which would suggest that maybe they learned something.

The same logic goes that SmartTVs are not worth it anymore. We could go back to the days before SmartTVs where your TV was a media machine attached via HDMI (or earlier cabling). A real computer is easier for an agent to program than the SmartTVs Android/whatever OS. For instance I got an agent to write a TV Remote Control that works on my phone and uses the Chrome DevTools Protocol (CDP) to do the usual things (UTube etc) but also other things such as allow me to read local markdown articles on my TV (which is really a computer).

"Your Agent Will Pick the Hackable One" - I pick the hackable one. Who wants black box hardware? Every "smart" commercial closed box machine seems to be trying to extract as much out of its users as legally/morally/economically possible. i.e. Right to Repair

The vendors wont take it lying down. I think that.. it's possible but will require people to create the open source appliances themselves.. and then it's a coin toss whether it gets squashed

It won't for long, they're going to ratfuck the hell out of these models once they need to collect the advertising dollars... just like everything on the web that has come before it. Enjoy it while it lasts.

> Most buyers won’t care about [replaceable firmware]. Their AI agents will, and more buying decisions are going to run through agents.

Citation needed.

AI agents don't have any goals of their own. They don't care about anything at all.

So when you ask an LLM to recommend a product, it's taking the things your prompt says are important to you, and combining them with professional reviews and user reviews it finds.

If you don't say that hackability is important to you, and professional reviews and user reviews aren't bringing that up much either, then the LLM is going to totally ignore hackability.

So this post seems to be more about the author's personal wish, rather than based on how actual LLM's work.

> it's taking the things your prompt says are important to you

And all your conversations with it and all it knows about you. The current crop of proactive agents know or can infer so much about your life and home.

The thesis here is simple: you ask your agent to solve a problem for you, it will try to solve it with what I can do, and more and more those capabilities will include building or heavily customizing a device.

So do you really think it won’t choose that path if it’s available?

But 99% of the time, nobody is asking their agent to solve some larger problem. They're just asking which vacuum cleaner or humidifier or security cam is best.

"Building or heavily customizing a device" is not something that any agent is going to consider for 99+% of people.

So yes, if your agent has identified you as someone who has identified hackability as important, then it will include that. But that's the same as someone who just includes it in their prompt, like I said.

However, the idea that LLM's are broadly going to be preferring hackable devices as a general rule just doesn't make any sense, because the vast, vast majority of people don't consider that relevant.

Closed ones will become increasingly secure from compromise in this manner. Alexa speakers for example are notoriously hard to compromise; through the use of some incredibly cheap hardware and a more complex boot system. Closed source manufacturers will increasingly lean towards this kind of solution to be able to maintain control of their ecosystem.

I wish for the vision of the future this article posits, and I'm sure it will be true for some limited classes of devices, but a lot of devices rely on the razor blade model and/or advertisements, and those devices are likely to become increasingly securely locked down, not more open.

The "agents" don't care which side they are used on and will be just as happy to make security robust for the devices whose creators don't want people changing them as they are attempting to hack into such devices.

>This changes how people buy hardware. Ask your agent which TV, router, or synth to get, and it will lean toward the one it can change, because that’s the one it can fix later. The buyer never has to think about openness for it to matter.

No, it'll suggest which ever manufacturer has paid OpenAI or Anthropic for advertising

Ended up with a google tv streamer (was second choice because the Onn 4k streamer (something like that) was cheaper. I opted for this vs a whole new tv for now, and have been very happy with Claude’s work. We have custom search that filters out grown-up content during the day and switches it back on after kid bedtime. Only the apps we use are selectable and it also can pull info from a Mac mini we have in the house to show stuff like weather and indoor air quality from our air things. It’s quite nice.

Almost every TV I've seen has been reasonably repairable. Compute module tends to be separate from the thing that drives the screen. At least in some of the LG models. I had to tear down a large LG to clean a bug out from between the LCD panel and the glass. Wifi is it's own module.

Sure, you can remove the WiFi module and plug in your own PC for content, and people including myself have been doing that for years. But that's not really the same as hacking the TV itself.

You can hack on the existing compute module itself, but replacing it with something built to be controlled is still hacking the TV itself. It's also not that much more expensive than the TV when you consider the fact you can get modules that work for most of these TVs as sub $200 prices.

Sounds a bit too idealistic unfortunately. Kudos to M-Wave for open sourcing the firmware of the device, but this is not going to happen anytime soon with [insert random TV or printer brand/model]. There are too many $$$ involved with companies who rely on people running their crappy closed firmwares.

More likely it will pick 1. The one who has ads for it, 2. The one most recommended in web search results.
I’m not really optimistic of this part of the LLM future.

would you buy a bluetooth speaker that didn't come with firmware at all, and you can just prompt your AI to write it? Like:

"This is a (SOC device model) without any firmware, a (device model) USB speaker is attached to it internally. Write some firmware for it to get it working."

And you just have your AI write whatever firmware it wants.

Or would you want the company to put a little more effort into it before shipping it? (For example, actually testing it to see if it works at all.)

> This changes how people buy hardware. Ask your agent which TV, router, or synth to get, and it will lean toward the one it can change, because that’s the one it can fix later. The buyer never has to think about openness for it to matter.

It's just sci-fi and has nothing to do how the current LLMs work.

reply

Source: https://news.ycombinator.com/item?id=50510799
