---
title: 研究N-gram思路
source: https://chatgpt.com/c/6b2f36fc-8b34-83e8-bfbe-c42223e1fc4f
---

# 研究N-gram思路

#### You:
<time datetime="2026-12-26T03:39:46.289Z" title="12/25/2026, 7:39:46 PM">19:39</time>

研究一下，似乎思路是ngram

- 📎 deshi发布HuggingFace测试模型Lunati_V1_30B_GGUF_基于Glimmer1_5实验10M上下文与En.md

#### ChatGPT:
<time datetime="2026-12-26T03:46:15.050Z" title="12/25/2026, 7:46:15 PM">19:46</time>

你的猜测是对的，而且比我一开始预想的更接近传统的 **N-gram Language Model**。

我不仅看了作者的技术说明和源代码，还直接读取了他发布的记忆表、分词器以及 GGUF 文件头，检查了全部 27,938 条事实的存储方式。

我的结论是，这个项目包含四项相对独立的技术，其中两项确实用到了 n-gram。

| 技术                     | 实际原理                                   | 我的评价                         |
| ------------------------ | ------------------------------------------ | -------------------------------- |
| Engramer 知识记忆        | 12-token 后缀查表 + 语义检索 + Logits 修正 | 有意思，而且非常容易复现         |
| Mugen 10M 上下文         | 历史分页、选择性召回、混合检索             | 值得深入研究                     |
| Lunati 强化学习          | RLVR + Rank-32 LoRA                        | 常规方法，有一些训练策略上的改进 |
| 无损缩减模型体积 20%-50% | 尚未公开具体实现                           | 目前不能从发布物验证             |

**其中最值得注意的发现是，Engramer 的实际实现远比它的名字暗示的简单。**

---

# 一、Engramer 到底是怎么工作的？

相关原始资料：

- [Lunati-V1-30B 完整模型](https://huggingface.co/deshihito/Lunati-V1-30B)
- [Engramer 技术说明](https://huggingface.co/deshihito/Lunati-V1-30B/blob/main/engramer/README.md)
- [实际推理源代码，只有约 150 行](https://huggingface.co/deshihito/Lunati-V1-30B/blob/main/engramer/lunati_engramer.py)
- [作者独立发布的 Engramer-SPEED 项目](https://github.com/deshihito/Engramer-SPEED)

它的基本思想是，将事实性知识存储在模型参数之外，在生成答案时直接干预下一个 token 的概率分布。

整个过程不需要对原模型进行反向传播。

## 1. 首先识别用户在问哪条知识

以作者自己的测试问题为例。

> Name the filmmaker who directed Yojimbo.

即《用心棒》的导演是谁？

程序依次执行以下操作。

1. 使用连续单词匹配识别主体 `Yojimbo`。
2. 分析问题类型、数字、日期和否定词。
3. 使用一个独立的 `paraphrase-multilingual-MiniLM-L12-v2` 嵌入模型计算语义相似度。
4. 使用字符级 bigram 的 Dice 相似系数辅助判断。
5. 通过一个经过校准的逻辑回归门控，判断是否应该启用外部知识。

我检查了实际发布的参数文件，门控阈值为 **0.8517425**。

一旦匹配成功，就会得到类似这样的结构化记录。

```json
{
  "id": "film:Q20475",
  "kind": "film",
  "name": "Yojimbo",
  "answer": "Akira Kurosawa"
}
```

这条记录确实存在于作者发布的 [facts.json](https://huggingface.co/deshihito/Lunati-V1-30B/blob/main/engramer/memory/facts.json) 中。

## 2. 接下来就是你猜测的 n-gram

源码中有两个关键常量。

```python
ORDER = 12

KEY = "Engramer record of one stored fact, relation {k}, subject {n} ->"
```

程序构造一个标准化的知识查询键，然后取最后 12 个 token。

接下来每生成一个 token，就将这个 token 加入查询键，再次取末尾 12 个 token 查表。

我直接解析了作者的二进制记忆表，找到了《用心棒》这条知识的完整生成路径。

| 步骤 | 查表得到的下一个 token | Token ID | Logits 加分 |
| ---- | ---------------------- | -------: | ----------: |
| 1    | `A`                    |       45 |  +15.160695 |
| 2    | `kira`                 |    61282 |  +15.160695 |
| 3    | ` K`                   |      590 |  +15.160695 |
| 4    | `uros`                 |    29075 |  +15.160695 |
| 5    | `awa`                  |     8922 |  +15.160695 |
| 6    | `<\|eot\|>`            |   200008 |  +15.160695 |

拼起来就是 **Akira Kurosawa（黑泽明）**。

连结束回答的 token 都提前存好了。

这里需要注意，12-token 后缀来自标准化知识键和已经生成的答案前缀。用户原始问题可以有不同的表达方式，只要前面的语义匹配成功，就会进入相同的查表路径。

## 3. 直接修改模型输出概率

普通 LLM 生成下一个 token 的概率是

$$
P(t_i)=\frac{e^{z_i}}{\sum_j e^{z_j}}
$$

Engramer 在此基础上加入外部记忆提供的偏置。

$$
P'(t_i)=
\frac{e^{z_i+\Delta_i}}
{\sum_j e^{z_j+\Delta_j}}
$$

而作者实际使用的典型偏置是

$$
\Delta_i=15.160695
$$

在 temperature 为 1 时，对应的相对赔率提升为

$$
e^{15.160695}\approx3,838,895
$$

**接近 384 万倍。**

假设某个目标 token 在原模型中的概率只有 0.01%，其他 token 都不调整，那么修正后的概率约为 99.74%。

这已经非常接近强制模型输出预存答案了。

当然，模型仍有可能生成不同的内容。一旦实际生成的答案偏离了预存答案前缀，修正就会停止。

---

# 二、我发现了一个更有意思的问题

我对作者发布的整个 [engramer.safetensors](https://huggingface.co/deshihito/Lunati-V1-30B/blob/main/engramer/memory/engramer.safetensors) 做了统计。

| 项目                           | 实际数值 |
| ------------------------------ | -------: |
| 原始事实数量                   |   27,938 |
| n-gram 最小长度                |       12 |
| n-gram 最大长度                |       12 |
| 不同的后缀键                   |  100,223 |
| 存储的下一 token 修正项        |  100,241 |
| 只有一个候选答案的键           |  100,205 |
| 有两个候选答案的键             |       18 |
| **所有修正权重的不同取值数量** |    **2** |
| 记忆表文件大小                 |  6.41 MB |
| 语义索引文件大小               | 98.45 MB |

这两个取值分别是：

- `15.16069507598877`
- `13.720328330993652`

我还检查了作者独立项目中的[拟合算法](https://github.com/deshihito/Engramer-SPEED/blob/main/src/engramer/_fit.py)。它采用带 L1 正则化的多项逻辑回归。

对于只有一个候选 token 的情况，根据其算法，偏置可以直接计算出来。

$$
\Delta=
\ln\left(
\frac{(1-\lambda)(V-1)}{\lambda}
\right)
$$

代入发布物中的参数：

- 词表大小 $V=202048$
- 正则化系数 $\lambda=0.05$

得到

$$
\Delta=15.1606946
$$

与实际发布的浮点数吻合。

## 这意味着什么？

由于程序在完成语义匹配后，实际上已经知道完整的正确答案，而且代码还会检查下一 token 是否等于预存答案中的目标 token，因此完全可以考虑简化为：

```python
if matched_fact:
    if generated_tokens == answer_tokens[:position]:
        logits[answer_tokens[position]] += 15.160695
```

我用发布的分词器数据重建了全部 27,938 条事实的规范答案路径。

| 复核项目                      |         结果 |
| ----------------------------- | -----------: |
| 逐 token 修正步骤，包含结束符 |      100,268 |
| 未找到对应表项的步骤          |            0 |
| 固定加分即可完全复现的步骤    |      100,232 |
| 加分数值存在差异的步骤        |           36 |
| **固定偏置复现率**            | **99.9641%** |

这是我本次研究中最重要的独立发现。

**对于这个特定发布版本，n-gram 修正表本身几乎可以被一个常数取代。**

真正承担知识识别工作的，是前面的语义检索、实体识别、知识库以及门控机制。

这里的 99.9641% 是在给定正确记录和匹配前缀的情况下，逐步修正数值的一致率。我没有运行完整的 30B 模型，也没有将这个数字当作实际问答准确率。

我把验证程序整理好了，只依赖 Python 标准库。

[(verify_lunati.py)](sandbox:/mnt/data/\(verify_lunati.py\))

---

# 三、它和 DeepSeek Engram 有什么区别？

作者明确表示自己的思路受到 DeepSeek Engram 的启发。

DeepSeek 的原始论文是 [Conditional Memory via Scalable Lookup](https://arxiv.org/abs/2601.07372)。

两者确实具有共同的思想基础，都希望将部分知识从昂贵的神经网络计算中分离出来，通过确定性查表进行访问。

但技术实现有很大的区别。

| 特性               | DeepSeek Engram    | Lunati Engramer        |
| ------------------ | ------------------ | ---------------------- |
| 查询依据           | 局部 token n-gram  | 语义路由后的规范化后缀 |
| 主要阶数           | 2-gram、3-gram     | 12-token 后缀          |
| 存储内容           | 学习得到的高维向量 | 下一 token 及其偏置    |
| 注入位置           | Transformer 中间层 | 最终输出 Logits        |
| 参与内部推理       | 可以               | 当前实现仅修正最终答案 |
| 需要训练记忆向量   | 是                 | 否                     |
| 可直接外挂现有模型 | 通常需要架构支持   | 可以                   |
| 更新事实的成本     | 相对较高           | 极低                   |

DeepSeek 的 Engram 通过多头哈希查找嵌入向量，再根据当前隐藏状态进行门控，将记忆信息融入模型内部计算。论文中的 Engram-27B 在第 2 层和第 15 层加入了相应模块。([arxiv.org](https://arxiv.org/html/2601.07372v1?utm_source=chatgpt.com))

两者在功能上最重要的差异，可以用一个问题说明。

> 《用心棒》的导演出生的年份，是不是闰年？

假设外部记忆中存储了导演姓名以及导演的出生年份。

DeepSeek 式的内部记忆原则上可以让模型在推理过程中使用这些信息。

Lunati 当前的 Engramer 主要在输出最终答案时生效，无法自然地将两条外部知识注入此前的推理过程。甚至可能因为问题结构复杂，直接无法通过门控。

因此我的判断是：

**DeepSeek Engram 更接近一种新的神经网络记忆架构。Lunati Engramer 更接近带语义检索的概率约束解码器。**

后者的优势是成本极低、知识可编辑、容易移植。

---

# 四、10M 上下文又是怎么实现的？

这里同样有你猜测的 n-gram。

作者实际上在 Lunati 之前就发布了一个独立项目，而且是 Rust 写的。

- [Mugen GitHub 仓库](https://github.com/deshihito/Mugen)
- [Mugen-Muse-glimmer1.5-GGUF](https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF)
- [Rust 核心检索算法 selector.rs](https://github.com/deshihito/Mugen/blob/246bc776e74137346593885b7d851b2b0cd6e43d/crates/mugen-core/src/selector.rs#L335-L395)

这个项目可以在不改变 Glimmer 权重的情况下工作。([Hugging Face](https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF?utm_source=chatgpt.com))

## 4.1 为什么选择 Glimmer 作为底座？

Meta 的 Muse Glimmer 1.5 架构天生比较适合做这件事。

| 参数             |    Muse Glimmer 1.5 |
| ---------------- | ------------------: |
| 参数量           | 29.6B，含视觉编码器 |
| Transformer 层数 |                  52 |
| 局部注意力层     |                  39 |
| 全局注意力层     |                  13 |
| Sliding Window   |               2,048 |
| Query Heads      |                  32 |
| KV Heads         |                   2 |
| Head Dimension   |                 128 |
| 原生上下文       |           1,048,576 |
| RoPE             |  仅局部注意力层使用 |

来源为 Meta 官方模型卡和配置文件。([Hugging Face](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B?utm_source=chatgpt.com), [meta-models/Muse-Glimmer-1.5-30B at main](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/config.json?utm_source=chatgpt.com))

最重要的是两个设计。

- 只有四分之一的层需要保留完整历史 KV。
- 全局注意力层没有使用 RoPE。

后者使得旧 KV 的重新组织和选择性召回在架构上更容易实现。

## 4.2 Mugen 将上下文分为三个区域

```mermaid
flowchart TD
    A["10M 历史上下文"] --> B["固定保留区域"]
    A --> C["历史分页存储"]
    A --> D["最近的上下文"]
    E["当前问题"] --> F["历史页检索与评分"]
    C --> F
    F --> G["召回相关历史页"]
    B --> H["实际参与注意力计算的窗口"]
    G --> H
    D --> H
    H --> I["生成下一个 token"]
    I --> D
```

我检查了 Lunati 自带的 [Python 实现](https://huggingface.co/deshihito/Lunati-V1-30B/blob/main/mugen_glimmer/modeling_mugen_glimmer.py)，默认参数如下。

| 参数                 |           默认值 |
| -------------------- | ---------------: |
| 常驻窗口上限         | 1,048,576 tokens |
| 固定保留前缀         |     4,096 tokens |
| 每个历史页           |       512 tokens |
| 最大召回页数         |              128 |
| 其中词汇匹配页数上限 |               32 |
| 每页代表性 Key 数量  |                4 |
| 生成时召回刷新间隔   |     约 64 tokens |
| 分块 Prefill         |     2,048 tokens |

也就是说，在历史上下文达到 10M 时，每个全局注意力层最多可以从已经移出的历史中重新召回：

$$
128\times512=65,536\text{ tokens}
$$

其他位置主要用于固定前缀和最近的上下文。

没有被召回的历史页，不能直接参与当前注意力计算。

## 4.3 这里的 n-gram 是如何使用的？

需要区分两个版本。

### Rust + llama.cpp 版本

我查看了作者的 Rust 源码。它在检索历史页时使用以下特征。

| 特征                 | 权重乘数 |
| -------------------- | -------: |
| Token unigram        |     1.00 |
| Token bigram         |     1.15 |
| Unicode 字符 trigram |     0.75 |
| 规范化数字           | 额外增强 |

之后结合在线 IDF、时间衰减、注意力先验、可选的 Key SimHash 相似度等信息进行评分。([GitHub](https://github.com/deshihito/Mugen?utm_source=chatgpt.com))

这里的 trigram 是三个 Unicode 字符，对中文、日文也具有一定的实用价值。

例如你在 300 万 token 前讨论过：

> SKU-193827 的库存同步出现异常。

现在再次提到 `193827`，这种检索机制就很容易找到原始记录。

### Python + Transformers 版本

这个版本更有研究价值。

除了基于 token 的 IDF 检索，它还会为每一页 KV 提取少量具有代表性的 Key 向量。

默认每页 512 个 token，只保留 4 个代表性 Key 用于初步评分，包括曾经获得高注意力的 Key 和聚类得到的代表向量。

然后使用当前 Query 与其计算近似注意力，判断应该召回哪些历史页。

这个方向与 Quest、InfLLM 等选择性稀疏注意力技术存在明显的思想联系。

**我认为 Mugen 比 Engramer 更值得你深入研究。**

特别是它的 Python 版本能够依据不同注意力层的 Query，分别召回不同的历史 KV。

---

# 五、10M 到底有多少含金量？

我认为目前的宣传明显领先于验证进度。

作者在上游项目中公开的验证情况为：

- BF16 模型使用 1,792 个常驻位置，在约 6,000 token 文档中成功找回开头埋设的信息。
- 保存会话、重启进程后再次成功找回。
- Q4_K_M 和 Q8_0 版本在 KV 位移一致性检查中遇到问题。
- 10M 位置偏移稳定性属于测试项目，尚不能证明真实 10M 长文本理解能力。([Hugging Face](https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF?utm_source=chatgpt.com))

而最新发布的 Lunati 主模型卡也承认，尚未测量经过强化学习后的长上下文召回能力。

还存在一个容易忽视的区别。

我检查了[实际的 llama.cpp 接入代码](https://github.com/deshihito/Mugen/blob/main/integrations/llamacpp/mugen_llama_cli.cpp#L40-L60)，它默认使用的物理窗口只有：

$$
256+5888+2048=8192
$$

同时，[召回内容发生变化时的代码](https://github.com/deshihito/Mugen/blob/main/include/mugen_llamacpp.hpp#L2582-L2639)会寻找最长公共前缀，重新计算发生变化的后缀，必要时甚至重新计算整个序列。

因此，结合你特别重视的 KV cache 命中率来看，这个实现还有相当大的优化空间。

## 对你的 GB10 有什么意义？

按照 Glimmer 的架构，假设使用 BF16 KV，局部注意力正确采用滑动窗口。

每个需要长期保存的 token 的 KV 占用为：

$$
13\times2\times2\times128\times2
=13,312\text{ bytes}
$$

| 上下文长度 | BF16 KV 理论占用 |
| ---------- | ---------------: |
| 128K       |         1.70 GiB |
| 256K       |         3.33 GiB |
| 512K       |         6.58 GiB |
| 1M         |        13.08 GiB |
| 10M        |       130.08 GiB |

以上按 1M = 1,048,576 计算，包含局部滑窗，未计运行时额外开销。

你的 GB10 有 128GB 统一内存，原生 1M 下的 KV 容量其实相当宽裕。

Mugen 的主要价值在于，更长时间的持续 Agent 会话、历史 KV 的 SSD 存储、跨进程恢复，以及减少对全部历史执行注意力计算的需求。

但需要注意，**常驻 KV 占用恒定，不代表整个系统的存储占用恒定。**

Python 实现仍然需要将被移出的 KV 保存到 CPU 内存或磁盘。对于 GB10 这种统一内存设备，要真正节约物理内存，需要使用磁盘卸载或对历史 KV 进一步压缩。

---

# 六、所谓少量 RL 时间获得知识可塑性

这一点我认为原推文容易让人产生误解。

根据 [Lunati 完整模型卡](https://huggingface.co/deshihito/Lunati-V1-30B#training)，实际训练方式为：

- 在全部 52 层语言模型的 Attention 和 MLP 上使用 Rank-32 LoRA。
- 使用可验证奖励强化学习（RLVR）。
- 训练任务包括模拟商业 API、代码测试、事实问答。
- 对首次尝试结果不一致的任务增加采样次数。
- 使用一张 B200，训练时间不足两小时，选择第 15 次更新的权重发布。
- 实际训练持续到 41 次更新，但后续版本没有取得更好的内部测试结果。

作者公开的评测数据如下。

| 测试项目               | Glimmer 1.5 | Lunati V1 |
| ---------------------- | ----------: | --------: |
| 商业工作流成功率       |       76.2% | **92.9%** |
| 编程成功率             |   **68.8%** |     66.7% |
| 数学正确率             |       90.6% | **96.9%** |
| 困难事实问答正确率     |   **10.0%** |      8.3% |
| 困难事实问答错误作答率 |       13.3% |  **3.3%** |

这些测试均未启用 Engramer，而且样本很小。

我对这些结果的解读是，强化学习可能让它更加擅长判断自己什么时候应该回答、什么时候应当承认不知道，以及如何完成工具调用任务。

并没有显示其参数内部的事实知识得到了增强。

另外，作者单独测试 Engramer 时，使用更早的 6,000 条知识库和 2-bit 模型，得到：

| 测试                | 未启用记忆 |  启用记忆 |
| ------------------- | ---------: | --------: |
| 32 个知识库内的问题 |       2/32 | **31/32** |
| 12 个知识库外的问题 |       3/12 |      3/12 |

这个结果确实证明外部记忆能够有效改变输出。

但考虑到前面分析的 Logits 加分幅度，这个结果也完全符合预期。

目前发布的证据无法证明存在某种特殊的、专门修改底座内部 Engram 的强化学习算法。

---

# 七、最初提到的无损压缩 20%-50% 呢？

这件事我也专门核查了。

原推文中，作者其实已经说明，当前测试模型尚未应用那项轻量化技术。

我直接比较了他的两份 Q4_K_M 文件头。

| 项目            | Mugen Glimmer 1.5 |      Lunati V1 |
| --------------- | ----------------: | -------------: |
| GGUF 声明上下文 |         1,048,576 |      1,048,576 |
| 张量数量        |               731 |            731 |
| 语言模型参数量  |    27,854,794,240 | 27,854,794,240 |
| BF16 文件大小   |         55.726 GB |      55.726 GB |
| Q8_0 文件大小   |         29.613 GB |      29.613 GB |
| Q4_K_M 文件大小 |         19.246 GB |      16.935 GB |

Q4_K_M 确实缩小了约 12%。

但是我进一步检查了每一个张量的量化类型。

| 张量类型 | Mugen | Lunati |
| -------- | ----: | -----: |
| F32      |   313 |    313 |
| Q8_0     |   262 |      0 |
| Q6_K     |     0 |     53 |
| Q4_K     |   156 |    365 |

量化类型编号依据 ggml 官方定义。([GitHub](https://github.com/ggml-org/llama.cpp/blob/master/ggml/include/ggml.h?utm_source=chatgpt.com))

两者的张量名称和对齐后的张量形状全部一致。

因此，现有文件大小差异可以通过混合量化策略解释。这次发布没有展示推文里提到的独立于量化的模型压缩技术。

---

# 八、我的最终判断

我认为作者真正值得重视的核心思想，是以下这种分工。

> 神经网络负责推理、泛化和决策，确定性的外部存储负责准确记忆，检索系统负责决定哪些记忆应该参与当前计算。

这个方向非常有价值。

尤其是对于本地模型，完全有可能通过增加低成本的 SSD、内存以及少量检索计算，换取部分原本需要增加模型参数才能获得的能力。

我的主观判断如下。

| 判断                                                                                                              |    概率 |
| ----------------------------------------------------------------------------------------------------------------- | ------: |
| 保留 Engramer 的路由机制，用固定 Logits 偏置替代其当前 n-gram 表，在同类英文事实问答中准确率变化不超过 1 个百分点 | 90%-95% |
| Mugen 在包含大量明确标识符的超长 Agent 会话中具有实际工程价值                                                     | 75%-90% |
| 当前版本能在真实 10M 多文档推理中保持接近原生 1M 的任务准确率                                                     | 10%-25% |
| 作者另有方法能在多个不同架构上独立于量化缩减 20%-50% 体积，同时保持广泛任务能力基本不变                           | 10%-20% |

后两项最能改变我判断的证据，是公开压缩算法、独立复现实验，以及真实 10M 输入下的多跳检索和跨文档推理测试。

**至于是否值得在你的 GB10 上部署，我暂时不会用 Lunati 替换现有主力模型。**

但我会重点关注作者的 [Mugen](https://github.com/deshihito/Mugen) 项目。它采用 Rust 实现核心逻辑，而且解决的问题恰好与你关注的长上下文、KV 复用、SSD 卸载、长时间 Agent 会话高度重合。

相较之下，Engramer 当前版本的技术原理已经相当清楚了。你甚至可以自己用 Rust 写一个类似的实现，并且将它改造成更适合企业内部 SKU、库存、订单、客户信息等结构化知识的外挂记忆系统。

**来源:**

- [arxiv.org](https://arxiv.org/html/2601.07372v1?utm_source=chatgpt.com)
- [Hugging Face](https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF?utm_source=chatgpt.com)
- [GitHub](https://github.com/deshihito/Mugen?utm_source=chatgpt.com)


#### You:
<time datetime="2026-12-26T04:03:29.329Z" title="12/25/2026, 8:03:29 PM">20:03</time>

我其实更关注他如何实现无损压缩，因为压缩后对内存需求和速度都有很大提升

#### ChatGPT:
<time datetime="2026-12-26T04:09:54.222Z" title="12/25/2026, 8:09:54 PM">20:09</time>

我又去翻了作者在原帖下面的回复，**这次找到了非常关键的信息，你最初关于 n-gram 的猜测很可能确实与模型压缩本身有关。**

作者在被问及技术原理时，明确给出了提示：

> ヒント:Engram

即「提示：Engram」。[作者原始回复](https://x.com/deshihito_lv6/status/2136380122404180078) ([teapawt](https://xitter.gq/deshihito_lv6/status/2136380122404180078?utm_source=chatgpt.com))

而且他后来又透露了几个信息。

| 时间顺序     | 作者透露的信息                                                |
| ------------ | ------------------------------------------------------------- |
| 最初         | 独立于量化，缩减模型 20%-50%                                  |
| 随后         | 准备发布 LFM3-1.38B 和 Gemma4-13B-A3B                         |
| 再后来       | LFM3 被缩减到了 0.88B，准确率甚至有所提高，考虑发布 0.5B 版本 |
| 最新技术进展 | 声称几个小时内已经可以缩减 75%，计划发布技术报告              |

来源为作者的后续回复。([teapawt](https://xitter.gq/deshihito_lv6/status/2136380656683028684?utm_source=chatgpt.com), [teapawt](https://xitter.gq/deshihito_lv6/status/2136421785461780483?utm_source=chatgpt.com), [teapawt](https://xitter.gq/deshihito_lv6/status/2136434119429292315?utm_source=chatgpt.com))

不过，当有人从香农信息熵的角度质疑他是否真的实现了无损压缩时，他也承认自己对此有所怀疑，正在进一步研究。([teapawt](https://xitter.gq/deshihito_lv6/status/2136417881256837205?utm_source=chatgpt.com))

结合这些信息，我对其技术原理有了一个更具体的判断。

# 一、我认为他最可能实现了什么？

我的主观概率分配如下。

| 可能的技术路线                                                                           |    概率 |
| ---------------------------------------------------------------------------------------- | ------: |
| 利用 Engram 思路识别并结构化剪除承担静态知识记忆的 FFN 神经元或 MoE 专家，再进行知识补偿 | **50%** |
| 使用常规结构化剪枝，另外外挂 Engram 恢复部分能力                                         | **25%** |
| 矩阵分解、权重共享、神经元合并等其他参数缩减技术                                         |     15% |
| 真正逐比特可逆的权重压缩                                                                 |      5% |
| 其他情况                                                                                 |      5% |

我最倾向于第一种。

主要有三个理由。

1. 作者已经明确提示 Engram。
2. 他给出的数字是模型参数量的变化，例如 26B → 13B、1.73B → 0.88B。
3. 两张 T4、不到两小时的处理成本，非常符合少量校准数据驱动的结构化剪枝和知识补偿。

还有一个值得注意的地方。他甚至声称，对 Kimi 应用这项技术可能可以削减约 600B 参数，只是自己没有足够的 GPU。([teapawt](https://xitter.gq/deshihito_lv6/status/2136378338881282187?utm_source=chatgpt.com))

这进一步支持了上述判断。

---

# 二、为什么 Engram 有可能用于模型压缩？

这需要回到 Transformer 的 FFN 本质。

一个典型的 SwiGLU FFN 可以表示为：

$$
\mathrm{FFN}(x)=W_d
\left[
\mathrm{SiLU}(W_gx)\odot W_ux
\right]
$$

在普通的大语言模型中，FFN 承担着大量事实记忆、模式识别和特征变换工作。

例如：

- 法国的首都是巴黎。
- 《用心棒》的导演是黑泽明。
- Rust 的 `Result` 有 `Ok` 和 `Err` 两个变体。
- 某个特定英文短语通常如何续写。

这些关联中，有一部分具有很强的静态特征。

DeepSeek 的 Engram 论文提出，可以利用低成本的 n-gram 查表操作承担部分静态记忆，使神经网络将更多计算资源用于需要上下文理解和推理的任务。([arxiv.org](https://arxiv.org/abs/2601.07372?utm_source=chatgpt.com), [vLLM](https://docs.vllm.ai/en/v0.35.0/features/engram/?utm_source=chatgpt.com))

由此可以进一步提出一个很自然的问题：

**既然已有模型的大量参数承担着静态记忆功能，能不能把这些功能提取出来，然后直接删除对应的参数？**

我认为作者很可能就在探索这个方向。

## 一种可能的实现方案

以下是我根据公开线索逆推的技术方案，尚未得到作者确认。

```mermaid
flowchart TD
    A["原始预训练模型"] --> B["使用校准语料执行前向传播"]
    B --> C["记录各层 FFN 神经元的激活"]
    C --> D["统计激活与局部 n-gram 的关联"]
    D --> E["可由局部模式预测的激活"]
    D --> F["高度依赖全局上下文的激活"]
    E --> G["构建外部条件记忆表"]
    E --> H["结构化删除对应神经元或专家"]
    F --> I["保留承担动态计算的参数"]
    G --> J["缩小后的模型"]
    H --> J
    I --> J
    J --> K["少量校准或蒸馏恢复"]
```

例如，对于某层的某个神经元，可以统计：

$$
R_j^2=
1-
\frac{
\mathbb E[(a_j-\mathbb E[a_j\mid g])^2]
}{
\operatorname{Var}(a_j)
}
$$

其中：

- $a_j$ 是该神经元的激活值。
- $g$ 是当前位置的局部 n-gram。
- $R_j^2$ 表示局部 n-gram 能够解释多少激活变化。

假如一个神经元在独立测试语料上的 $R_j^2$ 达到了 0.99，那么它的绝大部分激活变化都可以由局部 token 模式预测。

理论上就可以尝试将其替换为查表操作。

进一步，还可以直接拟合被删除部分的输出残差：

$$
M(g)\approx
\mathbb E[
\mathrm{FFN}_{original}(x)
-
\mathrm{FFN}_{pruned}(x)
\mid g]
$$

最终得到：

$$
\mathrm{FFN}_{new}(x)
=
\mathrm{FFN}_{pruned}(x)+M(g)
$$

这里最困难的是控制记忆表体积、避免误匹配，以及防止误差在几十层 Transformer 中累积。

事实上，微软研究院今年已经发表了一个相当接近的研究方向 [Memory Grafting](https://arxiv.org/abs/2605.20948)，通过离线运行模型，提取常见 n-gram 对应的隐藏状态，再将其作为条件记忆供另一个模型使用。([arxiv.org](https://arxiv.org/abs/2605.20948?utm_source=chatgpt.com))

而 deshi 自己的 [Engramer-SPEED](https://github.com/deshihito/Engramer-SPEED#experimental-intermediate-layer-insertion) 也已经实现了实验性的 Transformer 中间层记忆注入，以及通过岭回归拟合隐藏状态修正。

所以他确实具备一些相关的技术基础。

---

# 三、我从他的参数量中发现了一个非常有意思的规律

我直接读取了 LiquidAI 官方 LFM3-1.7B 的 safetensors 文件头，检查了每一个张量的形状。

模型的真实参数量为 **1,728,801,536**。

其架构如下。([LiquidAI/LFM3-1.7B at main](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json?utm_source=chatgpt.com))

| 配置                  |   数值 |
| --------------------- | -----: |
| 层数                  |     24 |
| Hidden Size           |  2,048 |
| FFN Intermediate Size |  7,680 |
| 每层 FFN 权重矩阵     |      3 |
| 总参数量              | 1.729B |
| FFN 参数量            | 1.132B |
| FFN 占比              |  65.5% |

假设我们只对 FFN 进行结构化剪枝，其他部分完全不变。

那么可以得到以下结果。

| FFN 中间维度 | 剩余总参数量 | 作者公布的数字 |
| -----------: | -----------: | -------------: |
|        7,680 |      1.7288B |           原版 |
|        5,312 |  **1.3796B** |      **1.38B** |
|        1,920 | **0.87945B** |      **0.88B** |
|            0 |      0.5963B |              - |

尤其是第二次压缩。

$$
7680\times25\%=1920
$$

恰好保留四分之一的 FFN 中间维度，就会得到作者声称的 **0.88B 模型**。

这个数字非常有意思。

不过，许多不同的结构组合都能产生相似的总参数量，所以它只能作为支持性证据。如果作者真的发布 0.5B 版本，那么仅仅剪除 FFN 已经不够了，还必须动到其他部分。

## Qwen3.8-27B 同样可以解释

Qwen3.8-27B 的官方配置为：

- 64 层
- Hidden Size 5,120
- FFN Intermediate Size 17,408 ([Qwen/Qwen3.8-27B at main](https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json?utm_source=chatgpt.com))

仅 FFN 就占据：

$$
64\times3\times5120\times17408
\approx17.11B
$$

假设将 Intermediate Size 从 17,408 缩小到 9,984，就可以删除约 7.30B 参数。

模型自然就进入了 20B 左右的区间。

而且这一操作可以与 NVFP4、FP8、GGUF 等量化方式叠加。

## Gemma4-26B-A4B 更容易解释

Gemma4-26B-A4B 每层有 128 个路由专家，每次激活 8 个。([google/gemma-4-26B-A4B-it at main](https://huggingface.co/google/gemma-4-26B-A4B-it/blob/main/config.json?utm_source=chatgpt.com))

根据其实际配置计算：

| 每层保留专家 | 每次激活专家 | 估算总参数量 |
| -----------: | -----------: | -----------: |
|          128 |            8 |       25.81B |
|           96 |            8 |       20.10B |
|           64 |            8 |       14.39B |
|           56 |            8 |   **12.96B** |
|           56 |            4 |   **12.96B** |

同样可以非常容易地构造出接近作者最初声称的 13B-A4B 的模型。

而他后来又将名称改成了 13B-A3B，意味着他可能还进一步减少了每次激活的参数量，或者缩小了专家内部的 FFN 宽度。

---

# 四、这种程度的压缩真的可以不损失能力吗？

这里已经有相当有价值的独立研究可以用来判断。

## 1. AMD 已经在同一个 Gemma4 模型上实现了类似效果

[AMD 官方发布的 Gemma4 REAP-50](https://huggingface.co/amd/gemma-4-26B-A4B-it-reap-50-llmcompressor)

它使用的是 REAP（Router-weighted Expert Activation Pruning）。

其做法是使用校准数据，综合专家被路由选中的概率以及其实际输出的重要性，对专家进行排序，删除贡献最低的一半。

整个过程保留 BF16 精度。

| 指标                 |   原版 | 压缩版 |
| -------------------- | -----: | -----: |
| 参数量               |  25.8B | 14.38B |
| 每层专家数           |    128 |     64 |
| 每次激活专家数       |      8 |      8 |
| GSM8K                | 94.39% | 90.90% |
| 能力保留率（该测试） |   100% | 96.30% |

只用了 128 个英文聊天校准样本。([Hugging Face](https://huggingface.co/amd/gemma-4-26B-A4B-it-reap-50-llmcompressor?utm_source=chatgpt.com))

## 2. 甚至已经有论文证明，删除一半专家后编程能力没有显著下降

今年 7 月的论文：

[Half the Experts, All the Code](https://arxiv.org/abs/2607.16721)

研究对象正好包括：

- Gemma4-26B-A4B
- Qwen3.6-35B-A3B

研究人员发现，在针对编程进行领域剪枝后，两种模型都可以删除约一半的专家，同时在主要编程测试中没有出现统计显著的能力下降。

损失主要集中在编程以外的能力上。([arxiv.org](https://arxiv.org/abs/2607.16721?utm_source=chatgpt.com))

这点非常重要。

**局部任务上实现近乎无损的 50% 压缩，已经有独立研究支持。**

但通用模型在数学、代码、中文、日文、事实知识、长上下文、工具调用等所有方面同时保持原有水平，难度要高得多。

---

# 五、真正的无损压缩能做到什么程度？我实际测试了

考虑到你目前主要使用 NVFP4，我专门对比了以下两个官方模型。

- [Qwen3.8-27B BF16](https://huggingface.co/Qwen/Qwen3.8-27B)
- [NVIDIA Qwen3.8-27B NVFP4](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4)

我从第 0、32、63 层的 gate、up、down 三种 FFN 矩阵中，各抽取了 1,048,576 个权重，共计 9 组样本。

对 BF16，我将指数位与符号、尾数拆开后分别压缩。

对 NVFP4，我将打包后的 FP4 权重以及对应的 FP8 缩放因子分别压缩。

全部样本均通过了逐字节解压还原校验。

| 压缩方法                         |            BF16 |          NVFP4 |
| -------------------------------- | --------------: | -------------: |
| 直接使用 DEFLATE                 |     节省 20.86% |     节省 5.37% |
| 拆分数据布局后压缩               | **节省 30.57%** | **节省 5.39%** |
| 按拆分后各字节流的零阶信息熵估算 |     节省 34.14% |     节省 6.94% |

最后一行只反映这种统计模型下的编码潜力，不是所有可能算法的理论极限。

实验程序已整理好：

[(probe_qwen_compression.py)](sandbox:/mnt/data/\(probe_qwen_compression.py\))

这意味着：

- BF16 模型实现真正无损的 20%-30% 体积缩减，相当现实。
- 已经量化成 NVFP4 的模型，再通过普通无损编码节省 20%-50%，难度非常高。

所以我认为 deshi 的技术大概率涉及真正的参数删除或替代。

---

# 六、对于你的 GB10，到底能提速多少？

这里是我认为对你最有实际价值的部分。

我读取了 NVIDIA 官方 Qwen3.8-27B-NVFP4 的全部 safetensors 文件头。

这个版本实际上采用了 NVFP4、FP8 和 BF16 混合精度。([huggingface.co](https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4/tree/main?utm_source=chatgpt.com))

| 权重组成            |     实际占用 |
| ------------------- | -----------: |
| FFN 的 FP4 权重     |      8.56 GB |
| FFN 的 FP8 缩放因子 |      1.07 GB |
| 其他 FP8 权重       |      7.21 GB |
| Token Embedding     |      2.54 GB |
| 视觉编码器          |      0.92 GB |
| MTP                 |      0.85 GB |
| LM Head 等其他部分  |      0.77 GB |
| **总计**            | **21.92 GB** |

假设作者的方法确实能够将 FFN 从 17,408 缩小至 9,984，并保持现有量化格式。

那么：

- 原始权重占用约 21.92 GB。
- 压缩后约 17.82 GB。
- **释放约 4.11 GB 内存。**

这还没有扣除可能需要的外部记忆表。

按 GB10 的 273 GB/s 内存带宽计算，并结合 Qwen3.8 的 16 层全局注意力架构，可以估算单流解码的理想带宽上限。([DGX Spark User Guide](https://docs.nvidia.com/dgx/dgx-spark/hardware.html?trk=article-ssr-frontend-pulse_little-text-block\&utm_source=chatgpt.com), [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B?utm_source=chatgpt.com))

| 使用情景      |    压缩前 |    压缩后 |  理论提速 |
| ------------- | --------: | --------: | --------: |
| 极短上下文    | 15.50 t/s | 20.22 t/s | **30.4%** |
| 150K，BF16 KV |  9.95 t/s | 11.70 t/s |     17.6% |
| 200K，BF16 KV |  8.89 t/s | 10.26 t/s |     15.4% |
| 200K，FP8 KV  | 11.30 t/s | 13.61 t/s | **20.5%** |
| 220K，FP8 KV  | 11.00 t/s | 13.18 t/s |     19.8% |

这是按照权重和 KV 读取量计算的理论估算，未加入推测解码、计算开销和实际内存带宽利用率。

对于你常用的 150K-220K 上下文，收益会比短上下文小，因为随着上下文变长，KV cache 本身也会消耗大量带宽。

不过释放的 4.11 GB 内存还可以容纳约：

- 62,640 个 BF16 KV tokens。
- 125,280 个 FP8 KV tokens。

对你的多并发需求而言，相当有价值。

### MoE 模型还要另算

假如把 26B-A4B 压缩成 13B-A4B，单流解码速度很可能变化不大，因为每个 token 仍然激活相近数量的参数。

但是在你喜欢的高并发场景下，情况有所不同。

假设每个 token 独立且均匀地选择 8 个专家，16 路并发时，每层需要访问的不同专家数量的数学期望为：

$$
E_{\mathrm{used}}=E\left[1-\left(1-\frac8E\right)^{16}\right]
$$

| 总专家数 | 单流访问 | 16 路并发访问 |
| -------: | -------: | ------------: |
|      128 |        8 |         82.42 |
|       64 |        8 |         56.44 |
|       56 |        8 |         51.25 |

在理想的批处理权重复用条件下，专家部分的读取流量可以降低约 31%-38%。实际收益还取决于路由分布和推理引擎。

---

# 七、已经存在的真正无损且能够加速的技术

这次我还找到了两个值得你关注的项目。

### [ZipServ](https://arxiv.org/abs/2603.17435)

通过重新设计适合 GPU 并行执行的无损权重编码格式，将解压与矩阵运算融合。

论文报告：

- 模型体积最多减少 30%。
- 相对于 cuBLAS，部分内核最高加速 2.21 倍。
- 相对于 vLLM，端到端平均加速 1.22 倍。([arxiv.org](https://arxiv.org/abs/2603.17435?utm_source=chatgpt.com))

### [NF12 - NyoomFloat12](https://github.com/dphnAI/nf12)

这个尤其值得关注，因为它测试了与你的 GB10 具有相似内存带宽特征的 Jetson Thor。

| Qwen3-8B              |      BF16 |      NF12 |
| --------------------- | --------: | --------: |
| 权重占用              | 15.27 GiB | 11.49 GiB |
| Jetson Thor 单流速度  |        1× |     1.32× |
| RTX PRO 6000 单流速度 |        1× |     1.25× |

以上为项目方公布的测试结果，尚不能直接套用到 GB10。([GitHub](https://github.com/dphnAI/nf12?utm_source=chatgpt.com))

反过来，今年 12 月的一篇 NVFP4 研究发现，即使将缩放因子无损压缩 44.9%，权重与缩放因子的合计读取量也仅减少约 5%，最终单流解码速度还下降了 3.5%。([arxiv.org](https://arxiv.org/html/2612.19178v1?utm_source=chatgpt.com))

这正是解压开销可能抵消带宽收益的实例。

---

# 八、我的最终判断

我现在认为 deshi 的技术比上一轮判断的更值得关注，尤其是找到了他亲口给出的 Engram 提示之后。

但对于不同层次的技术突破，我会给出不同的概率。

| 技术主张                                            | 我的主观概率 |
| --------------------------------------------------- | -----------: |
| 不依赖量化，减少 20% 参数，在常见测试上几乎没有退化 |      75%-85% |
| 删除 50% MoE 参数，在指定领域几乎没有退化           |      85%-95% |
| 删除 50% Dense 参数，同时保持广泛通用能力           |      15%-25% |
| 删除 75% 参数，同时保持广泛通用能力                 |        3%-8% |
| 可以和 NVFP4 叠加，进一步显著降低内存占用           |      70%-85% |
| 对已经量化的 NVFP4 权重实现逐比特可逆的 50% 压缩    |      低于 2% |

**我最看好的是「结构化剪枝 + 条件记忆补偿 + NVFP4」这条组合路线。**

因为量化减少每个参数的存储成本，结构化剪枝减少实际参与计算的参数数量，而条件记忆可以尝试恢复被删除的静态知识。三者在原理上有很好的互补性。

假如这条路线最终能够比较普遍地实现 30%-50% 参数缩减，并且将广泛任务能力损失控制在 1%-3% 以内，那么对于 GB10 这种内存容量相对充裕、内存带宽相对有限的设备，我认为它的价值完全可能超过下一代单纯的低比特量化技术。

**来源:**

- [teapawt](https://xitter.gq/deshihito_lv6/status/2136380122404180078?utm_source=chatgpt.com)
- [arxiv.org](https://arxiv.org/abs/2601.07372?utm_source=chatgpt.com)
- [vLLM](https://docs.vllm.ai/en/v0.35.0/features/engram/?utm_source=chatgpt.com)
- [LiquidAI/LFM3-1.7B at main](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json?utm_source=chatgpt.com)
- [DGX Spark User Guide](https://docs.nvidia.com/dgx/dgx-spark/hardware.html?trk=article-ssr-frontend-pulse_little-text-block\&utm_source=chatgpt.com)
- [GitHub](https://github.com/dphnAI/nf12?utm_source=chatgpt.com)
