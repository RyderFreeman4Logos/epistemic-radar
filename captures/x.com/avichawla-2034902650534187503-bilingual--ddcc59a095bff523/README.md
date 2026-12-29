# KV Caching in LLMs, Clearly Explained
# 大语言模型中的 KV 缓存 (KV Caching)，通俗易懂的解释

Source: https://x.com/_avichawla/status/2034902650534187503
Author: @_avichawla

---

You must have seen it every time you use ChatGPT or Claude that the first token takes noticeably longer to appear. Then the rest stream out almost instantly.
每次使用 ChatGPT 或 Claude 时，你肯定都注意到了，第一个 token（字词）出现的时间明显要长得多。然后，剩下的内容几乎瞬间就涌现出来了。

Behind the scenes, it's a deliberate engineering decision called KV caching, and the purpose is to make LLM inference faster.
在幕后，这是一个名为 KV 缓存 (KV caching) 的刻意工程设计，目的是让大语言模型 (LLM) 的推理速度更快。

Before we get into the technical details, here's a side-by-side comparison of LLM inference with and without KV caching:
在深入技术细节之前，我们先来看看带与不带 KV 缓存的 LLM 推理对比：

Now let's understand how it works, from first principles.
现在让我们从第一性原理出发，了解它是如何工作的。

## Part 1: How LLMs generate tokens
## 第一部分：LLM 是如何生成 token 的

The transformer processes all input tokens and produces a hidden state for each one. Those hidden states get projected into vocabulary space, producing logits (one score per word in the vocabulary).
Transformer 会处理所有输入的 token，并为每一个 token 产生一个隐藏状态 (hidden state)。这些隐藏状态会被映射到词汇表空间，产生 logits（词汇表中每个词对应一个分数）。

But only the logits from the last token matter. You sample from them, get the next token, append it to the input, and repeat.
但只有最后一个 token 的 logits 才是重要的。你从中进行采样，得到下一个 token，将其附加到输入中，然后重复这个过程。

This is the key insight: to generate the next token, you only need the hidden state of the most recent token. Every other hidden state is an intermediate byproduct.
这里有一个关键洞察：要生成下一个 token，你只需要最新 token 的隐藏状态。其他所有的隐藏状态都只是中间副产品。

## Part 2: What Attention actually computes
## 第二部分：注意力机制 (Attention) 到底在计算什么

Inside each transformer layer, every token gets three vectors: a query (Q), a key (K), and a value (V). Attention multiplies queries against keys for scores, then uses those scores to weight the values.
在每个 Transformer 层内，每个 token 都会获得三个向量：查询 (query, Q)、键 (key, K) 和值 (value, V)。注意力机制将查询向量与键向量相乘得到分数，然后利用这些分数对值向量进行加权。

Now focus on just the last token.
现在只关注最后一个 token。

The last row of QK^T uses:
QK^T 矩阵的最后一行使用了：

- The query vector of the last token
- 最后一个 token 的查询向量 (Q)
- All key vectors in the sequence
- 序列中所有的键向量 (K)

The final attention output for that row uses:
该行最终的注意力输出使用了：

- The same query vector
- 同一个查询向量
- All key and value vectors
- 所有的键向量和值向量

So to compute the only hidden state we need, every attention layer requires Q from the latest token, and K and V from everything.
因此，为了计算我们唯一需要的那个隐藏状态，每个注意力层都需要最新 token 的 Q，以及所有 token 的 K 和 V。

## Part 3: The redundancy involved
## 第三部分：其中包含的冗余

Generating token 50 requires K and V vectors for tokens 1 through 50. Generating token 51 requires K and V vectors for tokens 1 through 51.
生成第 50 个 token 需要第 1 到 50 个 token 的 K 和 V 向量。生成第 51 个 token 需要第 1 到 51 个 token 的 K 和 V 向量。

The K and V vectors for tokens 1 through 49 were already computed. They haven't changed. Same inputs, same outputs. Yet the model recomputes them from scratch every step.
第 1 到 49 个 token 的 K 和 V 向量之前已经计算过了。它们没有改变。相同的输入，相同的输出。然而，模型在每一步都会从头重新计算它们。

That's O(n) redundant work per step. Over an entire generation, O(n²) wasted compute.
这就是每步 O(n) 的冗余工作。在整个生成过程中，浪费了 O(n²) 的算力。

## Part 4: The fix
## 第四部分：修复方法

Instead of recomputing all K and V vectors at every step, store them. For each new token:
不要在每一步重新计算所有的 K 和 V 向量，而是把它们存起来。对于每个新 token：

1. Compute Q, K, and V for only the newest token.
1. 只计算最新 token 的 Q、K 和 V。
1. Append the new K and V to the cache.
1. 将新的 K 和 V 追加到缓存中。
1. Retrieve all previous K and V vectors from the cache.
1. 从缓存中检索所有之前的 K 和 V 向量。
1. Run attention using the new Q against the full cached K and V.
1. 使用新的 Q 对完整缓存的 K 和 V 运行注意力机制。

That's KV caching. One new K and one new V per layer per step. Everything else comes from memory.
这就是 KV 缓存。每层每步只有一个新的 K 和一个新的 V。其他所有数据都来自内存。

The attention computation still scales with sequence length (you're attending over all keys and values). But the expensive projections to produce K and V happen only once per token, not once per step.
注意力计算仍然随序列长度扩展（你需要关注所有的键和值）。但是，产生 K 和 V 昂贵的映射计算每个 token 只发生一次，而不是每步一次。

## Part 5: Time-to-First-Token
## 第五部分：首字延迟 (Time-to-First-Token)

Now you can see why the first token is slow.
现在你应该明白为什么第一个 token 出来的慢了。

When you send a prompt, the model processes the entire input in one forward pass, computing and caching K and V vectors for every token. This is the prefill phase, and it's the most compute-intensive part of the request.
当你发送提示词 (prompt) 时，模型在一次前向传递中处理整个输入，计算并缓存每个 token 的 K 和 V 向量。这就是“预填充 (prefill)”阶段，它是整个请求中计算量最大的部分。

Once the cache is warm, each subsequent token needs only a single forward pass with one token.
一旦缓存预热完毕，后续的每个 token 只需要包含一个 token 的单次前向传递。

That initial delay is called time-to-first-token (TTFT). Longer prompts mean longer prefills, which mean longer waits. Optimizing TTFT (chunked prefill, speculative decoding, prompt caching) is its own deep topic, but the dynamic is always the same: building the cache is expensive, reading from it is cheap.
那个初始的延迟被称为首字延迟 (Time-to-First-Token, TTFT)。越长的提示词意味着越长的预填充时间，也就意味着越长的等待。优化 TTFT（如分块预填充、推测解码、提示词缓存）本身就是一个深奥的话题，但其中的动态原理始终不变：构建缓存代价高昂，而从中读取则很廉价。

## Part 6: The Tradeoff
## 第六部分：权衡 (Tradeoff)

KV caching trades compute for memory. Every layer stores K and V vectors for every token. For Qwen 2.5 72B (80 layers, 32K context, hidden dim 8192), the KV cache for a single request can consume several gigabytes of GPU memory. At hundreds of concurrent requests, it often exceeds the model weights themselves.
KV 缓存是用内存换取算力。每一层都存储着每一个 token 的 K 和 V 向量。以 Qwen 2.5 72B（80 层，32K 上下文，隐藏层维度 8192）为例，单个请求的 KV 缓存就会消耗几 GB 的 GPU 内存。在数百个并发请求下，它往往会超过模型权重本身的体积。

This is why grouped-query attention (GQA) and multi-query attention (MQA) exist: share key/value heads across query heads, cut memory, and minimal quality loss.
这就是为什么会出现分组查询注意力 (GQA) 和多查询注意力 (MQA)：在查询头之间共享键/值头，从而减少内存占用，同时将质量损失降到最低。

It's also why doubling context length is hard. Double the window, double the KV cache per request, fewer concurrent users.
这也是为什么让上下文长度翻倍很难。窗口翻倍，每个请求的 KV 缓存翻倍，并发用户数就会减少。

There is another idea called Paged attention, which solves this, and I talked about it here recently:
还有一种叫做分页注意力 (Paged attention) 的方法可以解决这个问题，我最近在这里讨论过：

## tl;dr
## 总结

KV caching eliminates redundant computation during autoregressive generation. Previous tokens always produce the same K and V vectors, so you compute them once and store them. Each new token only needs its own Q, K, and V. Then, attention runs against the full cache.
KV 缓存消除了自回归生成过程中的冗余计算。之前的 token 总是产生相同的 K 和 V 向量，所以你只需要计算一次并存储它们。每个新 token 只需要自己的 Q、K 和 V。然后，注意力机制对着完整的缓存运行。

5x speedup in practice. The cost is GPU memory, which becomes the binding constraint at scale. Every LLM serving stack (vLLM, TGI, TensorRT-LLM) builds on this idea.
在实践中能带来 5 倍的提速。代价是 GPU 内存，在规模化时这成了硬性约束。每一个 LLM 服务栈 (vLLM, TGI, TensorRT-LLM) 都是建立在这个理念之上的。

That's a wrap!
讲解完毕！

If you enjoyed this tutorial:
Find me →  @_avichawla
Every day, I share tutorials and insights on DS, ML, LLMs, and RAGs.
如果你喜欢这篇教程：
来找我吧 → @_avichawla
每天，我都会分享关于数据科学 (DS)、机器学习 (ML)、大语言模型 (LLMs) 和 RAG 的教程和见解。