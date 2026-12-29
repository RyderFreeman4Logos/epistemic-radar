# Summary

高露洁与PyMC Labs发布论文，提出语义相似度评分法，让大语言模型扮演不同人口统计特征的消费者，通过生成原始想法并由语义模型转化为数值评分。该方法在57项真实企业调查和9300份人类回复的对比中，达到约90%的人类重测信度，能精准模拟不同年龄和收入群体对价格变化的反应，并提供比真实人类更深入的定性反馈。这将颠覆传统市场调研行业，实现隔夜模拟千次定向客户访谈和即时A/B测试定价。

Source: https://pbs.twimg.com/media/HKjFMJLbEAErZLz.png?name=orig


---

# @HowToAI_
**How To AI**

A toothpaste company has quietly killed the entire market research industry and nobody is talking about it.

Colgate published a paper showing you can predict real purchase intent at 90% accuracy by simply asking LLMs to roleplay customers.

And this is beyond insane.

If you ask an AI, "Rate this product from 1 to 5," it gives safe, middle-of-the-road garbage.

So researchers invented a method called Semantic Similarity Rating (SSR).

Instead of asking the AI for a number, they asked it to roleplay.

They gave the LLM a demographic profile. They showed it a product concept. And they asked it to write down its raw, unfiltered thoughts.

Then, they used a semantic model to translate those written thoughts into a numerical score.

The results are staggering.

Tested against 57 real corporate surveys and 9,300 actual human responses, the synthetic AI consumers matched real human buying behavior with 90% reliability.

They perfectly mirrored how different age brackets and income levels react to price changes.

And they provided detailed, qualitative feedback that was deeper and more critical than what actual humans wrote.

This destroys the economics of traditional market research.

You don't need to wait a month to see if a product will sell.

You can simulate 1,000 hyper-targeted customer interviews overnight.

You can A/B test pricing across every demographic instantly.

![image](https://pbs.twimg.com/media/HKjFMJLbEAErZLz.png?name=orig)

---

Paper: http://arxiv.org/abs/2510.08338

I wrote "90% accuracy." That's not quite right. The real number is correlation attainment, the AI panel hits ~90% of human test-retest reliability, i.e. ~90% of the way to how consistent real people are with their own answers on a retest. Different claim, and honestly a more impressive one.

Two more things I should've been precise about:

- it measures survey purchase intent
- it only works best in categories the model already knows well

PyMC Labs + Colgate-Palmolive, 2025
