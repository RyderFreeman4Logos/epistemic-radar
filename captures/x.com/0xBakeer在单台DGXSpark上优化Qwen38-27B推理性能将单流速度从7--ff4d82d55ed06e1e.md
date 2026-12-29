# Summary

0xBakeer在单台DGX Spark上优化Qwen3.8-27B推理性能，将单流速度从7.88提升至75 tok/s，16并发下达256 tok/s。发现投机解码带来7.4倍加速且不改变输出；DSpark草稿器比MTP更高效；增加草稿深度反而提升吞吐；前缀缓存默认关闭导致预填充严重变慢；4位量化在单请求下快27%，但在16并发下优势消失，且长上下文预填充有7-9%开销。结论：优先使用投机解码和

Source: https://x.com/0xbakeer/status/2089092964404601310?s=12


---

# @0xBakeer
**0xBakeer**

Source: https://x.com/0xbakeer/status/2089092964404601310?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @0xBakeer (0xBakeer)

- ID: `2089092964404601310`
- URL: https://x.com/0xBakeer/status/2089092964404601310

[推文 2089092964404601310 正文](../_tweets/10/2089092964404601310--89be81b93839f6c1044e9bb6580dad33710fd6794d1ca9c0542b3bd997a600f4.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @0xBakeer/2089090318905774558**
>
> #### Q1 @0xBakeer (0xBakeer)
>
> - ID: `2089090318905774558`
> - URL: https://x.com/0xBakeer/status/2089090318905774558
>
> [推文 2089090318905774558 正文](../_tweets/58/2089090318905774558--22d59bae197719ef0f31f23e04c707f3d9d915dd15113fb9a5d68a554cf9a20c.md) <!-- radar-tweet lf -->
>
