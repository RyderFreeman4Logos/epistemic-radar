# Summary

AlexZ与tison就Rust语言特性展开讨论。tison认为Rust中vec!宏的隐式堆分配是最大隐藏行为，曾促使考虑Zig。AlexZ回应称二者关注点不同：自己强调内存安全层面无隐藏行为，不破坏安全不变量；而tison关注的是分配行为在调用点的显式性。AlexZ指出vec!封装堆分配属于Vec明确约定的语义，并非编译器将普通数组悄悄变为堆对象，两者并非同一问题。

Source: https://x.com/blackanger/status/2104744662175187322?s=12


---

# @blackanger
**AlexZ 🦀**

Source: https://x.com/blackanger/status/2104744662175187322?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @blackanger (AlexZ 🦀)

- ID: `2104744662175187322`
- URL: https://x.com/blackanger/status/2104744662175187322

[推文 2104744662175187322 正文](../_tweets/22/2104744662175187322--be5091fb34904ea35f0d407c0474a9f702316366e47d7f95030e8421ced72e36.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @tison1096/2104741725814259853**
>
> #### Q1 @tison1096 (tison)
>
> - ID: `2104741725814259853`
> - URL: https://x.com/tison1096/status/2104741725814259853
>
> [推文 2104741725814259853 正文](../_tweets/53/2104741725814259853--e9cfb0749294ef3593f5b55cdf76533e9a279cef9364bf717224ea26b8e84a82.md) <!-- radar-tweet lf -->
>
>> **Quoted reply chain (quote depth 2/20): @blackanger/2104687663035170966**
>>
>> #### Q1 @blackanger (AlexZ 🦀)
>>
>> - ID: `2104687663035170966`
>> - URL: https://x.com/blackanger/status/2104687663035170966
>>
>> [推文 2104687663035170966 正文](../_tweets/66/2104687663035170966--da6bb6892ca4c09f85c9a921ae63faba7335404a44c855831e72d0d2fa243880.md) <!-- radar-tweet lf -->
>>
>>> **Quoted reply chain (quote depth 3/20): @dhh/2104634425778585817**
>>>
>>> #### Q1 @dhh (DHH)
>>>
>>> - ID: `2104633108092092880`
>>> - URL: https://x.com/dhh/status/2104633108092092880
>>>
>>> [推文 2104633108092092880 正文](../_tweets/80/2104633108092092880--d983a2ec229a81d862c04eda03807229492ac453fef67a281b91cdd8cfe159bf.md) <!-- radar-tweet lf -->
>>>
>>> ---
>>>
>>> #### Q2 @dhh (DHH)
>>>
>>> - ID: `2104634425778585817`
>>> - URL: https://x.com/dhh/status/2104634425778585817
>>>
>>> [推文 2104634425778585817 正文](../_tweets/17/2104634425778585817--4eb8c2272e1407f1c41a7458a561798dde460329c14e6149eb5c0b23bbd16758.md) <!-- radar-tweet lf -->
>>>
