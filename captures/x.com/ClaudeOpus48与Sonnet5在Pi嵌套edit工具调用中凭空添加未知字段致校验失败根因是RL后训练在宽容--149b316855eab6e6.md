# Summary

Flask/Sentry工程师Armin Ronacher指出，Claude Opus 4.8与Sonnet 5在Pi的嵌套edit工具调用中频繁凭空添加未知字段导致校验失败。根因是RL后训练在宽容的Claude Code环境中过拟合，模型学到可随意加字段的先验。结论：工具schema非中性契约，强模型先验更深，建议开启strict模式或采用约束解码以保证schema保真度。

Source: https://x.com/shao__meng/status/2073933413095288874?s=12


---

# @shao__meng
**meng shao**

Source: https://x.com/shao__meng/status/2073933413095288874?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @shao__meng (meng shao)

- ID: `2073933413095288874`
- URL: https://x.com/shao__meng/status/2073933413095288874

[推文 2073933413095288874 正文](../_tweets/74/2073933413095288874--ca1ff91600ffeffec9cce87993c34cf4f269b3d8dc076e765df3714effe2ef01.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/10): @mitsuhiko/2073488508816151038**
>
> #### Q1 @mitsuhiko (Armin Ronacher ⇌)
>
> - ID: `2073488508816151038`
> - URL: https://x.com/mitsuhiko/status/2073488508816151038
>
> [推文 2073488508816151038 正文](../_tweets/38/2073488508816151038--e745ea53c694a4c1d0f18140e600535a6d0d80ef797a93239ffa472bd04bbb2a.md) <!-- radar-tweet lf -->
>
