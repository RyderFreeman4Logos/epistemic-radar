# Summary

微软发布MAI模型技术报告，采用1T总参35B激活的MoE架构，混合稠密与MoE层，使用LatentMoE压缩专家维度。训练数据33.5T tokens，无合成数据，全程自主训练。报告详细披露了缩放阶梯、MFU优化、全局负载均衡及RL策略，强调去重重要性，展示40%能效提升，体现微软前沿实验室实力。

Source: https://threadreaderapp.com/thread/2061965825037254947.html


---

# Thread by @eliebakouch on Thread Reader App

elie @eliebakouch

Jun 3 • 54 tweets • 20 min read • Read on X

Source: https://threadreaderapp.com/thread/2061965825037254947.html

microsoft MAI tech report is a gold mine, one of the most transparent for a model at this scale. this model uses zero synthetic data or distillation from previous models. this means reasoning, agentic behavior, tool use are all learned fully during post-training with no cold start. bold choice that makes it harder and requires more iterations to reach sota, but you get FULL control over your model series and it proves they are serious about being a frontier lab. the tech report is insanely detailed and precise about numbers. to give an example, they give the exact MFU across all the iterations of the model, with the exact changes etc. they also share the full scaling ladder recipe, to my knowledge this is the first time i've seen this in a tech report at this scale let's look at all of this in this likely very long thread 🧵https://x.com/eliebakouch/status/2061880164498428188
[Read on X](https://twitter.com/eliebakouch/status/2061965825037254947)

some overview about the model shape. it's a 1T model with 35B active, trained on 33.5T tokens (30T pre-training, 3.55T mid-training). main choices are: > interleaved dense/MoE layers > local/global sliding window attention > LatentMoE let's go through each part
[Read on X](https://twitter.com/eliebakouch/status/2061965978762657896)

about attention, they don't mention using any form of sink or gate for SWA but otherwise fairly standard: > small window size (512) > NoPE on global layers > QK Norm > no q head expansion for swa layers > 5:1 ratio is a bit more conservative than Mimo V2.5 Pro (7:1)
[Read on X](https://twitter.com/eliebakouch/status/2061966454329573618)

very important change, they alternate dense and MoE layers. last model to have done this was Llama 4, with the same expert sparsity (top-k / total expert) BUT with a big shared expert. they found that if you interleave dense:MoE, you rely less on shared expert (and hence remove it) and this interleaving scheme leads to better efficiency. they start with a dense layer for stability like previous reports found (second pic is from llama 4 blog)
[Read on X](https://twitter.com/eliebakouch/status/2061966692767457467)

here is how MAI sparsity compares to other recent models parameter sparsity: total / active params expert sparsity: total nb of experts / routed effective sparsity for experts takes into account the dense:MoE interleaving
[Read on X](https://twitter.com/eliebakouch/status/2061967328024125776)

they use LatentMoE from nvidia to compress the dimension of the expert, routing decision is based on the original representation
[Read on X](https://twitter.com/eliebakouch/status/2061967513634648517)

they use global load balancing, meaning you compute the metrics to do the load balancing at the GLOBAL batch level. this helps a lot since microbatches might not be diverse enough, and this can hurt expert specialization. this is from a Qwen paper that i cite all the time aha, here is the main plot arxiv.org/abs/2501.11873
[Read on X](https://twitter.com/eliebakouch/status/2061967750151496075)

they use loss-based load balancing (this is also what Qwen uses) and say that the optimal load balancing varies with the expert capacity. expert capacity is the "max amount of tokens that an expert can process", this only makes sense with token dropping methods (if the model has too many tokens routed, you just drop them). but they end up using a dropless implementation (which is standard afaik?)
[Read on X](https://twitter.com/eliebakouch/status/2061967951767490730)

my favorite part: the scaling ladder 😍 the only knob they change is model depth (number of layers), everything else is derived from it with heuristics
[Read on X](https://twitter.com/eliebakouch/status/2061968080431927568)

(while i'm writing this, let's play a game, guess how many tweets this thread is going to be lol)
[Read on X](https://twitter.com/eliebakouch/status/2061969027434516950)

the only knob they change is model depth (number of layers), everything is derived from it with heuristics. first heuristic: hidden size = L * 256/3 this is derived from recent models, here is how it compares to others. other parameters: - fixed expert sparsity (unless ablated) - FFN expansion is 2x, latentMoE hyperparameters are 2x compression -> 3x expansion (see the plot on latentMoE to understand what this means)
[Read on X](https://twitter.com/eliebakouch/status/2061969143830602217)

for tokens per parameter (TPP), they mention it varies by ablation. ablations run at 100/200 TPP which is around "chinchilla optimal". chinchilla for dense is ~20 TPP, so a ~5-10x factor from their MoE setup? interesting
[Read on X](https://twitter.com/eliebakouch/status/2061975730414633043)

arch ablations run at 100/200 TPP*
[Read on X](https://twitter.com/eliebakouch/status/2061975851101553137)

the rule to promote a new architecture is based on this scaling ladder. they have this Efficiency Gain (EG) metric which basically quantifies "to reach the loss our candidate got, how much more compute would the baseline have needed?" "compute" here can mean flops or time, but as we'll see later, the pipeline is often optimized for flops first, then optimized for time. the marin folks have a quite similar setup!
[Read on X](https://twitter.com/eliebakouch/status/2061976230933496176)

the "loss" definition is VERY important, the scaling ladder heavily relies on this. it's a NLL private set (negative log likelihood) with: 50% code 17.5% STEM 17.5% Math 10% General knowledge 5% Multilingual they then use this target NLL and normalize it with an in-house model. normalization matters because raw NLL scales differ across benchmarks
[Read on X](https://twitter.com/eliebakouch/status/2061976608265880004)

they found a ton of public leakage in pre-training data, and hence why they don't trust public benchmarks for measuring improvement. NLL-based evaluations are also much faster and don't rely on capacity like multi-choice formats that are easily benchmaxable. actually imo the only issue here is that this doesn't really transfer to post-training capacity, there might be a way to adapt it tho by doing NLL on reasoning traces?
[Read on X](https://twitter.com/eliebakouch/status/2061976889900605693)

the pre-training data part is amazing, and has a lot of olmo vibes to it (hi @soldni @kylelostat @HannaHajishirzi and co <3) they put a lot of care into extraction and dedup (we will see a very good example of why dedup matters) the data comes from both common crawl (very nice of them to say this) and private sources no synthetic data (intentionally), and they have targeted sub-pipelines for different domains
[Read on X](https://twitter.com/eliebakouch/status/2061977834558804207)

the full pipeline is EXTREMELY detailed in appendix A, with very precise numbers, this is amazing
[Read on X](https://twitter.com/eliebakouch/status/2061978101785956537)

and here is all the "tools" that they use
[Read on X](https://twitter.com/eliebakouch/status/2061978216047268175)

one VERY BIG question when you have sourced the data is how to mix them. and this heavily depends on the metric you choose to optimize. the issue here is that optimizing the mixture for one domain means that you automatically lose on another one in most cases, it's illustrated nicely here with this nice html/code val loss plot
[Read on X](https://twitter.com/eliebakouch/status/2061980748740014254)

one very cool thing i forgot here is that the different domains don't react the same to things like architecture changes, here you can see that increasing sparsity helps code a lot but much less other domains which is a super interesting finding imo
[Read on X](https://twitter.com/eliebakouch/status/2061981183144038484)

there are some solutions here with automatic mixing (which is basically an optimization problem). idea is to have small scale proxies to predict larger scale optimal mixture. and they found that this actually doesn't transfer at scale, here is the example they cite with a "stem heavy mix" vs "code heavy mix" btw this is a 20T token ablation on a ~615B total param model which is almost the same compute as the final model training :)))))
[Read on X](https://twitter.com/eliebakouch/status/2061981442482090254)

and they even trace back to the fact that part of the STEM content was less deduped than others, which scales badly as flops increase. this is actually the big point about dedup being so important here, it basically increases the number of effective epochs without you really knowing
[Read on X](https://twitter.com/eliebakouch/status/2061986370445283658)

data ablation setup for data quality, they either upweight a single source by 50% and train from scratch to see marginal utility, or ablate within the full mixture on the scaling ladder with epoch-matched downsampling and forecast to target scale via EG. for mid-training they do single-source microanneals (LR decay from an intermediate checkpoint) to locally tune weights. for data mixing, they do (1) thousands of small models on sampled mixtures to forecast optimal mix (2) hierarchical search, local within category + global between categories with an 8 epoch cap (3) verify by training finalists at ~2.8x compute and checking the optimum is scale-stable. the scaling ladder discipline is applied throughout, not just tacked on at the end
[Read on X](https://twitter.com/eliebakouch/status/2061986452255207521)

and they even trace back to the fact that part of the STEM content was less deduped than others, which scales badly as flops increase. this is actually the big point about dedup being so important here, it basically increases the number of effective epochs without you really knowing
[Read on X](https://twitter.com/eliebakouch/status/2061986561122570420)

on STEM mid-training data they use the same taxonomy as essential web from @essential_ai, code is filtered with repo level quality metrics arxiv.org/abs/2506.14111
[Read on X](https://twitter.com/eliebakouch/status/2061987568074281411)

about long context, they basically use the same mixture as 32k with proper packing, which makes sense because they don't have long agentic rollouts yet but also previous ai2 paper found that long context data didn't matter that much surprisingly during this phase https://x.com/soldni/status/2049957163335107069?s=20
[Read on X](https://twitter.com/eliebakouch/status/2061988712066523500)

the training loss is beautiful, no spike at all, the dream of every people pre-training model aha
[Read on X](https://twitter.com/eliebakouch/status/2061991755772293258)

pre-training learning recipe: > AdamW with slightly different betas (usually we see 0.9, 0.95) > weight decay of 0.1, but 0.01 on attention and 0.005 on embedding (funny that they just didn't remove it for embedding) > learning rate decay to 10% with cosine schedule, they found that decaying to a lower value hurts post RL results (quite novel!) > DROPOUT IS BACK (with a quite high value of 0.15!!!) they add this before residual > they do a simple N(0,0.02) init (deepseek/kimi models use N(0,0.006)) except on pre residual proj where they scale down by the number of residual connections > global batch of 134M (quite high as well but that make sense) last point is from GPT-2 paper and i think it's one of the first times i've seen this again!!
[Read on X](https://twitter.com/eliebakouch/status/2061991891059573147)

training sequence length is 16k which is quite high, they use EP=64 with zero2, and zero3 during long context extension (which is only 150B btw) they do one schedule per phase iiuc and don't rewarm the lr between them
[Read on X](https://twitter.com/eliebakouch/status/2061991950140514342)

some cool results on RMSNorm init impacting the contribution of attention at init (when random) and hence leading to small instabilities in the load balancing
[Read on X](https://twitter.com/eliebakouch/status/2061992004393857288)

here is the full precision scheme
[Read on X](https://twitter.com/eliebakouch/status/2061992352374264319)

here is open base model evaluated on their NLL bench i also understand better this post by @NandoDF aha https://x.com/NandoDF/status/2045239149100200132?s=20
[Read on X](https://twitter.com/eliebakouch/status/2061993036507152838)

overview of all the system optimization they do
[Read on X](https://twitter.com/eliebakouch/status/2061993820791693713)

tons of content on MFU optimization between different versions the MFU value (if BF16?) is relatively low around 20% tho 😮 claude summarized it better than i could so here you go
[Read on X](https://twitter.com/eliebakouch/status/2061994994588643331)

also just realized while going through the paper again to see if i missed smth but kinda crazy that they use tied weight embedding at this scale, not sure i understand this choice
[Read on X](https://twitter.com/eliebakouch/status/2061995325112418508)

the model/performance co design part is interesting but they doesn't seem to consider inference much here?
[Read on X](https://twitter.com/eliebakouch/status/2061995978673062031)

Less knowledgable about RL but will dump some info in a "less structured" way (as if it was structured before lol) first, no synthetic data so no cold start phase, which is a very very important info to keep in mind
[Read on X](https://twitter.com/eliebakouch/status/2061996316973003000)

main differences in GRPO are: > length penalty > entropy-based outer clip > no KL term (makes sense here since the model is not cold started) > normalization is global instead of per response
[Read on X](https://twitter.com/eliebakouch/status/2061997386390552674)

length penalty is very elegant and simple tbh
[Read on X](https://twitter.com/eliebakouch/status/2061997579336912951)

the entropy based clipping is pretty cool, it keeps the model's entropy around 0.3 which seems to be their sweet spot, but we add a pretty crucial HP here imo
[Read on X](https://twitter.com/eliebakouch/status/2061998120842543396)

wrong text: "here is the final mixture, 50%+ code is quite high but that makes sense. also you can see that some mix percentages look relatively close to the target loss: 55% code final mix -> 50% weight in target loss, 15% for stem -> 17.5% target loss. not the case for math tho mid-training mixture increases stem and math to 35%"
[Read on X](https://twitter.com/eliebakouch/status/2061998671856640327)

they do difficulty filtering with a two stage pass rate
[Read on X](https://twitter.com/eliebakouch/status/2061999006331338777)

also some top p masking like in deepseek, not familiar with this so don't have much to add but doesn't seem super standard?
[Read on X](https://twitter.com/eliebakouch/status/2061999465540554816)

they do some rounds of RL -> self distillation SFT to recover -> RL iiuc, they claim this might be because of train/inference mismatch and do it less often when they fix it and use bf16
[Read on X](https://twitter.com/eliebakouch/status/2062000809554964596)

some of the best practices that they found. points 3/4 are very interesting imo and might be interesting for mid-training as well see https://x.com/eliebakouch/status/2056511622529634703?s=20
[Read on X](https://twitter.com/eliebakouch/status/2062001683618558464)

also not sure why they don't do OPD instead of SFT in the consolidation phase
[Read on X](https://twitter.com/eliebakouch/status/2062001847586394157)

a lot more on data curation/creation to bootstrap good reasoning without prior model
[Read on X](https://twitter.com/eliebakouch/status/2062002439457296637)

microsoft uses SGlang wow
[Read on X](https://twitter.com/eliebakouch/status/2062002698363232401)

good infra numbers about the final training run, love the transparency here
[Read on X](https://twitter.com/eliebakouch/status/2062003856813248599)

will conclude by this, 40% higher throughput per Watt (or is it different from "rack power budget"?) is pretty impressive and bullish on microsoft chips
[Read on X](https://twitter.com/eliebakouch/status/2062004120098144764)

this was an insanely good read, i think this is the most detailed report i've read at this scale in some aspects. i really hope MAI continues releasing those tech reports, thanks a lot to the team for this gift 🥹 microsoft.ai/wp-content/upl…
[Read on X](https://twitter.com/eliebakouch/status/2062004670017486912)

and if you're done with this thread and still want to read more about this report, pease take a look at the goat @stochasticchasm recap https://x.com/stochasticchasm/status/2061916808626815161?s=20
[Read on X](https://twitter.com/eliebakouch/status/2062007532885889250)

done @MicrosoftAI, only 47 tweet sorry :( https://x.com/MicrosoftAI/status/2061949247986028711?s=20
[Read on X](https://twitter.com/eliebakouch/status/2062013078279954503)

Deepseek V4 Pro is the biggest open model ever with 1.6T total 49B active, trained on 33T tokens, 1M context, with 2 new attention mechanisms, Muon, mHC, open source kernels, FP4 QAT, MIT license and with one of the best tech repot of the year

the right part is very impressive, especially since the baseline is V3.2 and already using DSA which is supposed to be efficient at long context (you still had the O(L^2) in the indexer, the new attention likely solves this.

they use mHC, which is a way to mix the residual value. no Engram arxiv.org/abs/2512.24880

THERE IS ANOTHER ONE FROM LG THIS TIME, 236B MOE!!! looking like xiaomi mimo v2 flash like with 128 swa, MTP, 256k context length! https://twitter.com/eliebakouch/status/2006345217965011009

thanks to @Presidentlin https://x.com/Presidentlin/status/2006347603915792783?s=20

also NoPE on the global layer, i like this arch!

Very cool blog by @character_ai diving into how they trained their proprietary model Kaiju (13B, 34B, 110B), before switching to OSS model, and spoiler: it has Noam Shazeer written all over it. Most of the choices for model design (MQA, SWA, KV Cache, Quantization) are not to optimize for "AGI benchmark" (think MMLU) since this is not what people will use the model for but instead having a good serving speed. Still, they include code in the pre-training mix and do annealing on high quality "benchmark friendly" data. One surprising thing is that those models are not MoEs, despite that people working at character at the time like @stephenroller or Noam previously worked on MoE. Here are a few optimizations that they did -> MuP-like scaling -> MQA + SWA -> Clamping everywhere to control activation, not sure if it's soft or hard? -> KV Cache sharing -> Relu^2 activation function -> FSDP + TP + SP -> Int6 gradient communication -> Quantization Aware Training (QAT) with stuff like "bungee_scalar" to get a stable recipe for smaller models. KV Cache and forward pass are in int8, gradient and activation are in bf16, master weight and grad acc in fp32.

@character_ai blog.character.ai/technical/insi…

@character_ai For MoE it was probably tricky to train at the time but would be fun to hear some story about it if they tried

The technical report of @Meituan_LongCat LongCat-Flash is crazy good and full of novelty. The model is a 560B passive ~27B active MoE with adaptive number of active parameters depending on the context thanks to the Zero-Computational expert. 1) New architecture > Layers have 2 Attention blocks and both FFN and MoE, that way you can overlap the 2 all-to-all coms. (also it's only 28 layers but you have to take into account the 2 attention blocks). > They add the zero-computational expert that tokens can choose and do nothing, kinda like a "sink" for easy tokens. > For load balancing, they have a dsv3-like aux loss free to set the average real/fake expert per token. They apply a decay schedule to this bias update. They also do loss balance control. 2) Scaling > They made changes to MLA/MoE to have variance alignment at init. The gains are pretty impressive in Figure 5, but i don't know to what extent this has impact later on. > Model growth init is pretty cool, they first train a 2x smaller model and then "when it's trained enough" (a bit unclear here how many B tokens) they init the final model by just stacking the layers of the smaller model. > They used @_katieeverett @Locchiu and al. paper to have hyperparameter transfer with SP instead of muP for the 2x smaller model ig. 3) Stability > They track Gradient Norm Ratio and cosine similarity between experts to adjust the weight of the load balancing loss (they recommend Gradient Norm Ratio <0.1). > To avoid large activations, they apply a z-loss to the hidden state, with a pretty small coef (another alternative to qk-clip/norm). > They set Adam epsilon to 1e-16 and show that you want it to be lower than the gradient RMS range. 4) Others > They train on 20T tokens for phase 1, "multiple T of tokens" for mid training on STEM/code data (70% of the mixture), 100B for long context extension without yarn (80B for 32k, 20B for 128k). The long context documents represent 25% of the mixture (not sure if it's % of documents or tokens, which changes a lot here). > Pre-training data pipeline is context extraction, quality filtering, dedup. > Nice appendix where they show they compare top_k needed for different benchmarks (higher MMLU with 8.32, lower GSM8K with 7.46). They also compare token allocation in deep/shallow layers. > They release two new benchmarks Meeseeks (multi-turn IF) and VitaBench (real-world business scenario). > Lots of details in the infra/inference with info on speculative decoding acceptance, quantization, deployment, kernel optimization, coms overlapping, etc. > List of the different relevent paper in thread 🧵

@Meituan_LongCat relevant paper: -zero-computation expert: arxiv.org/abs/2410.07348 - adaMoE: aclanthology.org/2024.findings-… - Shortcut-connected Expert Parallelism: arxiv.org/abs/2404.05019 - hyperparm transfer: arxiv.org/abs/2407.05872 tech report: github.com/meituan-longca… model: huggingface.co/meituan-longca…

@Meituan_LongCat official announcement: https://x.com/Meituan_LongCat/status/1961827385667690965

Super excited to share SmolLM3, a new strong 3B model. SmolLM3 is fully open, we share the recipe, the dataset, the training codebase and much more! > Train on 11T token on 384 H100 for 220k GPU hours > Support long context up to 128k thanks to NoPE and intra document masking > Hybrid mode for reasoning (post training is SFT+DPO and some merging magic) > Multilingual (focus on 6 languages but support on more)

We plan to release a few more artefact in the coming days such as training logs, intermediate checkpoint (such as the mid trained ckpt) and checkpoint from ablation we did through the training. Time to update your RL paper with a new 3B baseline :) blog: huggingface.co/blog/smollm3

model collection huggingface.co/collections/Hu…

Qwen3 cooked 🔥 [ Pre-training ] > 36T of text tokens (instead of 18T previously). For reference 1 epoch of Meta's dataset is 30T of text AND other modalities. > 3 stages pre-training: 1) 30T with 4k 2) 5T of science/math/code and reasoning data, no info on ctx length so maybe short CoT? 3) 1T of context extension to 32k (no ruler/helmet benchmark..) > 8 KV heads instead of 2 or 4 in Qwen 2 <7B. > No attention bias, and QK Norm (per head) > Nice MoEs (with global batch load balancing ofc) [ Post-training ] > Frontier model using RL with cold start and this « thinking mode fusion » > Smol model are using (data, not logit) distillation. I really like how they use there previous generation of model to extract pdf data and generate synthetic data for code and math! Also seems like this part from the model card sent earlier in r/LocalLLaMa didn't make it in the blogpost.. even more excited for the blog post and see what are this "optimization techniques" and scaling laws!

huggingface.co/collections/Qw…

missed read this part i think > Smol model are using (data, not logit) distillation. I'm not sure
