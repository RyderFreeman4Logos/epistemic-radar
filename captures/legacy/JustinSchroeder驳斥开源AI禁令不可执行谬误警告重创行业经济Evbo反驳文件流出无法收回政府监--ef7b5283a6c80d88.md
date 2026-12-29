# Summary

Justin Schroeder驳斥开源AI禁令不可执行的谬误，指出政府只需禁止向公众提供服务即可生效，并警告禁令将重创行业与经济。Evbo反驳称文件一旦流出无法收回，且政府难以监控个人设备。Christian担忧算力成本过高将淘汰小型实验室。Evbo认为模型效率持续提升，政府限制代码是战略失误，只会激发民间变通方案。


---

### @jpschroeder (Justin Schroeder)

So many comments say an open-source AI ban wouldn’t be enforceable. That is wrong, but also completely misses the point.

1. Choke points. No one is going to lock you up for running Gemma 4 32B on your MacBook. But you’re not doing anything useful with those models anyway. Useful models require at least $50k in hardware to run. Most private individuals aren’t in the market for that. All the government needs to do is ban serving AI models to the public. Businesses are law-abiding. They will comply, despite not wanting to.

2. The labs. Chinese labs are the ones publishing all the open-source models — open weight, but that is a meaningless distinction for this topic. As soon as they are properly in the lead, this will stop. No one is going to pay billions of dollars to train frontier models and then turn around and give them away. They do that right now because it’s the only way to be competitive from behind. US companies aren’t going to run inference on Chinese platforms, so they give the models away. This keeps them relevant, caps the profit of US labs, builds a data pipeline for the inference they do get on their platforms, and gives them the users, market feedback, and infrastructure to compete. But when they are properly in the lead, I expect open models to come only from whoever is really losing at the time.

3. “They can’t ban files.” Another very common take that is very incorrect. There are a *lot* of “files” that are banned. Just think about it for two seconds. I’m sure you can come up with 10 examples, none of which I’ll mention here for obvious reasons.

4. Chilling effect. People and businesses are already scared of AI. You don’t need to entirely eradicate open source to virtually eliminate its effectiveness and halt its progress. You just need to “chill” it. Making moves to restrict large open-source models would do exactly that.

5. Dark data centers. Right now, data centers are being built as fast as possible, in large part to host open-source models. Imagine the effects of immediately, artificially truncating demand for that product. It would devastate the economy.

So, no, would a ban on open-source models prevent people from running some dinky little thing on their MacBook or a GPU? No. Do you think that’s what this is about? Don’t be a fool and think your 64GB of memory gives you AI freedom. It doesn’t.

A ban would crush the industry, crush the economy, and permanently damage this nascent industry.

> **Justin Schroeder** (@jpschroeder):
> THEY 👏 ARE 👏 GOING 👏 TO 👏 BAN 👏OPENSOURCE 👏 MODELS.
>
> You should be freaking out.

---

### @jawn_tweet (Evbo)

1. Have you heard of torrenting? Once the file is in the wild it can be shared in a multitude of ways. You can’t put the toothpaste back in the bottle

2. Game theory on both sides invoke open source model releases. China will release OSS AI Models to undercut America. America will do the same if the tables turn. It’s about controlling the ecosystem around the model, not the model itself (see Google and Qwen’s actual purpose for serving these models) 

3. How in the world will a government know if you have Qwen 4.2 9B running on your computer? Without massive surveillance resources, and to what end besides “well they want to ban it, because reasons”

---

### @jpschroeder (Justin Schroeder)

@jawn_tweet you didnt read my post did you

---

### @jawn_tweet (Evbo)

@jpschroeder I absolutely did, and looks like crushed your argument since you went ad hominem

---

### @christianships_ (Christian)

Compute is the restriction 

It will outprice us all out of frontier models 

Including our lovely 1T Parameter 2.7 or 825b parameter GLM 5.2 

Were cooked bro there is not getting the same inference running our hardware even at $60,000 cluster the big boy gpus with nvlink is just too crazy

---

### @jawn_tweet (Evbo)

Not necessarily. We went from Llama 3 70b which was basically ChatGPT 1.0 last year to Qwen 3.6 27b in 1 year (Sonnet 4.5 level). So it’s reasonable to assume LLM’s will continue become more efficient. We could have a 35B parameter model on Fable level in 1-2 years. Some variation of Moore’s Law may be in play here, don’t give up hope just because of current technical limitations

---

### @christianships_ (Christian)

Nah I get that but am I hope for the same thing but we must understand the difference of having enough memory for the 1 million context and on top of that a non quantized  model running at high TPS. There is just such a big difference of what enterprise level compute does compared to our home labs can do for us

---

### @jawn_tweet (Evbo)

@christianships_ @jpschroeder The point being it’s a losing battle for the government to try to restrict code. It emboldens the people to build workarounds that don’t need the government. It’s a losing play and a strategic blunder if the ilk we’ve come to expect from the Trump Administration
