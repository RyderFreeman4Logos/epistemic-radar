# Summary

本文探讨Rust中unsafe的使用与社区态度。以actix框架为例，原版本因大量unsafe引发安全争议，新维护者将其精简后性能依旧领先，证明性能不依赖滥用unsafe。Rust生态鼓励合理探索，但会纠正滥用，社区亦在反思避免过度批判。针对“编译期内存安全无用”的观点，文章指出Rust的编译期保障旨在预防常见错误，而非包揽所有运行时检查，正确理解其设计哲学方能发挥语言优势。


---

### @blackanger (AlexZ 🦀)

给你讲一个Rust 社区曾经的故事：

当年最快的 Rust web 框架、TechEmpower 榜首、出了名的 unsafe 满天飞（100 多处）。结果社区怎么对它的？不是耸耸肩说"快就得这样"，而是揪着真实的 soundness 漏洞（把同一份数据的多个可变引用发出去 → use-after-free）一路讨伐，逼得作者退坑删库。

然后新维护者把不健全的 unsafe 全清掉，从 100 多处砍到不足 15 处，框架照样稳居最快之列。性能从来就不在那些 unsafe 里。在这个生态里，滥用 unsafe 是会被赶出去的东西，不是生态赖以建立的东西。

（值得说明：actix 原作者 fafhrd91 其实并非滥用 unsafe rust，他只是想探索 rust 的极限性能，所以才大量用 unsafe rust）

当然，这场"讨伐"本身是有毒的，连 Steve Klabnik 都写文章反思，说这件事会被传成"Rust 社区嘴上说友善，但你 unsafe 用错就会被骚扰"。我们不能陷入到 unsafe ptsd 的陷进里去攻击使用 unsafe rust 的人。

> **Antonio Sarosi** (@antoniosarosi):
> @blackanger I wish it was as easy as write Rust and the compiler magically does the right thing.
>
> Look at any Rust code that actually has some decent performance instead of just claiming "blazingly fast" and it's just unsafe everywhere.

---

### @Ursocren (Ursorcen)

@blackanger 这正是rust的原罪，compile阶段的mem safe毫无卵用，只是无用功。程序为了快，多线程，那么必然unsafe 满天飞

---

### @blackanger (AlexZ 🦀)

@Ursocren 建议你还是学学 rust 吧

---

### @Ursocren (Ursorcen)

@blackanger 就是因为学的深，才会懂compile阶段的memory safe毫无意义

---

### @blackanger (AlexZ 🦀)

@Ursocren 牛逼，看来你把 Rust 学没了

---

### @Ursocren (Ursorcen)

@blackanger Rust不能保护的runtime memory 问题:
1. Index out of bound
2. Stack overflow caused by recursion 
3. Unwrap
4. Slice out of bound 
5. OOM
6. Mutex deadlock
7. Send after receiver drop

所以，你告诉我，compile阶段的memory safe有何卵用？

---

### @Ursocren (Ursorcen)

@blackanger 以上可都是连unsafe都不需要用哦。用unsafe，那就根本没有任何保护了
