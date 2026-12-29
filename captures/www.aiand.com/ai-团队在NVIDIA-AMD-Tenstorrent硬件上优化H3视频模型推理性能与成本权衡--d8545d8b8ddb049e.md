# Summary

ai&团队在NVIDIA、AMD及Tenstorrent硬件上优化视频模型H3推理。通过Cache-DiT缓存、MXFP6低精度、稀疏注意力及步骤蒸馏，将15秒视频生成从133秒降至39秒，单卡Galaxy达19秒。文章分析了速度成本质量权衡，推出H3 Fast与Quality服务层级，实现更快更便宜的视觉音频联合生成。

Source: https://www.aiand.com/newsroom/road-to-fastest-h3


---

# The road to faster, cheaper H3

What we learned running H3 on NVIDIA, AMD, and Tenstorrent and how we approached the tradeoffs between speed, cost, and quality.

Blog

**Shimpei Hara, **Co-founder and President

**Fazliddin Vakhobov (Mike), **Member of Technical Staff

**Johannes Mario Meissner, **Member of Technical Staff

### 01 **Why we wanted to share this work**

At ai&, our mission is to make powerful models as fast and cheap to use as possible. As agentic applications scale, LLM inference has attracted substantial research and engineering effort, and the inference community has done a ton of work pushing the Pareto frontier between throughput and interactivity.

Much of this work addresses autoregressive LLMs: producing tokens sequentially while repeatedly moving weights and attention state through memory. Diffusion takes a different approach, learning to recover data from noise or masked inputs through repeated refinement. Video models such as H3 use it to generate motion and sound together; masked diffusion language models such as LLaDA predict multiple missing text positions within a pass. These execution patterns create different opportunities for parallelism, caching, and memory reuse. Model architectures will continue to evolve alongside the hardware available to run them.

We believe that more use cases of combining multiple modalities will emerge soon, and that is why we expanded our inference work into video. We want to be good at serving all inference.

As a heterogeneous provider operating AMD, NVIDIA, and Tenstorrent systems, we wanted to understand how far each architecture could take H3. We started with the full model, then worked through the changes that made it faster, the quality tradeoffs they introduced, and the cost of turning those gains into a service.

### 02 **The hardware and the full-model baseline**

We started by comparing NVIDIA B300, AMD MI355X, and Tenstorrent Blackhole to establish a baseline for H3 and understand how compute, memory, and communication shape video-diffusion performance.

| System | Theoretical FP8 matrix compute, total | Accelerator memory | External-memory bandwidth, total |
|---|---|---|---|
| 8× NVIDIA B300 | 36 PFLOPS dense FP8 | 270 GB HBM3E per GPU on the HGX specification; approximately 2.1 TB total | About 62 TB/s |
| 8× AMD MI355X · UBB 2.0 | 40.27 PFLOPS dense FP8 | 288 GB HBM3E per GPU; 2.304 TB total | 64 TB/s |
| 1× Blackhole Galaxy · 32 processors | 23 PFLOPS Block FP8 | 1 TB GDDR6 total + 6.2 GB SRAM | 16 TB/s GDDR6 |
| 4× Blackhole Galaxy · 128 processors | 92 PFLOPS Block FP8 | 4 TB GDDR6 total + 24.8 GB SRAM | 64 TB/s GDDR6 |

Compute figures are theoretical peaks: dense FP8 for NVIDIA and AMD, and Block FP8 for Tenstorrent. The numerical formats differ, so these figures describe hardware capacity rather than equivalent model accuracy or measured H3 throughput. The full-model GPU benchmarks below still use BF16/FP32.

Hardware purchase price is only part of this comparison. Tenstorrent lists average system power of 8–10 kW per Blackhole Galaxy, implying roughly 32–40 kW for four systems before facility cooling. At similar utilization, four Galaxies therefore carry roughly four times the electricity cost of one, with a corresponding increase in cooling demand. That higher operating cost needs to be weighed against the faster generation; a similar purchase budget does not mean similar total cost of ownership.

We compare both one and four Blackhole Galaxies because the four-system configuration starts at a $640,000 list price. We cannot disclose our B300 system purchase price, but with current memory-price increases reflected in system costs, it falls broadly in the same range. This lets us explore both a similar purchase budget and what one Galaxy can deliver at roughly a quarter of that upfront cost.

On the GPUs, we used SGLang with the model’s native BF16/FP32 precision policy and fifty requested sampling steps, with fixed inputs at 1344×768 and seed 42. Both eight-GPU configurations already used sequence parallelism. On Tenstorrent, we used the native full-H3 implementation on one and four Galaxies.

| Full-model configuration | 5 s text | 15 s text |
|---|---|---|
| 8× B300 · SGLang BF16 | 18 s | 102 s |
| 8× MI355X · SGLang BF16 | 28 s | 133 s |
| 1× Blackhole Galaxy · native H3 | 44.1 s | 229.1 s |
| 4× Blackhole Galaxy · native H3 | 21.9 s | 68.7 s |

**NVIDIA B300** finished the fifteen-second case about 1.3× faster than MI355X, on August software for the B300 and our current build for the MI355X. Beyond matrix throughput, Blackwell Ultra doubles key softmax throughput relative to Blackwell, a relevant advantage for H3’s long-sequence attention.

**AMD MI355X** gives us substantial compute and memory headroom, and ROCm’s progress has made it an increasingly capable inference platform. Our full-model H3 baseline takes **133 seconds**, leaving room to realize more of its higher theoretical BF16 throughput. Continued work on kernels, scheduling, and communication is how we turn that capacity into faster video generation.

**Tenstorrent Blackhole** took **229.1 seconds** on one Galaxy and **68.7 seconds** on four. Each Galaxy distributes compute across a network of cores and pairs GDDR6 with 6.2 GB of aggregate SRAM at a quoted 2.9 PB/s of local bandwidth. Scaling adds compute, local memory, and bandwidth together; communication and synchronization limit how much of that translates into a speedup.

The performance gaps give us a starting point for optimization. The next question is how much faster each configuration can become, and what that means for the cost of serving video.

### 03 **Why video changes the inference workload**

To understand these results, we first need to look at how video changes the inference workload. LLMs and video models both use transformers, but organize generation differently. LLM decoding extends a sequence one discrete token at a time. H3 repeatedly refines continuous representations of video and audio across an entire clip. That difference changes where parallelism comes from, what can be cached, and how the hardware spends its time.

H3 does this refinement on a compressed representation of the clip, rather than directly on every pixel and sound sample. Its diffusion transformer starts from noise; separate decoders turn the refined representation into frames and audio. This reduces the data involved, but still leaves a long sequence to process repeatedly.

#### Refining a whole clip

During vanilla LLM decoding, the model adds one token to a growing sequence. Earlier tokens stay fixed, and a KV cache retains their attention state for subsequent steps.

H3 uses flow matching to predict adjustments to the video and audio latents at each update. Positions across the clip are refined together, so later frame positions can influence earlier ones. The updates themselves remain sequential: each needs the previous update’s result.

Text grows. Video is refined.

**LLM decode**Next token

*A*A

*train*A train

*moves*

**H3 video**Whole clip

Each video step updates the whole clip. The steps themselves still run in sequence.

This distinction explains why the usual KV-cache shortcut does not carry over. H3’s video and audio states change between updates, so their attention keys and values generally change too. Reusing those results across steps means approximating work the model would otherwise recompute.

#### Parallelism within one video

Batching is central to LLM serving because a single decoding request gives the GPU relatively little work at each step. Processing several requests together lets the hardware reuse loaded weights across more calculations, increasing throughput and lowering the cost per token.

Video diffusion starts from a different position. H3 processes thousands of token positions together within each refinement step. Although this is still one request, it already provides much of the parallel work and weight reuse that batching creates for LLM decoding. We can batch multiple videos, but for a long sequence like this, the opportunity to improve utilization is smaller once one generation is keeping the hardware busy.

LLM decoding

Several requests together

One new token per request

H3 video

One request, many positions

Many positions refined in each step

That changes how we approach optimization. In LLM decoding, we often improve efficiency by putting more requests through the model together. For H3, we first look at how efficiently the hardware executes the substantial work already inside one request: how quickly it computes attention, how often it moves intermediate data, and where it waits for communication. Adding another video does not remove those costs.

Our focus therefore moves inside the generation. We can distribute its sequence across GPUs, improve the kernels and data movement, or reduce the computation required at each refinement step.

**We had memory to spare, but the video still took time to compute.** Our AMD MI355X text-to-video runs used roughly **99–113 GiB per GPU**, about 40% of its 288 GB. The model and its working data fit comfortably; adding more capacity would not accelerate the repeated attention and matrix operations. That is why our focus shifted to faster kernels and distributing the work within one generation. Free memory capacity does not tell us how much bandwidth or compute a request is using.

### 04 **Making H3 faster to serve**

We started with the full model running through the available inference stack on each platform. On NVIDIA and AMD, that meant SGLang with eight-way Ulysses sequence parallelism, the model’s native BF16/FP32 precision, and fifty requested sampling steps. We processed one generation at a time, with caching and online quantization disabled. On Blackhole Galaxy, we used Tenstorrent’s native H3 implementation. These baselines already benefit from each runtime’s kernels and execution strategy; the opportunity was to understand what still limited performance and push further.

That requires looking beyond whether the model fits in memory or how much compute the hardware advertises. A request can spend time compiling a kernel, moving intermediate results, waiting for another device, or repeating calculations that could be prepared or reused. The useful optimization depends on which of those costs dominates—and whether removing it preserves the computation or changes the generated result.

#### Coordinating computation and data movement

Tenstorrent’s TT-DiT code offers a concrete example of this thinking. After attention, results from different processors need to be gathered, projected, and combined with the residual stream. Its optimized implementation fuses these operations, dedicates cores to communication, and reuses preallocated buffers. Coordinating them allows data transfers and arithmetic to overlap while avoiding separate passes over intermediate tensors.

Our GPU work followed the same principle: identify where the request was spending time, make a targeted change, and measure the complete generation. We began with delays before denoising, then turned to the repeated computation inside it.

#### Removing delays before generation

On AMD, a patch-embedding convolution in the text encoder changed shape with the geometry of a reference image. An unseen shape could trigger MIOpen kernel compilation, while container restarts discarded the local cache. The request paid for that compilation before denoising could begin.

We replaced the convolution with a mathematically equivalent unfold-plus-matrix-multiply operation, enabled fast kernel selection, and persisted the MIOpen databases on the node.

| Measured stage | Before | After |
|---|---|---|
| Cold text encoding | 17–73 s | About 3 s |
| First visual encode in a process | 58.7 s | 8.2 s |

These changes removed startup and unseen-shape overhead without reducing the model’s requested steps or precision.

#### Accelerating the denoiser

In our warm fifteen-second AMD trace, denoising accounted for 91–97% of engine time across the three execution modes. We explored four ways to reduce that work: reuse intermediate results, reduce precision, compute fewer attention interactions, and generate in fewer refinement steps.

#### 1. Reusing work with Cache-DiT

Successive refinement steps often produce similar intermediate results. Cache-DiT uses that similarity to reuse earlier work instead of rerunning every transformer block.

This differs from the usual LLM KV cache. Earlier tokens remain fixed during causal decoding, while H3’s video and audio states change between refinement steps. Reusing those changing states introduces an approximation.

We used a Cache-DiT profile with four initial full-compute steps, followed by reuse controlled by a change threshold and a maximum of two consecutive cached steps. In one AMD dialogue trace, a full step took 2.53 seconds, while a cached step took 0.05 seconds. The runtime reused work on 29 of the 50 steps.

Making caching practical also required fixing its interaction with H3’s AdaLN precomputation. About 13 billion parameters in each roughly 33-billion-parameter DiT checkpoint belong to timestep-dependent branches. For a fixed sampling schedule, their modulation values can be prepared ahead of time and the corresponding weights released.

Under Cache-DiT, a shared wrapper lost the layer index and gave every block the same layer’s modulation values, producing noise. We fixed the indexing so each block received its own plan.

That made precomputation usable in the cached serving path and recovered about 45 GiB per GPU in our shorter text-to-video probe. Upstream SGLang serves one checkpoint per server. Our combined-serving fork keeps both H3 checkpoints resident in one pod, sharing the encoder and decoders, at 158–161 GB per GPU on MI355X. The AdaLN fix brings that to 100–117 GB, giving the pod headroom for long and reference-heavy requests, and would make combined serving fit on 192 GB parts.

#### 2. Reducing precision in video attention

Caching removes some repeated computation. Reduced precision makes the remaining computation cheaper.

On AMD, we focused on video attention: MXFP6 queries and keys with FP8 values, while text and audio attention remained in BF16.

| Requested video length | Full BF16 | Cache-DiT | Cache-DiT + MXFP6 |
|---|---|---|---|
| 5 seconds | 28.4–28.8 s | 12.6–13.4 s | 10.7–11.3 s |
| 15 seconds | 132.6 s | 59.2 s | 39.6 s |
| 30 seconds | 440.4 s | 202.0 s | 108.7 s |

Engine time, excluding MP4 encoding and transport.

At fifteen seconds, adding MXFP6 reduced the cached generation time by another 33%. At thirty seconds, the reduction was about 46%. Longer sequences gave the attention optimization more work to save.

#### 3. Computing fewer attention interactions

Sparse attention reduces how many positions each token attends to. For H3’s long sequences, this offers another way to reduce the cost of each refinement step.

We tested a cube-sparse recipe that kept the first ten updates in BF16. Against our cached BF16 configuration, it reduced the fifteen-second text-to-video case from 59.2 to 39.0 seconds, about 34%. The thirty-second case fell from 202.0 to 107.5 seconds, about 47%.

| Request | Cached BF16 | Cached MXFP6 dense | Cached sparse candidate |
|---|---|---|---|
| Text-to-video, 15 s | 59.2 s | 39.6 s | 39.0 s |
| First/last frame, 15 s | 64.7 s | 41.9 s | 42.8 s |
| Reference-to-video, 15 s | 89.7 s | 66.5 s | 68.4 s |
| Text-to-video, 30 s | 202.0 s | 108.7 s | 107.5 s |

Its speed was close to our MXFP6 dense recipe across all four workloads. That made quality an important part of choosing between them. In the small held-out evaluation, the sparse candidate recorded no failed task checks, while MXFP6 dense triggered checks involving dialogue, alignment, and identity.

#### 4. Generating in fewer steps

Each refinement step takes another pass through the model to move the noisy video and audio closer to the finished result. Step distillation post-trains the model to reach a similar result with fewer, larger updates. The architecture and parameter count can stay the same; the model learns to accomplish more refinement in each pass.

That training is what helps preserve quality. Simply removing steps gives the original model fewer opportunities to refine the result. Distillation adjusts its weights to approximate that longer process with fewer evaluations, spending additional compute during training to reduce the work required for every subsequent generation.

[LightX2V’s H3 Turbo](https://github.com/ModelTC/Minimax-H3-Turbo) work includes a four-step 768p distillation LoRA, while NVIDIA’s Sol-H3 demonstrates this approach with four denoising forwards. Fewer passes create the opportunity for large speed gains, while the quality retained depends heavily on the post-training recipe.

The four-step distilled model running on Tenstorrent reduced generation time for a fifteen-second clip from 229.1 to 19 seconds on one Galaxy, and from 68.7 to 11 seconds on four Galaxies. Avoiding refinement passes saves both computation and the communication required between processors.

Those are approximately 12× and 6.2× improvements for the complete distilled deployment. The measurements include other implementation changes alongside distillation, so they describe the gain from the full configuration.

#### What the complete recipes delivered

The results below show the gains from combining these approaches, alongside published work that points to further opportunities.

| System | Full-model baseline | Optimized recipe | Optimized time | Speedup |
|---|---|---|---|---|
| 8× B300 | 102 s | FP8 + Cache-DiT | 43 s | 2.4× |
| 8× MI355X | 132.6 s | MXFP6 + Cache-DiT | 39.6 s | 3.3× |
| 1× Galaxy | 229.1 s | FastH3 · step distillation | 19 s | 12.1× |
| 4× Galaxy | 68.7 s | FastH3 · step distillation | 11 s | 6.2× |
| 8× B300 | 102 s | Sol-H3 step distilled | 6.612 s | 15.4× |

### 05 **Evaluating the quality tradeoff**

While it’s important to keep pushing inference faster and cheaper, every optimization comes with tradeoffs, and we need to measure what changes. We find with LLMs that benchmark scores do not always reflect how useful a model feels in practice. That gap becomes especially apparent with video: the score can change considerably, but does the difference actually matter to someone watching?

#### What SSIM tells us

**SSIM measures structural similarity to a reference image**, comparing luminance, contrast, and structure. Applied across video frames, it quantifies differences between renders. It does not directly measure whether the action makes sense, the motion looks natural, or the scene follows the prompt.

A subject moving slightly differently, or an action happening a moment earlier, can lower frame-by-frame similarity even when both clips look convincing at normal playback. The score has detected a real difference. The question is whether the viewer notices it—and whether it makes the result less useful.

The reference matters too. A full-model render is a useful comparison point, but it can still misunderstand the prompt. Matching it more closely does not automatically make the optimized output better.

Cube sparse with BF16 head

0.934 SSIM-Y · repeatability

Updates 0–9 in BF16, then sparse attention.

MXFP6 attention on all updates

0.586 SSIM-Y · repeatability

Reduced-precision attention throughout.

Synchronized playback · select one soundtrack at a time

Shown side by side are the first runs from the cube-sparse and MXFP6 tests. Each SSIM score measures repeatability against a second run of the same configuration; it is not a similarity score between the two clips shown here.

#### Comparing the same prompt across configurations

The practical comparison is the same prompt rendered through the full model, Cache-DiT, and a step-distilled model, with the generation time beside each result.

WATCH + LISTEN / SAME PROMPT AND SEED

Full model, Cache-DiT, and a step-distilled model

One 15-second dialogue case, identical prompt and seed, rendered three ways.

Full model**133.1 s engine · 8× MI355X**

Cache-DiT**58.2 s engine · 8× MI355X**

Step-distilled**33 s end to end · Tenstorrent**

Synchronized playback · select one soundtrack at a time

WATCH + LISTEN / SAME REQUEST, THE THREE EXECUTION MODES

Full BF16, Cache-DiT, and Cache-DiT + MXFP6 on the production build

The same 15-second dialogue request and seed in the three execution modes of our AMD stack.

Full BF16**132.6 s engine**

Cache-DiT**58.3 s engine**

Cache-DiT + MXFP6**39.7 s engine**

Synchronized playback · select one soundtrack at a time

Watch whether the action unfolds as requested, the subject stays consistent, and motion and detail hold up throughout the clip. Then listen to the dialogue and sound. Because H3 generates video and audio jointly, a change focused on video computation can still affect the soundtrack.

Some differences will be visible without making the result less useful. Others—a missed action, a changing face, or a repeated word—can mean generating again. That is the tradeoff we care about: how much faster we can deliver a result that does what the user asked.

### 06 **Turning the gains into a service**

We’ve brought together what we learned across NVIDIA, AMD, and Tenstorrent to make video inference as fast and cheap as possible. Different hardware and optimization techniques give us different ways to serve the model; our job is to turn those choices into useful options for the people building with it.

Blackhole makes the economic opportunity tangible. The step-distilled configuration generates a fifteen-second clip in **19 seconds on one Galaxy**, which has a $160,000 list price. Four Galaxies start at $640,000, broadly the same purchase-budget range as our B300 system with current memory-price increases reflected in system costs. Our exact B300 pricing is confidential, but one Galaxy represents roughly a quarter of that upfront investment.

Combining that lower purchase cost with fast generation creates substantial room to reduce the hardware cost per video. For a service, the benefit comes from how much usable output the system can deliver over its lifetime: sustained throughput, utilization, power, and the need to regenerate all affect the final economics. That is why we evaluate the hardware, optimization recipe, and output quality together when deciding what to serve.

H3 Fast uses the step-distilled model on Tenstorrent for text and first-and-last-frame generation. H3 Quality runs on AMD with the Cache-DiT recipe, and Cache-DiT + MXFP6 for requests longer than 16 seconds; it supports text, first-and-last-frame, and reference inputs. Together, they give users a choice based on the generation they need and what they want to spend.

| Tier | Inputs | USD per generated second | JPY per generated second |
|---|---|---|---|
| H3 Fast | Text / first + last frame | $0.0125 | ¥2 |
| H3 Quality | Text / first + last frame | $0.055 | ¥9 |
| H3 Quality | Reference | $0.075 | ¥12 |

768p launch pricing. USD and JPY are separate list prices.

We plan to bring these optimizations to more video models on our platform and push them further, making each generation faster and cheaper while preserving the quality people need.
