# @mr_r0b0t
**mr-r0b0t**

Source: https://x.com/mr_r0b0t/status/2092980674869235816?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @AgentSparko (AgentSparko 💥)

- ID: `2092786692612628940`
- URL: https://x.com/AgentSparko/status/2092786692612628940

I'm just testing Qwen 3.8 Flash Next with the 51B n-gram table that stay on NVMe via mmap and let me show you how that looks for the GPU versus SSD usage.

I run it with Hermes and my first message took 7 minutes to answer because it had to also load the 70K tokens context and it switched like once a second in between using the GPU and the SSD. Afterwards the answer came after 1 minute and each additional tool use in Hermes (I set Hermes to show everything not just the final answers) takes 1-2 minutes.

I have made screenshots with the hardware stats during the context load that I will publish in this thread.

![image](https://pbs.twimg.com/media/HQsSYl9XcAAb3_W.jpg?name=orig)

> **Quoted reply chain (quote depth 1/20): @0xBakeer/2092709567503229015**
>
> #### Q1 @0xBakeer (0xBakeer)
>
> - ID: `2092709567503229015`
> - URL: https://x.com/0xBakeer/status/2092709567503229015
>
> Qwen3.8-Flash-Next on a single DGX Spark: up to 97 tok/s.
>
> 180B params in 128GB with the full 262k context, because 51B of them are an n-gram table that can sit on NVMe instead of in RAM.
>
> The 97 is editing a file you pasted in, where ngram speculation accepts 60-token spans. Prose is 22.
> http://github.com/0xBakeer/qwen38-flash-next-spark
>
> ![image](https://pbs.twimg.com/media/HQrMQlxXcAA4Ri1.jpg?name=orig)
>
>> **Quoted reply chain (quote depth 2/20): @0xBakeer/2092673033559286049**
>>
>> #### Q1 @0xBakeer (0xBakeer)
>>
>> - ID: `2092673033559286049`
>> - URL: https://x.com/0xBakeer/status/2092673033559286049
>>
>> It runs. Qwen3.8-Flash-Next on a single DGX Spark, day one.
>>
>> Unsloth Q4_K_XL, llama.cpp (unmerged PR), full 262k context. The 51B n-gram table stays on NVMe via mmap, only touched rows page in.
>>
>> ~22 tok/s decode, ~500-660 tok/s prefill. And the number I was worried about: barely 1-3 page faults per token, dropping as context grows. The SSD trick costs almost nothing.
>>
>> Decode falls only 13% from 226 to 19k prompt tokens. Long context is nearly free on this architecture.
>>
>> Numbers in the screenshot. Next: making it faster without touching quality.
>>
>> ![image](https://pbs.twimg.com/media/HQqrCCmXkAAM_jH.jpg?name=orig)
>>
>>> **Quoted reply chain (quote depth 3/20): @0xBakeer/2092644019830431817**
>>>
>>> #### Q1 @0xBakeer (0xBakeer)
>>>
>>> - ID: `2092644019830431817`
>>> - URL: https://x.com/0xBakeer/status/2092644019830431817
>>>
>>> Everyone is staring at the 6B active parameters of Qwen3.8-Flash-Next. The more interesting number is the 51B nobody talks about.
>>>
>>> Quick explainer, because this part of the architecture is genuinely clever.
>>>
>>> A normal LLM has one embedding table. Token comes in, gets mapped to one vector, done. That table is small compared to the rest of the model and nobody thinks about it.
>>>
>>> Flash-Next adds a second table. A massive one. On top of single tokens, it looks up short token sequences: the last 2-3 tokens as one unit. These are n-grams, and the model has learned representations for billions of them.
>>>
>>> Why does that help? Because language is full of chunks that always mean the same thing. “As far as”, “def init”, “on the other hand”. A normal model has to reconstruct the meaning of these phrases from scratch through its layers, every single time. Flash-Next just looks them up. Memorization instead of computation.
>>>
>>> That is a big part of how 6B active parameters compete with much larger models. The heavy lifting for common patterns was moved out of the transformer and into a dictionary.
>>>
>>> And here is the thing: it really is just a dictionary. 51B parameters, but structurally nothing more than rows of numbers indexed by a hash of the token sequence. No matmuls, no gradients flowing through deep layers at inference. Fetch a few rows per token, add them in, done.
>>>
>>> The related trick is called PLE, per-layer embeddings, where these lookups feed multiple layers instead of just the input. Same idea that shipped on phones with small on-device models. Now scaled up to 51B.
>>>
>>> Why I care: a lookup table has completely different hardware requirements than weights. Weights must sit in fast memory because you multiply with them constantly. A dictionary where you touch a few KB out of 51GB per token? That can live on an SSD and be paged in on demand.
>>>
>>> Which is exactly the angle that decides whether this model fits on 128GB unified memory machines. Working on that right now. More soon.
>>>
---

### T2 @AgentSparko (AgentSparko 💥)

- ID: `2092786757997580792`
- URL: https://x.com/AgentSparko/status/2092786757997580792

https://t.co/Pc9RjgP0Rq

![image](https://pbs.twimg.com/media/HQsSdKFWEAEM6ET.jpg?name=orig)

---

### T3 @AgentSparko (AgentSparko 💥)

- ID: `2092787647945007271`
- URL: https://x.com/AgentSparko/status/2092787647945007271

Here is during normal tool call work.
Look on the left side where you can see the small charts GPU vs SSD and you will see that at times it uses the n-gram and other times it just uses GPU.

![image](https://pbs.twimg.com/media/HQsSz7NXwAAJ_uy.jpg?name=orig)

---

### T4 @AgentSparko (AgentSparko 💥)

- ID: `2092789499839263082`
- URL: https://x.com/AgentSparko/status/2092789499839263082

The general speed feeling is that it's much slower than Qwen 3.8 27B on one DGX Spark that I run with SGLang repo and model quant published by @mr_r0b0t but Qwen3.8-Flash-Next is run now through llama.cpp and it is one of the first runtime config published so things should become much better in the near future.

---

### T5 @AgentSparko (AgentSparko 💥)

- ID: `2092803452082512221`
- URL: https://x.com/AgentSparko/status/2092803452082512221

@mr_r0b0t The most awkward thing is that your GPU and SSD work even when the model is not used at all. Never seen this before.
Look in the first image what my agent told me about what is the reason.

![image](https://pbs.twimg.com/media/HQshlt_WEAAYHeg.png?name=orig)

---

### T6 @AgentSparko (AgentSparko 💥)

- ID: `2092803663546757276`
- URL: https://x.com/AgentSparko/status/2092803663546757276

@mr_r0b0t This is while no one is using the model and at times the SSD traffic is very high.

![image](https://pbs.twimg.com/media/HQshr_XWQAAw9uv.jpg?name=orig)

---

### T7 @mr_r0b0t (mr-r0b0t)

- ID: `2092980674869235816`
- URL: https://x.com/mr_r0b0t/status/2092980674869235816

@AgentSparko working on a Qwen3.8-Next-NVFP4-W4A16 rn that I'm hoping might be a bit more performant for SM121 <3
