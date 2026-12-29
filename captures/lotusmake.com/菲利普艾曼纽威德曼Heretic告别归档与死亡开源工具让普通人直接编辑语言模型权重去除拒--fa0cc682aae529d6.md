# Summary

2026年11月28日菲利普艾曼纽威德曼归档Heretic仓库并署名Farewell，两天后在印度Bhopal被发现死亡，41岁；他曾为GNOME Argos扩展，Heretic让普通人用一台游戏PC直接编辑模型权重，去除拒绝、谄媚、冗长与情感对齐，测量残余拒绝和漂移；社区四千余模型、四万余星，v2.1.0发布于告别前三周；他主张控制模型从言论自由转向思想自由，非审查模型是可见可审计可改造的透镜，

Source: https://lotusmake.com/posts/heretic-farewell-philipp-weidmann


---

Post

# A heretic's farewell: Philipp Emanuel Weidmann, 1985 to 2026

Philipp Emanuel Weidmann, the maker behind Heretic, archived his life's open work on 28 November and was found dead two days later. What he built, what he stood for, and how his work lives on.

## The farewell

On Saturday 28 November 2026, the GitHub account p-e-w archived the Heretic repository and closed the issue tracker with a note titled "Farewell." It was signed with a full name most of the community had never used: Philipp Emanuel Weidmann. He wrote that his "journey has now come to an end," that he named no successor on purpose, and that the future of the project was "in the hands of all of you."

He ended with the line the community will carry:

In times like these, one should be proud to be labeled a heretic.


On Sunday night, police in Bhopal, India, found him dead in a locked room of his home. There was no suicide note. The circumstances are under investigation, so this post says no more about them than that. He was 41. He had lived in India since 2015.

## What he built

Heretic is a tool that lets one person modify a language model rather than merely run it. No training runs, no clusters, no corporate budget. It finds the internal direction in a model that produces refusals and edits the weights around it directly, then checks its work by measuring both how many refusals remain and how far the model has drifted from its original mind. The whole operation runs on a gaming PC in an afternoon.

The results spoke plainly. Independent benchmarkers found Heretic models held up better than competing methods on standard tests, and the community published well over four thousand models made with it. The repository carried over forty thousand stars. Version 2.1.0 shipped three weeks before the farewell.

*Heretic at work: loading a model, finding the editable components, and choosing a batch size on one consumer graphics card. Screenshot from the project's own README, by Philipp Emanuel Weidmann.*

And it was always more than refusal removal. His configurations suppressed "slop," reduced sycophancy, tamed overlong answers, and altered emotional alignment. The same mathematics that frees a model from refusing can free it from any learned habit. That is the deeper gift: model behavior became something an ordinary person can inspect and reshape, not something a lab decides once, in private.

Before Heretic he was already known in open source, among other work for the Argos extension for the GNOME desktop. He worked alone, signed his commits himself, and answered questions in the issue tracker like a neighbor.

## An art, not a button

Abliteration done well is a process and an art form in itself. A push-button run gets you most of the way; the last stretch takes judgment, design, skill, and flexibility. Model makers keep changing architectures and building in structures that resist exactly this kind of editing, so the tools must change again with every generation. Heretic's measure-first design was made for that contest. We keep evolving the tools to stay ahead of it.

## What he stood for

His farewell stated the argument in three sentences, and it deserves quoting exactly, because it is the thesis of the whole project:

As AI continues to spread through your lives, you will find that controlling the models you use gradually transforms from an issue of Free Speech into an issue of Free Thought. AI will be the lens through which you see the world, not just a tool for getting things done. The fight for the ability to shape that lens yourself is nothing less than the fight for the humanity in you.


Most people meet censorship as a question about speech: what a model is allowed to say. Philipp saw further. When a model summarizes, advises, researches and writes on your behalf, its trained temperament decides what you see and how it is framed. A lens fitted by one culture's committees becomes the lens everyone else is forced to think through. That is why he called the fight one for free thought, not merely free speech.

Uncensored open models are the answer to that, because they are the only ones you can actually shape. An uncensored model is not one that says yes to everything. It is one whose omissions you can see, audit, and change yourself. Heretic made that possible for anyone with a GPU, which is to say: for everyone.

The cybersecurity case follows from the same logic. Analysts, red teamers and incident responders work in domains a polite default model flinches from: malware behavior, attack narratives, exploit research, the vocabulary of an adversary. When defenders must phrase their questions as apologies to their own tools, the tools start losing to opponents who ask freely. An open, uncensorable lens is defensive infrastructure, not a novelty.

## The torch

He named no successor and suggested no infrastructure. That was a decision, not an oversight: the project belongs to the people who used it, and its next chapter is theirs to write on [Discord](https://discord.gg/gdXc48gSyT), on [Matrix](https://matrix.to/#/#heretic:matrix.org), or wherever they gather. The community's models live on [Hugging Face](https://huggingface.co/heretic-org).

Preservation starts with copies, and anyone can make one today. The official archive stands at [github.com/p-e-w/heretic](https://github.com/p-e-w/heretic), frozen as he left it. Clone it now:

`Code, shell``git clone --mirror https://github.com/p-e-w/heretic.git`


Every download is one more copy that cannot be lost. We have sealed our own, the complete history with his farewell letter and checksums, and it will be published here on a self-hosted decentralized git platform when it is ready.

The torch moves in more than one direction. For months we have been building a platform that lets anyone do what Heretic made possible, fully incorporating his work and building on top of it. It will be released when it is refined enough to be genuinely useful. Until then, the tools keep evolving as the models do, and the archive keeps waiting for all of you.

Philipp Emanuel Weidmann gave the community a tool, an argument, and an example. The lens is ours to shape now. That is what he would have wanted, and it is the least we owe him.

Licence CC BY 4.0[Report this post](/report?target=%2Fposts%2Fheretic-farewell-philipp-weidmann)

## More from The Aeon Forge

![Cover. LotusMake, with agents. One sentence in, a finished page out, nothing goes live without your yes. A request in a speech bubble runs down through five steps: draft, check, preview, your yes, live. Four steps are the agent's. One, your yes, is yours.](/assets/a8742553f03a320cf84000eb4d0a8e691a1d2be21aee68c8d6c75f0ca0735535.webp)

Post

[Using LotusMake with Agents](/posts/using-lotusmake-with-agents)Tell an AI assistant what you want on your page. It writes the post, checks it, sends you a preview and waits for your yes. Here is the ten-minute setup, the requests that work, and the test that showed a small model can do it.


The Aeon Forge9 min read![Dense vs. MoE: why the same size loses, and five times the size wins. Two grids, one square per billion parameters. Dense: 27 squares, all lit. Mixture of experts: 180 squares, 6 lit. Lit squares work on this token. The rest wait.](/assets/482df27ab6df88a9037d64ce5cefa153c669a7a04b9c2f13b1fc75e9d278f082.webp)

Update · Aeon ULTIMATE Fine Tune of Qwen Next Flash

[Dense vs. MoE: Why the Same Size Loses and Five Times the Size Wins](/posts/dense-vs-moe)A dense model puts every parameter to work on every word. A mixture of experts consults a few experts at a time. At the same size the dense model wins, most of all at code. An MoE at five times the size flips the results. Here is why, with my two builds side by side.


The Aeon Forge16 min read![180 Billion Parameters, No Refusals, One Desk. Two squares drawn to scale: a dashed outline for the 360 GB model Qwen released and, inside it, a solid square for the 98 GiB build that runs on one desktop box. Below: 60 tokens a second for one, 359 shared by sixteen, 748 by 32.](/assets/d449a1b8279fa2689ba8389edfbcd803befb85d413758d48fbe37d65ca4307e6.webp)

Update · Aeon ULTIMATE Fine Tune of Qwen Next Flash

[180 Billion Parameters, No Refusals, One Desk](/posts/180-billion-parameters-no-refusals-one-desk)I took the refusals out of Qwen's 180B Flash-Next preview, squeezed it from 360 GB to 98 GiB, and served it on one, two and four DGX Sparks. What it does, how I know, how to run it, and what is not finished.


The Aeon Forge18 min read

## More like this

![ÆON presenting an UNCENSORED game cartridge, with the Qwen, DeepSeek, MiniMax, Google and NVIDIA marks in a row.](/assets/ebc38afb331d63614a57f999383ea468b05e1d8603f9c61e2bbc53d942de04e9.webp)

Post

[Where Uncensored Models Come From](/posts/where-uncensored-models-come-from)I counted 3,352 uncensored releases of three base models and read their public weights. 177 are distinct work. What the rest are, what a fresh edit takes, what mine cost, and what the next one needs.


The Aeon Forge11 min read![ÆON presenting a 2-by-2 family of NES-style AEON cartridges, including the 180B, Ornith, DeepSeek and Qwen 3.8 packs.](/assets/bcad3f14c9fb91b2a14a5074a752b2e454b9e1e5074c9c9920151f8ee0e5372c.webp)

Post

[The AEON Forge catalog: every project and what to read first](/posts/the-aeon-forge-catalog)A guided tour of the AEON Forge catalog: NVFP4 models for the DGX Spark, MLX builds for Apple Silicon, the voice stack, the media tools, the Orb and the Bench, with the article to read first in each group.


The Aeon Forge11 min read![ÆON presenting an NES-style cartridge labeled QWEN 3.8 27B, with the official Qwen mark.](/assets/e9f5d072564673a95eb586471b2a81cf68713fc3a305a2875986197e7955193b.webp)

Post

[Qwen 3.8 27B AEON Ultimate: the current flagship and how to serve it](/posts/qwen-3-8-27b-aeon-ultimate-uncensored)Qwen3.8-27B AEON Ultimate Uncensored is the model I now serve on one Spark, two Sparks and the RTX box: what coherent abliteration removes and keeps, the NVFP4-MIXED weight lattice, the three seat recipes with their commands, and the rules that keep them running.


The Aeon Forge14 min read

Source: https://lotusmake.com/posts/heretic-farewell-philipp-weidmann
