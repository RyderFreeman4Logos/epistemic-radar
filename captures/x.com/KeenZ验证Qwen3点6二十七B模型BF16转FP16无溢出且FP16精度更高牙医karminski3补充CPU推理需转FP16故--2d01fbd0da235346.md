# Summary

用户KeenZ验证了Qwen3.6 27B模型权重格式问题，发现BF16转FP16不会溢出，因实际权重远小于FP16上限，FP16精度更高更适合保存关键权重。牙医karminski3补充指出，CPU推理时需将BF16转为FP16，故FP16更通用。

Source: https://x.com/karminski3/status/2075027108443885847?s=12


---

# @karminski3
**karminski-牙医**

Source: https://x.com/karminski3/status/2075027108443885847?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @0xkeenz (KeenZ😶‍🌫️)

- ID: `2074970081050906752`
- URL: https://x.com/0xkeenz/status/2074970081050906752

[推文 2074970081050906752 正文](../_tweets/52/2074970081050906752--c9da57aef1a8bc4084f66db73899e98444ac2eeca84854c81a7c4e7ccd006127.md) <!-- radar-tweet lf -->

---

### T2 @karminski3 (karminski-牙医)

- ID: `2075027108443885847`
- URL: https://x.com/karminski3/status/2075027108443885847

[推文 2075027108443885847 正文](../_tweets/47/2075027108443885847--8dc4e5a0faed0417544efc343decdb12bf0d41982e0d7a89dc197248b90dd4b5.md) <!-- radar-tweet lf -->
