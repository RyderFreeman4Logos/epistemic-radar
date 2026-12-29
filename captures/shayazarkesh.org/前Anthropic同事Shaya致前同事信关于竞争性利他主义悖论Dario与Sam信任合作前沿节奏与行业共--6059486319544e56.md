# Summary

前Anthropic同事Shaya回顾加入初衷：相信Anthropic由深谙风险且愿承担代价的人组成，Dario内心关怀世界。但竞争性利他主义使其为保持领先而妥协安全、加速AI竞赛、加剧对OpenAI与中国的怀疑，削弱合作。文中肯定Anthropic安全与透明贡献，也指出其净影响存疑；呼吁Dario与Sam、各实验室以善意互信、共享节奏机制，共同推动前沿节奏与行业共识。

Source: https://shayazarkesh.org/essays/the-paradox-of-competitive-altruism


---

# A Letter to My Former Colleagues

Dear Former Colleagues

I believe Anthropic was founded on a sincere premise: the world would be better off if those developing AGI were people who deeply understood its risks, and were willing to take costly action to avoid them. I believe that Anthropic selects for altruistic employees and leaders, and I am confident that Dario is, deep down, driven by an immense care for the world. This belief is much of what motivated me to join in the first place.

But I’ve since come to worry about where this belief leads. If you think Anthropic is more likely than its competitors to do good in the world, there is a strong altruistic case for keeping Anthropic ahead. It becomes easier to justify compromising on safety principles in the interest of staying on the frontier. What gradually disturbed me was how high the bar seemed to be for making decisions that would risk Anthropic falling behind.

This helps explain the evolution of Anthropic's strategy. At first, Anthropic was unsure if it should even do capabilities research. Then, it articulated a strategy to stay *near* the frontier but not *accelerate* it. Over time, this gave way to believing it was not just acceptable, but desirable to push forward progress toward recursive self-improvement (RSI). Safety policies have also given way in the name of competitive pressures – such as the recent [reversal of the decision to drop ZDR](https://cxtoday.com/anthropic-zero-data-retention-enterprise-ai), or the [removal of Anthropic's commitment to unilaterally pause capabilities progress under certain conditions](https://www.governance.ai/analysis/anthropics-rsp-v3-0-how-it-works-whats-changed-and-some-reflections).

Of course, these are difficult decisions, and there is real value in maintaining a competitive position from which you can influence the rest of the industry. Anthropic has made a very sincere effort to use its position to push the industry in positive directions. It has set important precedents for safety and transparency, published valuable alignment research, worked with politicians on regulation, and done an enormous amount to raise awareness of AI's risks. More recently, Anthropic has made meaningful unilateral sacrifices, from embedding external evaluators to delaying its next frontier pretraining run and reallocating a substantial number of capabilities researchers towards safety. I think Anthropic deserves a great deal of credit for these decisions.

But when I zoom out, it becomes hard to justify Anthropic’s net impact on the world. For one, I believe Anthropic has significantly accelerated the AI race by pushing the frontier itself, accelerating China through distillation, and adding competitive pressure on OpenAI and Google to singularly focus on RSI. More concerningly, I believe its dogmatic and hawkish views toward both its competitors and China have hampered progress on national and international cooperation.

I think these two consequences are related. A large part of Anthropic's justification for pushing the frontier is that it doesn't trust other parties to lead the race. I worry that this creates an institutional incentive to maintain a pessimistic view of its competitors' intentions – especially those of Sam and OpenAI. The more charitable Anthropic becomes in its view of its competitors, the harder it becomes to justify its own acceleration on safety grounds.

This incentive operates on a personal level, too. For people whose identities are so deeply rooted in altruism, entertaining the possibility that their work may be harmful is extraordinarily uncomfortable. It was deeply unsettling to consider that the work I had been so proud of may have actually made the world worse off. And the more I saw Anthropic's competitors come to share many of its concerns about AI, the harder it became to dismiss that possibility. It's a troubling position to find yourself in, where becoming less cynical about other people means becoming less comfortable with your own actions.

When you're surrounded by incredibly intelligent, well-intentioned people who share many of your biases, those biases become particularly hard to recognize. Even as I was questioning Anthropic's impact on the world, I didn't fully appreciate the extent of my own motivated reasoning until I left.

**I no longer think that the case for Anthropic's existence needs to rest on a pessimistic view of its competitors. Anthropic is now in an extraordinary position to positively influence the trajectory of AI development. But realizing that potential, I believe, will require questioning some of the very beliefs that got it here.**

The decision of how to pace the frontier – how to slow down AI capabilities progress to allow for safety work to be done – is the highest-stakes negotiation so far, and requires unprecedented trust and coordination between the labs. While several labs have publicly advocated for pacing the frontier, [OpenAI's recent decision to publish its models’ perplexity losses](https://openai.com/index/perplexity-and-intelligence/) strikes me as an important step in the interest of establishing a shared pacing mechanism.

People outside the industry may underestimate the significance of this disclosure. Information about the lineage of base models, their perplexity losses, and the rate at which those losses are improving is some of the most closely guarded information at frontier labs. OpenAI has voluntarily surrendered this information without any assurance that its competitors will reciprocate. This is a true olive branch – an act of good faith that makes the prospect of collaboration feel considerably more real.

But it’s not easy for the industry to settle on a pacing mechanism. Any option will have different competitive implications for each lab, and OpenAI may well believe that a perplexity-based mechanism would be favorable to its competitive position. We should expect each lab's regulatory preferences to be influenced to some degree by its competitive interests.

In addition, no regulatory mechanism is anywhere near perfect. In this example, pretraining loss is only a very rough indicator of the harm models can cause, as alignment, RL, and safety classifiers are important confounders. Other metrics one might propose instead, like shared alignment and capability evals, may be too procedurally difficult to implement in practice, as it becomes harder and harder to measure the ways in which models fail.

Moreover, most pacing mechanisms will require some degree of trust between the labs. Even with external evaluators, there will inevitably be ambiguities and judgment calls, and each lab will need to trust that its competitors are trying to abide by the spirit of the agreement.

What particularly worries me about Anthropic's moral framework is how difficult it may be both to extend this trust to its competitors and to justify supporting a regulatory mechanism at the expense of its competitive position. And there will be perfectly reasonable arguments against almost any mechanism we come up with. It may be difficult even for Anthropic itself to disentangle these arguments from competitive considerations.

These dynamics may cause us to pass up meaningful opportunities for cooperation and further delay agreement on how to pace the frontier. *We’re already behind, and we don't have much time.*

As I was finishing this letter, Dario published a [4000-word essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) on pacing the frontier that I think illustrates my point quite well. He outlines a number of meaningful sacrifices Anthropic has made in the interest of safety and proposes his own regulatory framework for pacing. But his acknowledgment of OpenAI's disclosure amounts to a single sentence: “We applaud the release of a perplexity-based measure by OpenAI as one step towards a capabilities yardstick.” There is no real engagement with OpenAI's suggestion to use perplexity as a basis for shared limits on capabilities progress, nor any discussion of whether Anthropic might reciprocate the disclosure.

I found this remarkably dismissive. Perhaps Dario has legitimate concerns about a perplexity-based regulatory mechanism and thinks it's important to direct the industry's attention elsewhere. Perhaps Anthropic is weighing the value of sharing its own pretraining losses against the competitive cost of doing so.

None of this requires anyone at Anthropic to have bad intentions. But constantly reasoning about the world in this way creates an air of anxiety and strategism. I don't think I fully appreciated the human cost of this while at Anthropic – how frustrating it can be to other people, and how difficult it makes developing mutual trust. It's hard to lead by example when you've alienated the very people you're trying to influence.

Indeed, Sam and Greg just published an essay of their own, doubling down on perplexity as a regulatory metric and making no mention of Anthropic's proposals or its recent safety concessions. The two labs agree on so much, and yet they continue to talk past each other.

Imagine how much more powerful these calls for regulation would be if they came jointly from Anthropic, OpenAI, and Google. This is what I wish the labs were working towards. We can't afford to spend the next few months playing memetic jiu-jitsu through public essays while the relationships between the labs continue to deteriorate.

I suspect there will come a point in the AI race, perhaps quite soon, when the necessity of close cooperation between the labs becomes obvious to everyone. I hope we can get there well before the circumstances force us to. Mutual trust takes time to build. At this point in the AI race, we need to spend considerably less time trying to model our own institution's impact on the future, and considerably more time thinking about whether we're fostering unity or division.

**I joined Anthropic because I believed they would be seen as the** *adults in the room***when AGI came around.** I imagined that as its predictions came true, Anthropic would earn the trust of the rest of the industry and be uniquely positioned to bring people together around AI safety.

So much of what Anthropic predicted has actually come true, from faster-than-expected timelines to misalignment incidents to cyber misuse. It is truly awe-inspiring just how *spot-on* so many of Dario's predictions have been. And yet, rather than translating that foresight into goodwill and cooperation, I think Anthropic has managed to turn many of its most important peers into enemies. I now see this as a fairly natural consequence of the way Anthropic justifies its existence, but I was too involved in the “[hivemind](https://steve-yegge.medium.com/the-anthropic-hive-mind-d01f768f3d7b)” to appreciate it at the time.

I understand the historical reasons for Anthropic's distrust of its competitors, especially OpenAI. I too was genuinely scared by what I perceived to be a lack of concern about certain AI risks and a degree of carelessness in their actions. But in hindsight, I think I was also far too cynical about Sam. I now view many of the decisions I once attributed to bad intentions quite differently after hearing the other side of the story. More broadly, I’ve been pleasantly surprised by how much other players are realizing the enormity of the problem at hand, reallocating resources to safety, and calling for industry-wide regulation. I wish Anthropic were more inclined to celebrate this progress and reciprocate gestures of good faith, rather than ignore, downplay, or ascribe ulterior motives to them.

I don't think it's too late for Anthropic to become the institution I hoped it would be. My conversations with people at other labs have made me increasingly optimistic about the prospects for meaningful cooperation.

To my former colleagues at Anthropic: I would encourage you to spend more time getting to know the people at OpenAI. Go into those conversations assuming good intentions. Push internally for more collaboration between the labs, and for decisions that would help earn the trust of the other labs. **I would love to see Dario and Sam spend more time talking to one another, not just as leaders of competing institutions, but as two human beings who are in the extraordinary position of helping shape the future of humanity.**

Someone has to be willing to extend some degree of trust before they have complete assurance that it will be reciprocated. I had always hoped that Anthropic would be the company to do that.

I still have tremendous respect for the people I worked with at Anthropic. I hope that the company's remarkable foresight about AI can be matched by an equally remarkable generosity of spirit towards the other people trying to shape its future.

Shaya

Source: https://shayazarkesh.org/essays/the-paradox-of-competitive-altruism
