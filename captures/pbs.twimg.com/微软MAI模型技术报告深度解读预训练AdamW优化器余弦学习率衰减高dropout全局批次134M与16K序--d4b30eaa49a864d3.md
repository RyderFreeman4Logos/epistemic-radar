# Summary

微软发布MAI模型技术报告，详细披露预训练与强化学习细节：采用AdamW优化器、余弦学习率衰减、高dropout率、全局批次134M、16K序列长度；RL阶段使用GRPO变体，引入长度惩罚、熵裁剪、无KL项；基础设施采用SGLang，能效提升40%，整体训练稳定无损失尖峰，报告以极高透明度呈现模型与性能协同设计及数据构建策略。

Source: https://pbs.twimg.com/media/HJ2qkm5XoAAtphu.png?name=orig


---

# @eliebakouch
**elie**

the training loss is beautiful, no spike at all, the dream of every people pre-training model aha

![image](https://pbs.twimg.com/media/HJ2qkm5XoAAtphu.png?name=orig)

---

pre-training learning recipe:

> AdamW with slightly different betas (usually we see 0.9, 0.95)
> weight decay of 0.1, but 0.01 on attention and 0.005 on embedding (funny that they just didn't remove it for embedding)
> learning rate decay to 10% with cosine schedule, they found that decaying to a lower value hurts post RL results (quite novel!)
> DROPOUT IS BACK (with a quite high value of 0.15!!!) they add this before residual
> they do a simple N(0,0.02) init (deepseek/kimi models use N(0,0.006)) except on pre residual proj where they scale down by the number of residual connections
> global batch of 134M (quite high as well but that make sense)

last point is from GPT-2 paper and i think it's one of the first times i've seen this again!!

![image](https://pbs.twimg.com/media/HJ2qnupWIAA_bHr.png?name=orig)

---

training sequence length is 16k which is quite high, they use EP=64 with zero2, and zero3 during long context extension (which is only 150B btw)

they do one schedule per phase iiuc and don't rewarm the lr between them

![image](https://pbs.twimg.com/media/HJ2qvlgWEAAObKq.png?name=orig)

---

some cool results on RMSNorm init impacting the contribution of attention at init (when random) and hence leading to small instabilities in the load balancing

![image](https://pbs.twimg.com/media/HJ2qy_jX0AA6V_s.png?name=orig)

---

here is the full precision scheme

![image](https://pbs.twimg.com/media/HJ2rHOGXgAADITE.jpg?name=orig)

---

here is open base model evaluated on their NLL bench 

i also understand better this post by @NandoDF aha https://x.com/NandoDF/status/2045239149100200132?s=20

> **Nando de Freitas** (@NandoDF):
> Your comments are absolutely correct. However, it depends on what you define as useful. Doing well on tasks that cover the 2500 topics could be useful. 
>
> Above all, reporting this for the base and post trained models would be super illuminating. I certainly would likely learn a lot from it 🤓

![image](https://pbs.twimg.com/media/HJ2rpOvW0AAG3mA.jpg?name=orig)

---

overview of all the system optimization they do

![image](https://pbs.twimg.com/media/HJ2scjcW8AAO7d3.jpg?name=orig)

---

tons of content on MFU optimization between different versions

the MFU value (if BF16?) is relatively low around 20% tho 😮

claude summarized it better than i could so here you go

![image](https://pbs.twimg.com/media/HJ2tbaAXEAA9IjT.jpg?name=orig)
![image](https://pbs.twimg.com/media/HJ2tbsxWgAANBnf.jpg?name=orig)

---

also just realized while going through the paper again to see if i missed smth but kinda crazy that they use tied weight embedding at this scale, not sure i understand this choice

![image](https://pbs.twimg.com/media/HJ2t0PyWAAAdzq4.jpg?name=orig)

---

the model/performance co design part is interesting but they doesn't seem to consider inference much here?

---

Less knowledgable about RL but will dump some info in a "less structured" way (as if it was structured before lol)

first, no synthetic data so no cold start phase, which is a very very important info to keep in mind

![image](https://pbs.twimg.com/media/HJ2uuFsW8AAO0_y.jpg?name=orig)

---

main differences in GRPO are:
> length penalty
> entropy-based outer clip
> no KL term (makes sense here since the model is not cold started)
> normalization is global instead of per response

![image](https://pbs.twimg.com/media/HJ2vlVEWUAAurJn.jpg?name=orig)

---

length penalty is very elegant and simple tbh

![image](https://pbs.twimg.com/media/HJ2v2AgWwAEmjq_.jpg?name=orig)

---

the entropy based clipping is pretty cool, it keeps the model's entropy around 0.3 which seems to be their sweet spot, but we add a pretty crucial HP here imo

![image](https://pbs.twimg.com/media/HJ2wBmQXAAAe4M0.jpg?name=orig)

---

they do difficulty filtering with a two stage pass rate

![image](https://pbs.twimg.com/media/HJ2xEkBXMAA5e7x.jpg?name=orig)

---

also some top p masking like in deepseek, not familiar with this so don't have much to add but doesn't seem super standard?

![image](https://pbs.twimg.com/media/HJ2xh36XAAAGO73.jpg?name=orig)

---

they do some rounds of RL -> self distillation SFT to recover -> RL iiuc, they claim this might be because of train/inference mismatch and do it less often when they fix it and use bf16

![image](https://pbs.twimg.com/media/HJ2xuABW8AABe9E.jpg?name=orig)

---

some of the best practices that they found. points 3/4 are very interesting imo and might be interesting for mid-training as well

see https://x.com/eliebakouch/status/2056511622529634703?s=20

> **elie** (@eliebakouch):
> when you do continual pre training at this scale on traces that look like RL rollouts, does it hurt RL if the mid training data is very similar to what you RL on? what if it's the same data but with different rollouts from another model?
>
> intuitively i'd say yes, same intuition as what minimax M1 found with SFT cold start/RL overlap, but does this change at ~T token scale?
> ![image](https://pbs.twimg.com/media/HIoyQy8WkAAjr1E.jpg?name=orig)

![image](https://pbs.twimg.com/media/HJ2y4a7XkAAaL9a.jpg?name=orig)

---

also not sure why they don't do OPD instead of SFT in the consolidation phase

![image](https://pbs.twimg.com/media/HJ2zvpcWQAEo6Af.jpg?name=orig)

---

a lot more on data curation/creation to bootstrap good reasoning without prior model

![image](https://pbs.twimg.com/media/HJ20HuCXwAAmSXs.jpg?name=orig)
![image](https://pbs.twimg.com/media/HJ20H7hXoAAimjm.jpg?name=orig)

---

microsoft uses SGlang wow

![image](https://pbs.twimg.com/media/HJ20cReX0AA6-Zh.jpg?name=orig)

---

good infra numbers about the final training run, love the transparency here

![image](https://pbs.twimg.com/media/HJ21Zh1WQAA_SDQ.jpg?name=orig)

---

will conclude by this, 40% higher throughput per Watt (or is it different from "rack power budget"?) is pretty impressive and bullish on microsoft chips

![image](https://pbs.twimg.com/media/HJ21q2JWUAANG2H.jpg?name=orig)

---

this was an insanely good read, i think this is the most detailed report i've read at this scale in some aspects. i really hope MAI continues releasing those tech reports, thanks a lot to the team for this gift 🥹
https://microsoft.ai/wp-content/uploads/2026/06/main_20260602_2.pdf#page=81.11

---

and if you're done with this thread and still want to read more about this report, pease take a look at the goat @stochasticchasm recap https://x.com/stochasticchasm/status/2061916808626815161?s=20

> **stochasm** (@stochasticchasm):
> okay live reading/reacting thread here, there's a ton to go through
> ![image](https://pbs.twimg.com/media/HJ1mWmMa8AAFq9P.jpg?name=orig)

---

@stochasticchasm and the one from @nrehiew_ 🐐 https://x.com/nrehiew_/status/2062025272749400392?s=20

> **wh** (@nrehiew_):
> This is my longest thread to date. I don't really do this but I think everyone should check it out/check the paper out.   
>
> The paper is really quite something
