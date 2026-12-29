# Summary

Sakana AI发布Fugu多智能体编排系统，通过单API接口动态调度模型池，性能媲美Fable与Mythos，有效规避出口管制风险。系统在自主机器学习、金融预测、盲棋对弈、CAD设计及古籍排版等场景中表现卓越，展现强大的长程推理与空间逻辑能力。Fugu以多智能体协作替代单一模型，为组织提供具备韧性与主权的AI基础设施新范式。

Source: https://x.com/sakanaailabs/status/2069265784250290234?s=12


---

# @SakanaAILabs
**Sakana AI**

Introducing Sakana Fugu: A full multi-agent orchestration system accessible via a single model API.

Our ‘Fugu Ultra’ model matches the performance of Fable and Mythos, delivering frontier capability without the risk of export controls.

Try it: https://sakana.ai/fugu 🐡

---

Fugu stands shoulder-to-shoulder with leading models like Fable and Mythos across the industry's most rigorous engineering, scientific, and reasoning benchmarks.

Read the full blog: https://sakana.ai/fugu-release

Beyond Bigger Models: Why are Orchestration Models the Next Frontier

Progress in AI has been driven largely by giant, monolithic models. But the most powerful systems of the future will be collaborative ecosystems.

Today, this orchestration is no longer just a technical optimization. It has become a geopolitical and operational imperative.

For an organization or a nation, relying on a single company's model for critical infrastructure, finance, or governance is a material vulnerability. This risk is no longer a hypothetical possibility, but a reality.

As we have seen with recent export controls imposed on models like Fable and Mythos, access can disappear overnight.

Collective intelligence is the practical hedge against this concentration of power. Because Fugu orchestrates an underlying pool of swappable agents, it simply routes around vendor restrictions.

By orchestrating the world’s models, we are delivering the resilient blueprint required for true AI sovereignty.

![image](https://pbs.twimg.com/media/HLYTDMMaEAAEVZj.jpg?name=orig)

---

How does it work?

Sakana Fugu is itself an LLM, trained to call various LLMs in an agent pool, including instances of itself recursively. Fugu dynamically orchestrates the world's best models to tackle complex, multi-step tasks.

As shown in this figure, Fugu is a multi-agent system that behaves like a single model. You send a request to one endpoint, and Fugu decides how to handle it internally.

Fugu manages model selection, delegation, verification, and synthesis automatically. It solves tasks directly when that is enough, or coordinates a team of expert models when a problem calls for more. The complexity of a multi-agent system never reaches your code.

At launch, Sakana Fugu comes in two models accessed via a single OpenAI-compatible API:

• Fugu balances strong performance with low latency for everyday work. It fits naturally into tools like Codex for coding, as well as chatbots and interactive services. You can also opt specific agents out of its pool for data compliance.

• Fugu Ultra is our flagship model tuned for maximum answer quality on hard, multi-step problems. It coordinates a deeper pool of expert agents for demanding work like AI research, cybersecurity analysis, and patent investigations.

![image](https://pbs.twimg.com/media/HLYTUWxawAAEJN-.png?name=orig)

---

Benchmarks tell only part of the story.

Fugu’s real value shows up in long, messy, real-world workflows. During our beta with 500 users, we saw Fugu Ultra drive meaningful progress in fully automated tasks from data science to complete cybersecurity assessments.

Our early users saw Fugu explore, interpret failures, and sustain progress with almost zero human intervention. The feedback has been incredible. Here is what they are saying:

![image](https://pbs.twimg.com/media/HLbYYrua8AAmgJH.jpg?name=orig)

---

Use Case 1: Autonomous ML Research

Can an AI autonomously improve another AI’s training recipe?

We tasked Fugu Ultra with improving a small GPT model using AutoResearch. Over 14 hours on a single H100 GPU, Fugu ran > 100 experiments. It iteratively edited the training code, ran tests, and kept any changes that successfully lowered the validation error rate.

Watch the animation. The callouts track every time Fugu Ultra autonomously discovered a new improvement across batch size, model depth, learning rates, and optimizer settings.

We pitted Fugu against three frontier models (Gemini 3.1 Pro, Opus 4.8, and GPT 5.5). To keep the focus purely on agentic behavior rather than brand wars, we anonymized them as Models A, B, and C.

The Results:

• Fugu Ultra (bold red) finished with the best mean performance (0.9774).
• Fugu Ultra also achieved the best single run of the entire experiment (0.9748), leading every single baseline.

For long horizon, agentic ML research, using Fugu to dynamically orchestrate a pool of strong models significantly outperforms relying on any individual monolithic model.

---

Use Case 2: Financial Time Series Prediction

Can an AI agent navigate sequential, no-look-ahead market decisions?

Just for fun, we tested Fugu Ultra on 50 weeks of historical data for an anonymized equity (STOCK_X). Starting with $10,000, the agent processes weekly market data (prices, volume, moving averages, volatility) and decides whether to buy, hold, or sell.

After each action, the next week's price is revealed. The model must adapt purely from feedback, without ever seeing the future.

The Results across five identical 50-week runs:

• Fugu Ultra grew the portfolio to $11,943.22 (a +19.43% mean return).
• The other frontier models (Models A, B, and C) all capped out at less than a +15% return.

(Mandatory disclaimer: Past performance does not guarantee future results, and results may not transfer to other assets, time periods, or live markets.)

---

Use Case 3: One-Shot Blindfold Chess

Can an AI hold an entire game state in memory without drifting?

To test Fugu Ultra’s persona stability and sustained memory, we had it play 4 back-to-back games of blindfold chess. Every model played the same way: no board shown, requiring them to hold the full game state entirely in memory.

We matched Fugu Ultra against 3 leading frontier models and a 2100-Elo Stockfish engine.

The Results: Fugu Ultra outplayed all 4 opponents. Where the other models eventually drifted or lost track of the board state, Fugu remained accurate, ending every single game in checkmate.

Watch the full sequence below to see Fugu capitalize the moment the other models slip.

[video](https://video.twimg.com/amplify_video/2069087912315236352/vid/avc1/1920x1080/tp1Rtombmo3Qoe21.mp4?tag=28)

---

Use Case 4: Computer Aided Design of Mechanical Iris

Can an AI generate precise, functional mechanical designs?

We tasked Fugu Ultra with creating a mechanical iris in CAD, similar to a camera aperture where multiple blades must move together to cleanly open and close a central hole.

Watch the animation below. We show both the detailed CAD and a simplified structural view for Fugu and the three frontier baselines.

The Results:

• Fugu Ultra generated a highly functional design. The blades rotate correctly around outer pins to fully open and close the aperture.
• Models A, B, and C failed the physical logic, resulting in gaps, weak linkages, and incomplete closure.

When a task demands exact spatial precision and structural reasoning, relying on a single model is simply not enough.

---

Use Case 5: Rubik’s Cube Solver

Can an AI write complex algorithmic solvers from scratch?

We tasked Fugu Ultra and three frontier models with writing a Rubik’s Cube solver in pure Python from a single prompt. No off-the-shelf solving libraries were allowed. We then ran the resulting programs locally on 300 randomly scrambled cubes.

In this example, Fugu Ultra’s solver reaches the goal in 19 moves compared to Model A (best of the three models)’s 21 moves.

The Results:

• Fugu Ultra and Model A generated solvers that successfully ran and solved all 300 cubes.
• Models B and C shipped sophisticated-looking code that completely crashed on execution (0/300).
• Fugu Ultra was strictly more efficient, averaging 19.72 moves versus Model A’s 19.76, and never requiring a single move more than Model A across all 300 scrambles.

For code generation that actually executes and optimizes for efficiency, dynamically orchestrating multiple agents beats relying on a single monolithic model.

---

Use Case 6: Classical Japanese Kana Reading Order

It would not be a Sakana AI launch without a uniquely Japanese challenge. Can an AI decipher the chaotic layout of a 400-year-old letter?

We tested whether the models could recover the reading order of "scattered writing" (chirashigaki) in a letter from 1610. This letter is held by the Keio Institute of Oriental Classics. Given character bounding boxes and a rough set of rules, the models had to write code to predict the exact order the characters should be read.

In the clip below, the green line is the expert ground truth. The red line is the AI’s prediction.

The Results:

• Fugu Ultra achieved a 0.80 accuracy score, tracing the highly complex path almost exactly.
• Models A and B scored a dismal 0.24, jumping wildly and incorrectly all over the page.
• Model C failed to produce a working predictor at all.

You might not decode 17th-century calligraphy every day, but this proves Fugu’s unparalleled ability to handle extreme spatial reasoning and completely novel, non-linear logic.
