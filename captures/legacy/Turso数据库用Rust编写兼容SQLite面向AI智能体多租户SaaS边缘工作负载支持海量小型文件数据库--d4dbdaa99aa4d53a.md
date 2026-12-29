# Summary

Turso 是一款用 Rust 编写的进程内 SQL 数据库，完全兼容 SQLite。文章指出，现代应用趋势是放弃单一中心数据库，转向大量轻量、可复制、可嵌入、可同步的小型数据库，SQLite 正因此重新受到关注。Turso 最初 fork SQLite（libSQL），后因向量搜索等功能需深入修改 SQLite 内部结构，转而完整重写。其核心优势在于兼容 SQLite 的 SQL 方言、文件格式


---

# @blackanger
**AlexZ 🦀**

Turso 数据库是一个用 Rust 编写的进程内 SQL 数据库，与 SQLite 兼容。

为什么现在 Sqlie 数据库又吃香了呢？

现在大家发现了，很多现代应用不一定需要一个巨大的中心数据库，反而需要很多个轻量、可复制、可嵌入、可同步的小数据库。

Sqlite 很适合这个场景。

SQLite 很强，但它的核心设计年代比较早，目标是“小、快、可靠、嵌入式”。它不是从一开始就为了异步 I/O、云端复制、边缘同步、向量搜索、AI 工作负载、WASM、千万级小数据库托管这些场景设计的。

Turso 最早走的是 fork SQLite 的路线，也就是 libSQL。

后来他们发现，一些新功能要做得自然，会触及很深的内部结构。比如他们在介绍 Limbo，也就是后来的 Turso Database 时提到，给 SQLite 加向量搜索时，如果想让语法和查询计划足够自然，就会牵涉到 bytecode generation 等侵入式修改。这也是他们后来尝试完整重写的原因之一。

如果你从零发明一个新数据库，最大问题不是技术，而是没人用。ORM 不支持，驱动不支持，迁移工具不支持，开发者不会，生态不买账。

但如果你说“我兼容 SQLite 的 SQL 方言、文件格式、C API”，那故事完全不同。 

Turso 自己现在也把它定位成面向 AI agents、多租户 SaaS 和 edge workloads 的 SQLite-compatible 数据库，并强调它可以创建大量小型、基于文件的数据库。

> **0noise** (@0noisee):
> Turso trends on GitHub as SQLite-compatible in-process database passes 20K stars
