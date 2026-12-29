# Summary

Liquid AI发布全新轻量模型LFM2.5-230M，仅含2.3亿参数，专为CPU、NPU及GPU优化。该模型在三星S25 Ultra和树莓派5上解码速度极快，在指令遵循、数据提取和工具调用方面表现优于体积翻倍的传统模型。支持多平台部署，已实现在Unitree G1机器人上的端侧智能体任务规划，非常适合手机、机器人及物联网设备的轻量级自动化与大规模数据提取流水线。

Source: https://x.com/liquidai/status/2070148272119792069?s=12


---

# @liquidai
**Liquid AI**

Introducing LFM2.5-230M: our smallest model yet, built to run fast anywhere (CPUs, NPUs, and GPUs) to enable agentic tasks on phones, robots, home and network automation devices. 

> 230M parameters, built on the LFM2 architecture
> Pre-trained on 19T tokens, with a 32K context extension
> Post-trained with distillation from LFM2.5-350M
> 213 tok/s decode speed on Galaxy S25 Ultra (CPU)
> 42 tok/s on a Raspberry Pi 5 (CPU) 
> Competes with and often beats models more than twice its size on instruction following, data extraction, and tool use.
> use it for large-scale data extraction pipelines or lightweight on-device agentic workloads.

🧵

![image](https://pbs.twimg.com/media/HLqkwzcWQAAMuIh.jpg?name=orig)

---

CPU Performance: LFM2.5-230M is considerably faster than similar-sized attention-based and hybrid models. On a @raspberry Pi 5 and a @Qualcomm Snapdragon Gen4 (@Samsung Galaxy S25 Ultra), it delivers the highest prefill and decode throughput in its class while keeping the smallest memory footprint. It is available today on all platforms:

> llama.cpp (GGUF) for edge
> MLX for Apple Silicon
> vLLM and SGLang for GPU serving
> ONNX for cross-platform

(2/n)

![image](https://pbs.twimg.com/media/HLqkxHDXgAA7K_O.jpg?name=orig)

---

As an early look at ongoing work, we deployed LFM2.5-230M on a Unitree G1, running entirely on-device on its onboard @nvidia Jetson Orin.

The model acts as a skill-selection layer, taking in natural-language instructions and decomposing them into sequences of tool calls.

After a quick fine-tune, "Hold still for 2s, walk forward at 1 m/s for 3 m, hold a one-leg kneel for 5s, walk back at 0.5 m/s for 3 m" becomes a structured multi-step plan automatically.

(3/n)

[video](https://video.twimg.com/amplify_video/2070148147699937280/vid/avc1/1080x1920/HQhCddC53hqOTX_w.mp4?tag=28)

---

GPU Performance: For production-grade enterprise deployments, we have also developed an internal GPU inference stack that delivers extremely low-latency serving. We benchmark it against other small models running on SGLang, and across all concurrency levels, LFM2.5-230M achieves considerably lower end-to-end latency.

(4/n)

![image](https://pbs.twimg.com/media/HLqk4W_XQAAJrs5.jpg?name=orig)

---

It is especially well-suited for large-scale data extraction pipelines and lightweight on-device agentic workloads on phones, robots, home & network automation devices. LFM2.5-230M and LFM2.5-230M-Base are available now.

> Blog post: https://www.liquid.ai/blog/lfm2-5-230m
> LFM2.5-230M: https://huggingface.co/LiquidAI/LFM2.5-230M
> Docs: http://docs.liquid.ai
