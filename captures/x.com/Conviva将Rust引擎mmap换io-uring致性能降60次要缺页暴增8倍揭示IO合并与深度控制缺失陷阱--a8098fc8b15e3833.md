# Summary

流媒体数据巨头Conviva将Rust引擎的mmap替换为io_uring以优化高并发性能，却意外导致总查询时间从13秒增至21秒。虽主要缺页暴跌35倍，但次要缺页暴涨8次达860万。原因在于未做I/O合并与深度控制，应用层频繁分配缓冲区及填零开销巨大。此案例警示工程师勿迷信技术银弹，简单替换底层机制可能将内核复杂度转移至应用层，反而因内存管理不当拖累整体系统性能。

Source: https://x.com/leiysky/status/2101324906919297264?s=12


---

# @leiysky
**leiysky**

Source: https://x.com/leiysky/status/2101324906919297264?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2101180233080598737`
- URL: https://x.com/mylifcc/status/2101180233080598737

[推文 2101180233080598737 正文](../_tweets/37/2101180233080598737--96ee699bfe9a44dfdcea5ea98f1966155fb2f4df8ce0d96a490e71551c16550b.md) <!-- radar-tweet lf -->

---

### T2 @leiysky (leiysky)

- ID: `2101324906919297264`
- URL: https://x.com/leiysky/status/2101324906919297264

[推文 2101324906919297264 正文](../_tweets/64/2101324906919297264--ad024f9a34a37deba85c9e75dfd2636d8283df7a4679b0d238f89e6889f43045.md) <!-- radar-tweet lf -->
