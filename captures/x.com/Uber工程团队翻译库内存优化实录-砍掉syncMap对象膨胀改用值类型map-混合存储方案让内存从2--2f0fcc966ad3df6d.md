# Summary

Uber工程团队优化Go翻译库，将内存从2.7GB降至750MB。通过全集群画像定位GC瓶颈，用值类型map替代sync.Map消除对象膨胀，CPU降30%。针对低使用率设计混合存储：6字节截断哈希索引、256分片、时间感知LRU及11字节磁盘布局。仅1%条目常驻内存，p99延迟<1ms。核心经验：存值优于指针、数据驱动决策、保持API不变，为高并发低延迟场景提供可复用的缓存优化范式。

Source: https://x.com/shao__meng/status/2110930248833626498?s=12


---

# @shao__meng
**meng shao**

Source: https://x.com/shao__meng/status/2110930248833626498?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @shao__meng (meng shao)

- ID: `2110930248833626498`
- URL: https://x.com/shao__meng/status/2110930248833626498

[推文 2110930248833626498 正文](../_tweets/98/2110930248833626498--6b176ec867505405bf5a1f7524a2accc4031cc01bf72ed7dd02ac74280553b68.md) <!-- radar-tweet lf -->
