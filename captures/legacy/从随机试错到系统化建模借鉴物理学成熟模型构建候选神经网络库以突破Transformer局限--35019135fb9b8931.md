# Summary

作者指出当前AI模型开发充满随机性，从RNN到Transformer再到世界模型，多依赖试错与基准测试。提出建立候选模型库，尤其从物理学中汲取灵感，将成熟物理模型转化为可训练神经网络，系统化替代随机架构选择，以应对Transformer在长序列等场景的局限。


---

# @snowboat84
**snowboat**

Have you noticed how random it often feels to build AI models? 

Take language models as an example. First we had RNNs, then LSTMs, then Transformers came along, worked better, and everyone switched. After that the field split into encoders and decoders. BERT became the center of attention for a while. Then GPT took over, people started talking about “emergent abilities” and scaling laws. But underneath all of this, the theoretical grounding is still thin. A lot of model building is still trial and error.

The same thing is happening now with world models. People are trying to break out of the current LLM paradigm, but again, much of the work follows the same pattern: build something randomly, try to scale it, benchmark it, and see what happens.

In practice, model design today often comes down to three moves: (1) Take an existing model and modify it a little. (2) Reuse something you built before because it seems close enough to the new problem. (3) Invent a new architecture and try it, without really knowing whether it will work. Whether a model becomes important then depends on benchmarks, compute, timing, and luck. It does not necessarily mean the model is closer to some deeper underlying truth.

Transformers look dominant right now, but we do not really know how long that dominance will last, or where their hard limits are. A few years from now, large language models may hit a wall, and the field may have to start searching again.

On the other hand, our idea is simple: build a library of candidate models, so this random model selection process becomes more systematic.

Physics is a natural place to start. Many important AI models already have roots in physics, especially in many-body systems. The Boltzmann machine and restricted Boltzmann machine were inspired by the Ising model. Energy-based models came from statistical mechanics. Diffusion models, now used for image and video generation, also have deep connections to physics.

Physics is a huge library of mature models, and many of them have never really been tried as trainable neural architectures. Transformers may dominate today, but they are not good at everything. Give them inputs far longer than what they saw during training, and they often break down. The places where Transformers struggle may be exactly where some physics-inspired model has an advantage.

Instead of buying lottery tickets of random models and hoping one architecture works, we want to make this more engineered.

Let us take mature physics models one by one. Turn them into trainable networks. Test them against mainstream architectures. Record which model works best for which kind of task. Then the next time we need a new model, we do not have to improvise from scratch. We can look it up.

I have started by putting every candidate physics model I could think of into one table, and I opened a repo to work through them one cell at a time. 👇
