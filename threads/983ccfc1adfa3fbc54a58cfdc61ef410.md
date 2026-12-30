# @danysvnt
**Dany**

Source: https://x.com/danysvnt/status/2125521975116288493?a=9y-7vhV0g4cTLH7DjVw&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @danysvnt (Dany)

- ID: `2125521975116288493`
- URL: https://x.com/danysvnt/status/2125521975116288493

THE GODFATHER OF AI SAYS WE'LL BE SLAVES RUNNING POWER STATIONS FOR AI IF WE GET THIS WRONG

"I don't think the AI leaders intend to cause massive unemployment. I think it's a side effect of them trying to make lots of money"

"we are now making other beings that will soon be smarter than us"

"we'll basically be slaves to something more intelligent than ourselves until it manages to design analog hardware that runs the power stations better than we do"

geoffrey hinton won a nobel prize for the work modern AI is built on and quit google to talk openly about the risks

two weeks before this talk, jensen huang called talk of a 10% extinction risk "irresponsible". hinton's answer on the same stage: if you think the risk is real, "it would be very irresponsible not to say so"

he also owned his best-known miss: he once said radiologists would be gone by now, and they aren't

his best case is the opposite of the clip: massive abundance, "if the political system can share the wealth"

[video](https://video.twimg.com/amplify_video/2125519533435654144/vid/avc1/1920x1080/Xmnl1OtjKnlOZ5mB.mp4?tag=29)

> **Quoted reply chain (quote depth 1/20): @danysvnt/2112927263859609790**
>
> #### Q1 @danysvnt (Dany)
>
> - ID: `2112927263859609790`
> - URL: https://x.com/danysvnt/status/2112927263859609790
>
> Karpathy says 75% of people have barely touched AI and only 0.2% have seen what it can really do
>
> here's what the people building it do that everyone else skips https://x.com/i/article/2112911333268086786
>
> ---
>
> ## How the people building AI use it
>
> in october Andrej Karpathy did some napkin math on how many people have actually seen what AI can do
>
> around 6 billion people, about 75% of everyone alive, have barely touched it. 1 to 2 billion, around 20%, use a free chatbot now and then, "a bit like a better Google search". about 20 million, just 0.2%, mostly people using top models for math and code, have seen an agent finish from one prompt projects that used to take them weeks or months. and roughly 5,000 people, 0.00006%, have inside access to systems the rest of us haven't seen yet
>
>
>  
>
> he called it napkin math, so don't hold him to the zeros. the shape is what matters. it's a funnel, and most people stop at the second level
>
> and people move through it fast. Karpathy writes that less than a year ago he was still "writing code manually by hand"
>
> if you're new, this is how you get to the third. if you already build with agents, this is what the people at the very top do that rarely makes it into tutorials, mostly because it's boring
>
> so i went through what the people who build these tools say about their own habits. no predictions about the future, just how they work. Karpathy, who named vibe coding. Boris Cherny, who created Claude Code. Simon Willison, who has been writing up his own AI experiments for years. Tobi Lütke, who made AI part of every job at Shopify. and a couple of others
>
> each idea comes with a "try this" that needs no code, and an "if you build" part for people who ship things. skip whatever isn't for you. every quote links to where they said it
>
> ## 1. they assign, they don't ask
>
> most people use AI like google. type a question, get an answer, close the tab
>
> when Tobi Lütke told every Shopify employee that using AI is now part of the job, he listed the roles he expects it to play
>
> > "thought partner, deep researcher, critic, tutor, or pair programmer"
>
>  
>
> none of those is a search engine. each one is a job you'd give a person, and a person needs to know what the job is, what you already know and what done looks like
>
> try this: before your next question, write one line about who it should be. "you're a critic, find the three weakest points in this plan" gets a very different answer than "is this plan good?"
>
> if you build: Lütke's memo goes one step further. before asking for more people, teams "must demonstrate why they cannot get what they want done using AI." the default question flipped from "can AI help here" to "why isn't AI doing this"
>
> ## 2. they write the rules down once
>
> Simon Willison's guide to coding with AI doesn't open with a trick. it opens with a warning
>
> > "Using LLMs to write code is difficult and unintuitive."
>
> one of his tips is three words long: "Context is king"
>
> Boris Cherny's team takes that literally. they keep a file called CLAUDE.md in their project, the AI reads it before every task, and the rule is simple
>
> > "Anytime we see Claude do something incorrectly we add it to the CLAUDE.md, so Claude knows not to do it next time."
>
>  
>
> think of a new hire who forgets everything overnight. you wouldn't explain the house rules again every morning. you'd leave a note on the fridge
>
> try this: keep one note with who you are, what you're working on and how you like answers. "i'm a beginner, skip jargon. answer in 5 bullet points max. if you're not sure, say so." paste it into custom instructions or a project, and add a line every time you correct the same thing twice
>
> if you build: treat CLAUDE.md or AGENTS.md like code. short, specific, versioned. "run the tests before saying you're done" beats a page about good practices
>
> ## 3. they plan before anything gets built
>
> "Most sessions start in Plan mode," Boris wrote. before the AI touches a single file, it writes down what it's going to do, and he reads it
>
> Karpathy put the same idea bigger in his talk "Software Is Changing (Again)". build Iron Man suits, not Iron Man robots. tools that make a person stronger, with a slider for how much the AI does on its own, instead of something you switch on and walk away from
>
>  
>
> a plan is the cheapest place to catch a mistake. fixing a bad plan takes a minute. fixing what a bad plan built takes an afternoon
>
> try this: start with "before you do anything, give me your plan in 5 steps and tell me what you're unsure about". then edit the plan, not the result
>
> if you build: keep the slider low on anything you can't undo and high on anything you can throw away. autonomy is a setting, not a personality
>
> ## 4. they make it check its own work
>
> if you only take one idea from this, take this one
>
> the last tip in Boris's thread is the one he calls the most important. give Claude a way to verify its work
>
> > "If Claude has that feedback loop, it will 2-3x the quality of the final result."
>
> Simon says the same thing from the human side: "the one thing you absolutely cannot outsource to the machine is testing that the code actually works." and shorter: "If you haven't seen it run, it's not a working system."
>
>  
>
> AI is very good at sounding finished. checking is how you find out if it is
>
> try this: ask for a source next to every claim and open two of them. or ask the same question in a fresh chat. if the two answers disagree, you just found the part to check yourself
>
> if you build: give the agent something that fails loudly. tests, a linter, a browser it can click through, a command that returns an error. an agent without a check is guessing with confidence
>
> ## 5. they know when it's just a vibe
>
> Karpathy named vibe coding in February 2025
>
> > "There's a new kind of coding I call "vibe coding", where you fully give in to the vibes, embrace exponentials, and forget that the code even exists."
>
> most people skip a line further down the same post: "It's not too bad for throwaway weekend projects"
>
>  
>
> Simon draws the line clearly. vibe coding is great for learning and for things that don't matter much. for anything real, he has a golden rule
>
> > "I won't commit any code to my repository if I couldn't explain exactly what it does to somebody else."
>
> that rule works far outside code. if AI wrote your email, summarized a contract or built your training plan and you can't explain why it says what it says, you're not done reading
>
> try this: vibe freely on anything you can throw away. for anything with your name on it, ask "explain this to me like i have to defend it tomorrow"
>
> if you build: keep a clear border in your head and in your repo between the weekend prototype and the thing users touch. the same prompt can be fine on one side and a liability on the other
>
> ## 6. they run more than one
>
> in january Boris wrote "I run 5 Claudes in parallel in my terminal."
>
> by may, talking to Casey Newton, the number had changed
>
> > "Now every night I have hundreds, sometimes thousands of agents running 5, 10, 20 hours."
>
> and "I haven't written a line of code in over six months; I'm building stuff all day."
>
>  
>
> you don't need thousands. the habit underneath is small. one question doesn't deserve only one answer
>
> try this: give the same task to two chats or two different models and keep the better half of each
>
> if you build: parallel works when every session has its own plan and its own way to check itself. more agents without ideas 3 and 4 is just more mess, faster
>
> ## 7. they retry what failed
>
> Jensen Huang's advice at Dreamforce in september was almost too simple. if something doesn't work for you, don't write it off. if it did 80% of what you expected, try it again in a couple of weeks, because it keeps getting better. "don't get left behind"
>
>  
>
> a lot of people decided what AI is from one bad answer a year ago
>
> Tobi framed it as a skill problem. "using AI well is a skill that needs to be carefully learned by… using it a lot."
>
> even Terence Tao, one of the best mathematicians alive, wrote in september 2024 that working with one model felt like advising "a mediocre, but not completely incompetent" graduate student, and he called that an improvement over the models before it. he didn't decide AI was useless. he kept a fair score
>
> try this: keep a short list of things AI got wrong for you. every couple of weeks, try one again
>
> if you build: keep a small set of your own test tasks and rerun them on every new model. your benchmark beats anyone's leaderboard for your work
>
> ## 8. they spend the time they save on people
>
> the part of Boris's interview i didn't expect came after all the agents
>
> > "my favorite part of my job is interacting with people"
>
> he turned collecting user feedback into "a routine that runs every 30 minutes", and still says "I have automated it, but I prefer to do it myself."
>
> outside work he uses AI "to book flights and concert tickets"
>
>  
>
> the people furthest up the funnel aren't using AI to do more of everything. they use it to remove the parts they don't care about, so there's time for the parts they do
>
> try this: pick one boring task you do every week and hand it over completely. then notice what you do with the hour
>
> ## the short version
>
>  
>
> none of these needs a new model or a paid plan. the 20 million aren't geniuses, most of them just didn't stop at the second level
>
> most people don't get stuck because AI is too hard. they get stuck because the first answer was good enough
>
> ## sources
>
> - Andrej Karpathy, the funnel post, Oct 11, 2026: x.com/karpathy/status/2109361546505966046
>
> - Andrej Karpathy, "vibe coding" post, Feb 2025: x.com/karpathy/status/1886192184808149383
>
> - Andrej Karpathy, "Software Is Changing (Again)", YC AI Startup School, June 2025: youtube.com/watch?v=LCEmiRjPEtQ
>
> - Boris Cherny, his Claude Code setup thread, Jan 2, 2026: x.com/bcherny/status/2007179840848597422
>
> - Casey Newton, "Claude Code's creator on the end of the software engineer", Platformer, May 26, 2026: platformer.news, video: youtube.com/watch?v=PZ9u6DR8qOU
>
> - Simon Willison, "Here's how I use LLMs to help me write code", Mar 2025: simonwillison.net/2025/Mar/11/using-llms-for-code
>
> - Simon Willison, "Not all AI-assisted programming is vibe coding", Mar 2025: simonwillison.net/2025/Mar/19/vibe-coding
>
> - Tobi Lütke, Shopify AI memo, April 7, 2025: x.com/tobi/status/1909251946235437514
>
> - Terence Tao on o1, Sept 14, 2024: mathstodon.xyz/@tao/113132503432772494
>
> - Jensen Huang x Marc Benioff, Dreamforce 2026: youtube.com/watch?v=eJmR8nPYO5A
>
> Source: https://x.com/danysvnt/status/2112927263859609790
>
