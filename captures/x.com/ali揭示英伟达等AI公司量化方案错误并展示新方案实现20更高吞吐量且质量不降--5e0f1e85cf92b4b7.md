# Summary

水loo实习生ali发布推文，解释为何包括英伟达在内的所有AI公司都在无谓牺牲模型智能与速度，并展示其修复方案。核心观点：量化更多层反而可能获得同等或更高质量模型，关键在于选择正确的层。以GLM5.2架构为例，指出英伟达等方案错误地保留了共享专家和投影层未量化，仅量化256个路由专家。新方案量化所有注意力输出投影和43个共享专家，在基准测试中与现有配置得分相同，却实现20%更高的吞吐量。

Source: https://x.com/waterloo_intern/status/2077403473642139737?s=12


---

# @waterloo_intern
**ali**

Source: https://x.com/waterloo_intern/status/2077403473642139737?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @waterloo_intern (ali)

- ID: `2077229278899704265`
- URL: https://x.com/waterloo_intern/status/2077229278899704265

[推文 2077229278899704265 正文](../_tweets/65/2077229278899704265--3cac9d30eb6070f70234a281ec7f30dac579d538cfb02cf852fe631d1aefac83.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/10): @the_joshua_hill/2077203305105952897**
>
> #### Q1 @the_joshua_hill (Joshua Hill)
>
> - ID: `2077203305105952897`
> - URL: https://x.com/the_joshua_hill/status/2077203305105952897
>
> [推文 2077203305105952897 正文](../_tweets/97/2077203305105952897--65531613271e479bc106686634585a0b0d59738dbdfd53bed07be7d3bc347553.md) <!-- radar-tweet lf -->
>
---

### T2 @_virgil19 (Virgil Maro)

- ID: `2077252992966029512`
- URL: https://x.com/_virgil19/status/2077252992966029512

[推文 2077252992966029512 正文](../_tweets/12/2077252992966029512--8205778650dc0df8b29042b071201c8f0aaaafbae751a7a726442909abaf72e6.md) <!-- radar-tweet lf -->

---

### T3 @waterloo_intern (ali)

- ID: `2077403473642139737`
- URL: https://x.com/waterloo_intern/status/2077403473642139737

[推文 2077403473642139737 正文](../_tweets/37/2077403473642139737--312a5e79a3dfcc5ba52352ecf0cf71d6dba5ef125c98b24840d6a8ab6d980bca.md) <!-- radar-tweet lf -->
