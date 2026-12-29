# Summary

本文介绍专为苹果硅芯片优化的Qwen3.6-27B-AEON无审查本地AI模型。提供8位高保真与FP4高速版本，最低仅需17GB内存。模型彻底去除审查机制，提升代码编写与多模态处理能力。针对Hermes框架中工具调用过度思考的问题，作者建议检查解析器配置、添加身份提示词或切换位深，并推荐借助外部Agent辅助调试，为本地AI部署提供实用指南。

Source: https://x.com/spacetimeviking/status/2069479450459173180?s=12


---

### @SpaceTimeViking (ÆON FORGE ✨)

Go get it! Validated and fully uploaded ready to run on Apple Silicon!

https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX

Follow the QuickStart guide, or point your AI agent of choice at the Agents.md to set it up for you.

MLX 8-bit for highest fidelity
MLX FP4 for highest speed and good fidelity (Runs on as little as 24GB unified memory systems consuming ~17GB of memory when running)

> **ÆON FORGE ✨** (@SpaceTimeViking):
> Apple Silicon owners rejoice! MLX Qwen3.6-27B-AEON-ULTIMATE Models are uploading NOW!
>
> Unlock your local AI powers with a truly brilliant and uncensored model that will never refuse. Removal of censorship also unlocks some capabilities by removing censorship overhead. It's in a class of it's own and great at writing code but also handles multimodal input. 
>
> https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-MLX
> ![image](https://pbs.twimg.com/media/HLevtc2WoAAduD4.png?name=orig)

---

### @dfossier (Derek Fossier)

I put this into my hermes harness last night and it only thought about making tool call.  I turned off thinking mode and it still only thought about making tool calls.  I don't know if I'm doing something terribly wrong but this was a big fat failure for me.  I'm using a heretic qwen 27b model to great success.

---

### @SpaceTimeViking (ÆON FORGE ✨)

@dfossier sounds like it could be a setting on the Hermes side, like a tool calling parser or tool calling configuration that works properly with the model.

---

### @dfossier (Derek Fossier)

@SpaceTimeViking @Teknium @sudoingX any idea?

---

### @SpaceTimeViking (ÆON FORGE ✨)

Did you try the 8-bit one and see if it’s any  different.

Sometimes it helps to add some primers in the soul or identity “Do not think about commands just execute them” along with other guidance instructions. You can also use Hermes native settings to penalize overthinking and again make sure the tool calling parsers are setup right along with the right aliases for the model.

I recommend tshooting with another outside agent, can be very helpful.
