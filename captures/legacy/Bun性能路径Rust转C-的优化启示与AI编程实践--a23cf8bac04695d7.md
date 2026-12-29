# Summary

本文解析Bun项目将关键性能路径从Rust迁移至C++的PR。作者指出这非语言之争，而是为将编译器隐式向量化契约显式化，以解决macOS LTO下的性能退化问题。核心教训是：性能优化不应依赖优化器的隐式分支，需明确控制流；且需警惕过细粒度导致的SIMD调度开销。此外，PR展示了AI编程的最佳实践：AI需遵循人类设定的具体基准与实施顺序，以外部实在数据为仲裁者，避免幻觉与局部最优。


---

# @blackanger
**AlexZ 🦀** | Tue May 26 00:20:23 +0000 2026

这是一个很好的学习机会，你却拿它来制造语言之争。 

这个 PR 里 「Why」的部分很清楚地写了「为什么把 Rust 换成 Cpp」。这里的重点并非语言之争，不是哪个语言好与坏，只有适合不适合特定场景。

这根本不是一个"语言迁移"PR（没必要带节奏搞语言之争），这是一个"把性能关键路径上所有隐式契约：优化器契约、SIMD 粒度契约、ICU 外部依赖契约，逐个变成显式契约"的 PR。 

（其实我认为从 zig 转 rust 本身，也是隐式变成显式的一个过程）。

------

向量在 Zig 里也是同样的契约，Issue #8782 就是关于"全代码库从 Vector 迁移到 Google Highway"的。

这个 PR 里真正的重点是：性能关键路径上的隐式编译器契约是不可靠的。

原 Rust 实现用 u8x16、u16x8 这类"向量"类型，但本质上是 scalar for 循环，靠 LLVM 的 SLP autovectorizer 把它在编译时识别成向量指令。

这里存在一个隐式契约：源代码暗示"我希望这里被向量化"，编译器领会意图后帮你转译。这个契约在常规构建里大致成立，但在 macOS LTO 下崩了，ld64.lld 的 pass pipeline 不跑 SLP pass。结果是同样的源码，在 macOS LTO 二进制里直接退化为纯标量循环。

而且这个 PR 还有上下文（见 “相关pr部分”）。PR #31348 和 #31349 是为了绕过这个 macOS LTO 问题做的"构建侧 workaround"，也就是说，Bun 团队已经在工具链层面打过补丁了。 从 Rust 改为 Cpp 这个决策算是想从根上解决问题：与其在 LTO pipeline 里跟优化器谈判，不如把 SIMD 写死。

之后，性能不再由「编译器今天心情如何」决定，而是由「运行时 CPU 实际能力」决定。

（这里选 Cpp 做这件事，是因为 bun 当前的环境整套构建配置、dynamic dispatch 框架、baseline 符号 allowlist 机制都已经在 C++ 这边搭好了。 Rust 完全能做同样的事，但是工作量就相对更大）

这个 PR 给我们的一个借鉴可以提纯为一条 SIMD 优化规则给 AI ： 「不要让性能依赖一条隐藏的优化器分支，把分支提到显式控制流里」。

从 Bun 作者 @jarredsumner 的 review 反馈里也能看出，

“every escape sequence costs three separate dynamically-dispatched SIMD kernel calls that each examine fewer than 8 useful bytes”，每个 escape sequence 都在三次 SIMD kernel 入口上付 indirect dispatch、prologue、movemask 的常数开销，而每次实际处理的字节数比开销还少。

从 pr 的性能基准能看出来，Rust 实现就是个 memchr 循环，没有 dispatch 开销，在密集 escape 上反而赢了。

这是一个非常深的设计教训：SIMD 的收益是用"批量处理"换"分支预测和内存访问的摊销"，而 dispatch overhead 是常数。当你把"批量"切分到比 dispatch 开销还小的粒度，SIMD 就退化成纯粹的负债。这不是 SIMD 错了，是 SIMD 边界画错了。

这里最值得学习的是，Jarred 给的修复方案是教科书级的 simdjson stage-1 技巧：「不要"看到 escape 才调用 scanner",而是每个 32/64 字节块都做同一件事」。然后性能从 0.75倍直接拉到 2.92 倍。

这提示我们，把"什么时候用 SIMD"和"用 SIMD 做什么"分开思考。

最后，这个 PR 里还有 人机协作 harness 可学习的点。

虽然 PR 提交者是 robobun 这个 AI Agent 机器人，但 reviewer 是人类（Jarred，bun 作者本人）。

这个 PR 第一版里，Jarred 拒绝了 robobun 含糊其词的 benchmark ，因为里面没有详细区分更细的输入维度， Jarred 直接把"parity"这个含糊词拆成了 0.92×、0.75× 两个具体数字。

这给我们的启示是，「含糊的 AI 自评 不如 具体的(人类or其他 ai)他评」。

reviewer 提供了不仅是问题清单，也提供了实施顺序，agent 服从这个顺序而不是凭自己判断重排任务优先级。

（这里其实可以反映出一个问题：经验丰富的开发者用 AI 反而变慢，常常就是因为 AI 在没有 codebase 因果模型时,自作主张地排了一个"局部最优但全局返工"的执行顺序，而人类得花时间把它拽回正确的实施顺序。）

最终 benchmark 是和同一台机器上的 canary release build 比的,不是和理论数字比。Jarred 的硬性要求是 "no input slower than current canary at any size" ，这是一个布尔条件，可以被 benchmark 输出直接证伪。

让 AI 遵循外部实在(具体的 µs 数字)是 AI 设计的最终仲裁者，我在之前《智能体软件工程》里也提到过这一点，如果 AI 没有遵循的外部实在，它就会因为「迎合行为」而产生幻觉。 这在 AI Coding 中是大忌。

> **@mattn_jp**: bun の stringWidth、Rust のコードが消されて C++ のコードが追加される。
やっぱり C++ が勝つんだね。

https://github.com/oven-sh/bun/pull/31351