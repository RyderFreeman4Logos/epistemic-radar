# Summary

开发者讨论通过修改vLLM引擎在Snowflake Spark实例上运行DSV4 Flash与DSpark的推测解码实验。目前单流推理速度达约60 tok/s，支持200k上下文窗口。团队正优化接受率并测试GLM-5.2模型在编码工作流中的表现，计划开源代码并构建自动化测试框架。该实验展现了边缘AI推理性能突破的潜力。

Source: https://x.com/rafaelcaricio/status/2071226937389773026?s=12


---

### @thatcofffeeguy (The coffee guy)

Why are more people not excited about this other than @mr_r0b0t .
This is a game changer.

![image](https://pbs.twimg.com/media/HL3mww6WwAAp_nq.jpg?name=orig)

---

### @mr_r0b0t (mr-r0b0t)

Need some help from our friends at @vllm_project to move DSV4 Flash + DSpark forward 😁
Hit a OOM blocker last night, trying to get their custom implementation working! Seems like it should go when we get engine support. I lost patience before I loaded the draft head on node-3  which seems (for now) to be the most viable route. It's all tee'd up for when we get engine support tho, I saw the PR so it's probably not far off 👀

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project I can share my experiments. 🧪 So you can point your agent and have a good starting point.

---

### @mr_r0b0t (mr-r0b0t)

@rafaelcaricio @thatcofffeeguy @vllm_project I'm hours deep into this one 😁
Did you get the draft model going? Definitely share if so! Might try the framework with a smaller model in a bit just for kicks!

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project Yes, I’m running on two Sparks and trying to optimize for single stream decoding inference. Currently at ~60 tok/s single stream.

---

### @mr_r0b0t (mr-r0b0t)

@rafaelcaricio @thatcofffeeguy @vllm_project 🔥🔥🔥🔥
That's awesome!!! Quite interested in how you squeezed it all 🤩
How's it holding up under context?

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project I need to text under higher context. All my tests are on 200k ctx window which for me is the minimum usable.

![image](https://pbs.twimg.com/media/HL5tSy7WcAAbOvb.jpg?name=orig)

---

### @mr_r0b0t (mr-r0b0t)

Congrats on getting it going! That's the first step 🤩
Glad I asked about the window, lowering to 200k was the next lever I was gonna pull!
Mid to high 60s seems like a decent acceptance rate, it will be really interesting to see if it can maintain out to 200k!
Assuming this uses their documented pytorch implementation or did you modify an engine?
Great work either way!!!

---

### @rafaelcaricio (rafaelcaricio)

I modified the vLLM engine. Honestly, I’m doing this as a “game” to exercise my “create loops” mindset. If it works, great.. but if it fails, I learn something new. But it does seem to work. And if, it takes to use a snowflake fork of vLLM for myself for a while until upstream catches up, be it. 😊

Also, it does seem to colapse the acceptance rate when using real coding session. But still, very snappy as prefill is very good on the Sparks.

I will commit the code I have soon. I just need to get to my laptop. I have been doing all steering and review from my phone 😅

---

### @mr_r0b0t (mr-r0b0t)

@rafaelcaricio @thatcofffeeguy @vllm_project 🏆🏆🏆🏆🏆
Collapsing acceptance rate comes with the spec decode territory! I was sitting here guessing you had modified an engine, the pytorch seemed like it wasn't gonna fit even at 200k 😁
Thanks for sharing! This is excellent work, perhaps even a world first 🥇

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project I will build a harness so the model can measure itself the next optimization cycle. Let’s go!! 🙌

![image](https://pbs.twimg.com/media/HL52o5PW4AAdbAK.jpg?name=orig)

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project btw, this is GLM-5.2 model in the claude code harness. I keep bouncing between my Z-AI Coding plan and Codex for this work. 🤭 if hit limits, then switch models

---

### @mr_r0b0t (mr-r0b0t)

@rafaelcaricio @thatcofffeeguy @vllm_project I do something very similar!
Hoping GLM got enough funds to buy some more servers! Seems like the service has been less spotty as of late though? Maybe that's just wishful thinking 🤓

---

### @rafaelcaricio (rafaelcaricio)

@mr_r0b0t @thatcofffeeguy @vllm_project I only experienced one issue with their service earlier today. But overall no issues, 🤞
