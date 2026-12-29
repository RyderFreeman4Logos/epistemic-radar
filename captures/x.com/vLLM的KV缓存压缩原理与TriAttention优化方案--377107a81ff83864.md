# Summary

本文解析vLLM中KV缓存压缩为何难以释放GPU内存。因分页注意力机制采用固定块分配，随机淘汰令牌会留下“空洞”，导致内存块无法归还。同时快速注意力内核会丢弃评分数据。NVIDIA提出TriAttention方案，通过向量几何特征评分并定期压缩缓存以合并空洞，在保持顺序的同时释放整块内存。该方法使推理提速2.5倍，内存占用降低10.7倍，并详解KV缓存底层原理。

Source: https://x.com/_avichawla/status/2070828078247604480?s=12


---

# @_avichawla
**Avi Chawla**

A tricky LLM interview question:

You're serving a reasoning model on vLLM, and it keeps running out of GPU memory on long traces.

So you add KV cache compression and evict 90% of the cached tokens.

VRAM usage stays as is and GPU still runs out of memory.

Why?

(answer below)

Evicting 90% of the KV cache can free almost none of the memory it was using.

This sounds counterintuitive, but it follows directly from how production servers store the cache today.

The KV cache grows with every token a model generates. Each token appends its key and value vectors across every layer, and nothing is freed while generation continues.

This is the dominant memory cost for reasoning models.

If a 32K-token CoT caches ~32K tokens of KV vectors, a Qwen3-32B with 4-bit weights will run out-of-memory around 24K tokens on a 24GB GPU.

One obvious solution is to keep the important tokens and drop the rest, since attention is sparse enough to allow it.

But this does not solve the memory problem yet.

The reason is paged attention, which is the memory manager behind vLLM and most production servers.

Under the hood, it splits GPU memory into fixed physical blocks, each one holds the KV for about 16 tokens.

This block returns to the allocator only when every slot inside it is empty.

Since the eviction logic selects tokens by importance, and such tokens are scattered across blocks...

...so despite eviction, almost every block is left with at least some survivor tokens.

For instance, if the logic evicts 14k of 16k tokens across 1,000 blocks, most likely every block will still have a token.

This means the allocator frees almost nothing.

Placing the new tokens into those freed slots is not ideal because it breaks the cache's layout.

Say token 16,001 arrives, and it's placed in the slot the 40th token used to hold. The cache now reads position 38, then 16,001, then 41, so the cache is no longer in token order.

Attention can still compute the right answer from that, but only if every slot now carries a separate note recording which position it actually holds.

This introduces another bookkeeping cost that an in-order layout inherently avoids.

So the cache is logically 90% smaller and still physically the same size. Many compression results miss this because they measure on pre-allocated contiguous tensors rather than a paged server.

There's another problem.

Eviction methods pick which tokens to keep by looking at the attention scores themselves (as expected).

But fast attention kernels used in production, like FlashAttention, never save those scores.

They compute attention in small pieces and throw the full score grid away as they go, which is also why they're fast.

So the exact signal eviction methods need isn't available in memory. The workaround is to fall back to eager attention and build the full matrix, which gives up the speed FlashAttention was there to provide.

NVIDIA published a method called TriAttention to solve both these problems.

It never needs attention scores. Instead, it scores tokens from the geometry of the model's key and query vectors before RoPE is applied, where those vectors sit in stable clusters.

For the memory problem, it runs a compaction pass every 128 decoded tokens.

The surviving tokens slide forward to close the holes eviction creates, so whole blocks empty out and return to the allocator while the cache stays in token order.

On long reasoning traces, the approach matches full-attention accuracy while decoding 2.5x faster and using 10.7x less KV memory.

KV cache compression is a big infrastructure problem. The number that decides whether it works is the count of freed blocks, not the count of evicted tokens.

You can find the NVIDIA write-up here: https://research.nvidia.com/labs/eai/blogs/kv-cache-compression-and-its-infra-problems/

I wrote a first-principles breakdown of how the KV cache works. It walks through why the model stores keys and values at all, why the cache grows with every token, and a comparison of LLM generation speed with and without KV caching.

Read it below.

> **Avi Chawla** (@_avichawla):
> ## KV Caching in LLMs, Clearly Explained
>
> You must have seen it every time you use ChatGPT or Claude that the first token takes noticeably longer to appear. Then the rest stream out almost instantly.
>
> Behind the scenes, it's a deliberate engineering decision called KV caching, and the purpose is to make LLM inference faster.
>
> Before we get into the technical details, here's a side-by-side comparison of LLM inference with and without KV caching:
>
>
>
> Now let's understand how it works, from first principles.
>
>
>
> ## Part 1: How LLMs generate tokens
>
> The transformer processes all input tokens and produces a hidden state for each one. Those hidden states get projected into vocabulary space, producing logits (one score per word in the vocabulary).
>
>
>
> But only the logits from the last token matter. You sample from them, get the next token, append it to the input, and repeat.
>
>
>
> This is the key insight: to generate the next token, you only need the hidden state of the most recent token. Every other hidden state is an intermediate byproduct.
>
> ## Part 2: What Attention actually computes
>
> Inside each transformer layer, every token gets three vectors: a query (Q), a key (K), and a value (V). Attention multiplies queries against keys for scores, then uses those scores to weight the values.
>
>
>
> Now focus on just the last token.
>
>
>
> The last row of QK^T uses:
>
> - The query vector of the last token
>
> - All key vectors in the sequence
>
> The final attention output for that row uses:
>
> - The same query vector
>
> - All key and value vectors
>
> So to compute the only hidden state we need, every attention layer requires Q from the latest token, and K and V from everything.
>
> ## Part 3: The redundancy involved
>
> Generating token 50 requires K and V vectors for tokens 1 through 50. Generating token 51 requires K and V vectors for tokens 1 through 51.
>
> The K and V vectors for tokens 1 through 49 were already computed. They haven't changed. Same inputs, same outputs. Yet the model recomputes them from scratch every step.
>
>
>
> That's O(n) redundant work per step. Over an entire generation, O(n²) wasted compute.
>
> ## Part 4: The fix
>
> Instead of recomputing all K and V vectors at every step, store them. For each new token:
>
> 1. Compute Q, K, and V for only the newest token.
>
> 1. Append the new K and V to the cache.
>
> 1. Retrieve all previous K and V vectors from the cache.
>
> 1. Run attention using the new Q against the full cached K and V.
>
>
>
> That's KV caching. One new K and one new V per layer per step. Everything else comes from memory.
>
> The attention computation still scales with sequence length (you're attending over all keys and values). But the expensive projections to produce K and V happen only once per token, not once per step.
>
> ## Part 5: Time-to-First-Token
>
> Now you can see why the first token is slow.
>
> When you send a prompt, the model processes the entire input in one forward pass, computing and caching K and V vectors for every token. This is the prefill phase, and it's the most compute-intensive part of the request.
>
> Once the cache is warm, each subsequent token needs only a single forward pass with one token.
>
>
>
> That initial delay is called time-to-first-token (TTFT). Longer prompts mean longer prefills, which mean longer waits. Optimizing TTFT (chunked prefill, speculative decoding, prompt caching) is its own deep topic, but the dynamic is always the same: building the cache is expensive, reading from it is cheap.
>
> ## Part 6: The Tradeoff
>
> KV caching trades compute for memory. Every layer stores K and V vectors for every token. For Qwen 2.5 72B (80 layers, 32K context, hidden dim 8192), the KV cache for a single request can consume several gigabytes of GPU memory. At hundreds of concurrent requests, it often exceeds the model weights themselves.
>
> This is why grouped-query attention (GQA) and multi-query attention (MQA) exist: share key/value heads across query heads, cut memory, and minimal quality loss.
>
> It's also why doubling context length is hard. Double the window, double the KV cache per request, fewer concurrent users.
>
> There is another idea called Paged attention, which solves this, and I talked about it here recently:
>
>
>
>
>
> ## tl;dr
>
> KV caching eliminates redundant computation during autoregressive generation. Previous tokens always produce the same K and V vectors, so you compute them once and store them. Each new token only needs its own Q, K, and V. Then, attention runs against the full cache.
>
> 5x speedup in practice. The cost is GPU memory, which becomes the binding constraint at scale. Every LLM serving stack (vLLM, TGI, TensorRT-LLM) builds on this idea.
>
>
>
>
>
> That's a wrap!
>
> If you enjoyed this tutorial:
>
> Find me →  @_avichawla
>
> Every day, I share tutorials and insights on DS, ML, LLMs, and RAGs.
>
> Source: https://x.com/_avichawla/status/2034902650534187503

[video](https://video.twimg.com/amplify_video/2070828023809757184/vid/avc1/720x720/vnXCefev0v_67eBR.mp4?tag=14)
