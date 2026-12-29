# Summary

Baseten通过五项核心工程优化，将GLM-5.2模型推理速度提升至280+ tokens/s。技术拆解包括：架构适配Shared DSA、NVFP4低精度量化、KV缓存感知路由、Prefill与Decode阶段解耦，以及MTP推测解码。这些优化系统性解决了长上下文下的资源冲突与显存压力，显著提升了生产环境的有效吞吐与首字延迟，为推理工程提供了完整的系统级优化案例。

Source: https://x.com/mylifcc/status/2069450144677056941?s=12


---

# @mylifcc
**lifcc**

Baseten 把 GLM-5.2 推理速度做到 280+ tokens/s 的技术拆解。
他们在自定义推理栈上做了系统性优化。

我把原帖里提到的几个核心工程手段整理一下，方便对 inference 感兴趣的同学参考。

![image](https://pbs.twimg.com/media/HLgpeOKa0AAsJfy.jpg?name=orig)

---

GLM-5.2 本身是 744B MoE 模型（激活参数约 40B），支持 1M 上下文，采用 thinking / non-thinking 模式，MIT 开源 license，在 agentic 任务（尤其是 coding）上表现突出。
但要把这种规模的模型在生产环境跑出高吞吐，核心挑战在于 prefill（计算密集）和 decode（显存密集）两个阶段的资源冲突，以及长上下文下的 KV cache 管理。

---

优化一：Shared DSA 支持 
GLM-5.2 在架构上引入了 shared DSA weights。
Baseten 更新了自定义 inference engine，使其原生支持这种注意力机制的共享权重计算，减少了重复的注意力计算开销，为后续优化打下基础。

---

优化二：NVFP4 量化（In-house）
他们从原始 FP8 权重出发，使用 NVIDIA ModelOpt 进行了一次自定义量化，转成 NVFP4 格式。
NVFP4 采用 dual scale factors，能更好保留动态范围。在 BFCL（function calling）基准上，量化后模型与原 FP8 版本分数在误差范围内基本持平，同时显著降低 VRAM 带宽压力和 tensor core 计算延迟。
这是 Blackwell GPU 上实现高 TPS 的重要基础。

---

优化三：KV-aware Routing + NVIDIA Dynamo
针对长上下文和 agentic  workload，他们使用 NVIDIA Dynamo 实现了 KV cache aware routing。
当请求存在 repeated prefixes 时，系统会优先路由到已有 KV cache 的 replica，大幅降低 prefill 计算量。
实际观察到 heterogeneous 多租户流量下仍有较高缓存命中率，直接改善了 TTFT（Time to First Token）。对于 reasoning 模型，他们更关注 TTFAT（Time to First Answer Token），即 reasoning tokens + prefill 的总时间。

---

优化四：Prefill-Decode Disaggregation（最大影响优化）

传统 aggregated 部署下，prefill 和 decode 共享同一组 GPU，存在资源争抢。Baseten 使用 NVIDIA Dynamo 将两者 disaggregate：
Prefill 引擎专注处理新序列、构建 KV cache，支持 conditional disaggregation 和 prefill queue。

Decode 引擎专注生成后续 token，可独立配置 batching 和 parallelism。
通过 NIXL-based KV transfer 在不同 TP 配置的引擎间高效传输 KV blocks。
实测在相同 workload 下，disaggregated 部署的 TPS 是 aggregated 的 2 倍。

---

优化五：Multi-Token Prediction (MTP) 支持
GLM-5.2 原生带有改进的 MTP heads。Baseten 在推理引擎中实现了对 MTP 的支持，用于 speculation decoding。
通过 MTP 生成 draft tokens，降低单次生成 draft 的成本，并提升 acceptance rate。他们针对不同 sequence length 做了调优，在保证质量的前提下进一步提高了有效 TPS。

---

总结来看，Baseten 这次的 280+ tokens/s 是以下几项技术叠加的结果：

架构适配（Shared DSA）
低精度高保真量化（NVFP4）
缓存感知路由 + Dynamo 工具链
Prefill-Decode 完全 disaggregation
MTP 推测加速

这些优化都围绕「在真实生产 workload 下如何最大化有效吞吐」展开，而不是单纯追求 benchmark 峰值。
对做 inference engineering 的同学来说，这是一个比较完整的系统级优化案例。
