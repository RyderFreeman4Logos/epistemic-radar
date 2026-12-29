# Summary

本文复盘Leopold Aschenbrenner两年前发布的《Situational Awareness》预测。作者利用Claude和Gemini构建实时记分卡，评估其关于2027年实现AGI、算力集群及中美AI军备竞赛等预测。结果显示：开源模型衰退预测错误，DeepSeek和Qwen仅落后前沿3-6个月；AI收入预测偏差较小；中美竞赛动态证据不足，中国缺乏前沿实验室和自研芯片，政府政策更侧重扶

Source: https://agiscorecard.com


---

AI revenue is his clearest miss: he predicted $100B run rate by mid-2026, and the best is $60B.



Honestly being off by less than a factor of 2 doesn't seem that bad, especially since it's not yet April.

AI revenue is his clearest miss: he predicted $100B run rate by mid-2026, and the best is $60B.



Honestly being off by less than a factor of 2 doesn't seem that bad, especially since it's not yet April.

True, the 3.5 rating seems a bit harsh! I just tweaked the wording that you quoted directly

Inspired by this post (and the one-year retrospective Rasool linked), I built a continuously-updated version: a live scorecard grading each prediction as evidence comes in — [https://agiscorecard.com](https://agiscorecard.com)

Current tally: 3 on track (capability trajectory, scaling pace, capex), 1 graded wrong (open-source fading — DeepSeek V4 and Qwen are now ~3-6 months behind the frontier), 2 still open (AGI-by-2027, The Project). It also puts his 2027 side-by-side with Metaculus, Samotsvety, Hassabis, and the academic survey median.

Reading the thread here, the open-source verdict seems to be the most contested one — huw and JoshYou make points cutting both ways. I'd genuinely welcome pushback on any grading; the whole thing only works if the verdicts survive scrutiny.

Given how specific his predictions were, I think he did pretty darn well really for 2 years ago. Besides perhaps the important China race dynamic [@huw](https://forum.effectivealtruism.org/users/huw?mention=user) bought up which was a central part of his thesis.

Anthropic revenue is actually [about $20B](https://www.bloomberg.com/news/articles/2026-03-03/anthropic-nears-20-billion-revenue-run-rate-amid-pentagon-feud?embedded-checkout=true) I believe.

[A one year review](https://www.lesswrong.com/posts/EGGruXRxGQx6RQt8x) (published June 2025)

Oh, nice, I hadn't seen that, thank you!

Looks more careful/thorough.

In June 2024, Leopold Aschenbrenner published [Situational Awareness](https://situational-awareness.ai/), a 165-page essay predicting AGI by 2027, trillion-dollar compute clusters, an inevitable US/China AI arms race, and a world not remotely prepared. It was influential on many people's thinking about AI timelines and risks, including my own.

It's now almost two years later. I was curious: how have the predictions actually held up?


I got Claude to go through the essay's key claims and check each against the best available evidence as of March 2026. The substantive analysis is Claude's (plus 2 rounds of red-teaming by Gemini) drawing on web search results and the original piece. I just provided the prompts, the framing, and iterated on the presentation over several rounds.

The result is an [interactive artifact](https://claude.ai/public/artifacts/be065e22-164f-4157-9b66-b1a31b4541c4) that lets you explore each prediction theme, with charts, tables, sources, and an analysis section at the end.


If you disagree with specific assessments, or know of more thorough analyses of SA's track record that I should link to, I'd welcome that in the comments!



The artifact has three main sections.

**1. "At a glance"** gives a visual summary across five tabs: how fast inputs are arriving vs his predictions, how outputs/capabilities compare, how the US/China competition is playing out, whether we're prepared, and overall prediction accuracy scores.

**2. "The evidence in detail"** breaks things down theme by theme, with expandable cards showing his prediction, the current reality, supporting charts/tables, and clickable sources.

**3. "Analysis: how should you update?"** draws out four implications from the scorecard findings for people who anchored on SA's framework.

Hmm. Not a super well-thought out take here, but it seems to me that Situational Awareness’ biggest crux is around whether an arms race dynamic would develop between the U.S. and China, and he lays out a few specific ways in which that might happen.

I don’t see any evidence of such an arms race taking place. China don’t have any frontier labs, only labs which distill other models. They haven’t yet produced a capable chip and seem at least a few years to half a decade off (much slower than Aschenbrenner’s predictions). They haven’t waged a state-sponsored cyberattack to steal model weights or algorithmic secrets—but I suppose you could argue it’s cheaper and easier to just distill in the short term?

In fact, given the ease of distillation and the proliferation of open-source models, it might be more reasonable to argue that such an arms race may not even occur, because it will be cheap and easy to access intelligence.

Separately, here's Claude's direct reply to your specific points in case you're curious (sorry I don't enough of a developed inside view take to respond myself!):

This thread is exactly the kind of scrutiny I was hoping for — I graded "open-source fades" as his clearest miss on a live scorecard I built (https://agiscorecard.com), but your point about distillation muddying the picture makes me wonder if "wrong" is too strong vs "right mechanism, wrong conclusion." Curious where you'd land.

Chinese companies look a lot more competitive in AI than they did when Situational Awareness was published, even when accounting for the likely impacts of distillation, which I think counts somewhat towards his thesis. But there is little or no evidence of a scaling-pilled AI push from China. My impression is that overall capex/funding for Chinese AI is pretty tiny compared to for the US and state support/industrial policy for AI or semiconductors doesn't look like a big deal though I don't have the full numbers on hand. And if anything the Chinese government is getting in the way of Chinese AI companies by discouraging/delaying Nvidia H200 imports, treating AI chips as a normal industry where helping to build up the national champion Huawei is more important than racing to near-term AGI.

I mostly agree, though it's not obvious to me that we ought to have sufficient evidence by now re: espionage.

Thanks for reviewing and raising this! You're right that the US/China dynamics are central to Situational Awareness's thesis and we underemphasised them. We've now added a dedicated China/US section with its own tab and three expandable cards, evaluating his specific sub-predictions on infrastructure (7nm chips, power, Middle East), algorithms and open source, and strategic dynamics. Would value your review of the updated version if you have time!