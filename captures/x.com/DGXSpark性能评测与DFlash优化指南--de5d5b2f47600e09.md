# Summary

本文探讨DGX Spark硬件性能。开发者分享DFlash推测解码与NVFP4量化优化方案，在数学与代码任务中单流可达百级token/s，高并发下吞吐量显著提升。用户实测创意写作增速有限，开发者澄清DFlash更擅长逻辑推理，并强调需使用官方Docker容器与启动指南。建议高并发选Gemma 4 26B，单流或代码选Qwen 3.6系列。正确配置是释放硬件极限的关键。

Source: https://x.com/spacetimeviking/status/2068623178142814569?s=12


---

### @JoelDeTeves (Joel - coffee/acc)

Are DGX Sparks worth owning at this point?

The limited memory bandwidth doesn't seem practical for production workloads

---

### @AgentSparko (AgentSparko 💥)

@JoelDeTeves The best research you can do is to spend a few hours reading through @SpaceTimeViking GH repos and see real results. 
For example Gemma 4 26B @ c=64 generates 2000 t/s
https://github.com/AEON-7/Gemma-4-26B-A4B-it-Uncensored-NVFP4

---

### @albustime (Akshobya)

@AgentSparko @JoelDeTeves @SpaceTimeViking Yes but the model is retarded. I dont want a fast retard i want a slow genius

---

### @AgentSparko (AgentSparko 💥)

@albustime @JoelDeTeves @SpaceTimeViking My message tried to show that DGX Spark speed is nowhere most people think (<10 t/s).
In agentic workflows models even smaller than 1B are useful if you use them just for tasks that they can handle.
If you want a model as a do it all Gemma 26B might not be it.

---

### @albustime (Akshobya)

@AgentSparko @JoelDeTeves @SpaceTimeViking Oh its pretty good for retarded tasks!
But idk about this version, mine is running 52 tok/s on a dgx spark.

---

### @AgentSparko (AgentSparko 💥)

@albustime @JoelDeTeves @SpaceTimeViking So you insulted AEON ( @SpaceTimeViking ) masterpiece work without even actually testing it or even reading his GitHub repo readme file after he spent days to create it and offer it to us for free ? His version is 3 times faster than yours and fully uncensored.

---

### @albustime (Akshobya)

1. Not trying to insult anyone mate, sorry it felt like that
2. So i checked my logs and turns out i dod benchmark the exact model on my spark and it was giving 33tok/s, so i wrong. But i dont see the path to getting 1000 t/s with this guy

Ive always been a fan of diffusion btw, but the model needs to be effective. 
I tested this one for writing 16 page storybooks for the kids and its not bad at that.

---

### @AgentSparko (AgentSparko 💥)

@albustime @JoelDeTeves @SpaceTimeViking This is not the diffusion model, this is DFlash and a lot of optimizations. To get the full speed implement the github repo with the optimized docker container. It`s not enought to use just the model alone on a generic install of vLLM.

---

### @albustime (Akshobya)

@AgentSparko @JoelDeTeves @SpaceTimeViking Totally right.
I’m running the benchmark on this guy now and also the qwen. 
I’m not going to expect 2000 tok/s but lets see if we get past 50 this time!

---

### @SpaceTimeViking (ÆON FORGE ✨)

2000 tok/s is with 64 concurrent on the Gemma 4 26B A4B Qwen is a different architecture and it is a bit slower but it's still going to be WAY faster than stock, as long as you follow my exact recipe and use my container. You need to make sure you use the latest available DFlash drafter for whatever model you use. The container I provide enables you to use maximum hardware capacity of the DGX Spark like the native hardware tensors supporting NVFP4 decoding.

---

### @albustime (Akshobya)

@SpaceTimeViking @AgentSparko @JoelDeTeves Results in, I’m getting 36 tok/s single on the gemma, which is worse than my last run of your model. Btw my tests are 500-word short stories.

I’m tired boss.

This was a couple nights ago. The concurrency is real:
https://x.com/albustime/status/2067119144302969334?s=46

> **Akshobya** (@albustime):
> Nice concurrency, Gemma about the same as Qwen 35b
>
> The Gemma model we're running is AEON-7/Gemma-4-26B-A4B-it-Uncensored-NVFP4, paired with a separate speculative-decoding draft model z-lab/gemma-4-26B-A4B-it-DFlash.
>
> I was hoping for more from Gemma
> ![image](https://pbs.twimg.com/media/HK_hLJrWYAA7XLc.png?name=orig)
>
>> **Akshobya** (@albustime):
>> My MTP test:
>> 1 DGX Spark will get you 422 tokens per second in aggregate for 16 concurrents, with a model that is frankly better than Qwopus.
>>
>> Qwen3.6-35B-A3B-NVFP4
>> with speculative decoding 
>>
>> Single agent at 57 ts is pretty good. I'm baselining 4 concurrents.
>> ![image](https://pbs.twimg.com/media/HK_cJ0JXcAAu5n8.png?name=orig)

---

### @SpaceTimeViking (ÆON FORGE ✨)

You need to benchmark coding, reasoning, math type prompts to see the benefit from DFlash, it's notoriously poor at getting prose and creative writing hits so you will hit near baseline, that's exactly what the benchmarks I shared on the model card page show. 

Are you loading everything with the quickstart guide I provdie that pulls down the right DFlash drafter and container?

---

### @albustime (Akshobya)

@SpaceTimeViking @AgentSparko @JoelDeTeves Qwen finished up at 13 tok/s

I’ll come back to this tomorrow night.
This hobby is going to kill me

---

### @SpaceTimeViking (ÆON FORGE ✨)

@albustime @AgentSparko @JoelDeTeves You’re using this guide? The one specifically for Qwen3,6 35B

https://github.com/AEON-7/Qwen3.6-35B-A3B-heretic-NVFP4-DFlash

---

### @SpaceTimeViking (ÆON FORGE ✨)

I litterally cleared everything on my DGX Spark, executed the exact quickstart on the guide, and got these results

Single stream Tok/s:
Math 153.1
Extraction 146.7
Reasoning 128
Coding 94.5
Prose 85
Natural Lang 71.9

c32 Concurrent tok/s:
Reasoning 768
Extraction 773
Math 735
Coding 673
Natural Lang 485
Prose 452

[video](https://video.twimg.com/amplify_video/2068564694965600256/vid/avc1/1080x1080/MZg_rCfLALJFwKFI.mp4?tag=28)

---

### @rikkarth (rikkarth)

@SpaceTimeViking @albustime @AgentSparko @JoelDeTeves Would you recommend this model over your Gemma4-26b ?

---

### @SpaceTimeViking (ÆON FORGE ✨)

It's going to be slightly slower, but has better coding benchmarks. It's a close call and will depend what you are using it for. It is MUCH slower at high concurrency so if you are running a swarm of agents the Gemma 4 26B A4B is probably still the right choice. For single agent or small concurrency numbers the Qwen3.6 35B would take the edge.

If you are after the best quality I would point you to the Qwen3.6 27B model, it's by far the best quality output for everything, but it will run slower (still fast enough for most people, and way faster than stock with my build)

https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
