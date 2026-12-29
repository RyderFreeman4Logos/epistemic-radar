# Summary

BlackwellBoy分享在单台DGX Spark上运行97.7GB EXL3量化GLM模型的实测体验。文章深入解析EXL3非均匀位宽分配机制，通过“打包行李”类比说明其如何根据模型需求动态调整精度，实现比传统INT4更高效的VRAM利用。结合DeepSeek v4 Flash在Spark上的优化案例（384k上下文、47tok/s），证明EXL3能在降低显存占用的同时保持高质量推理，为后续对比

Source: https://x.com/blackwellboy/status/2094272381074227342?s=12


---

# @Blackwellboy
**BlackwellBoy**

Source: https://x.com/blackwellboy/status/2094272381074227342?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Blackwellboy (BlackwellBoy)

- ID: `2094272381074227342`
- URL: https://x.com/Blackwellboy/status/2094272381074227342

[推文 2094272381074227342 正文](../_tweets/42/2094272381074227342--e7d127843f7dbc53a8f95613f0efed4a2e08e54b3b82e6e0f900d910f51338a8.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @0xWhiteMage/2094246193325097400**
>
> #### Q1 @0xWhiteMage (thewhitemage.)
>
> - ID: `2094246193325097400`
> - URL: https://x.com/0xWhiteMage/status/2094246193325097400
>
> [推文 2094246193325097400 正文](../_tweets/00/2094246193325097400--0a6e087b586de90aeca3ff477c844830e697f1dae98d3edadbfd213785506eec.md) <!-- radar-tweet lf -->
>
>> **Quoted reply chain (quote depth 2/20): @MiaAI_lab/2090737183099384193**
>>
>> #### Q1 @MiaAI_lab (Mia)
>>
>> - ID: `2090737183099384193`
>> - URL: https://x.com/MiaAI_lab/status/2090737183099384193
>>
>> [推文 2090737183099384193 正文](../_tweets/93/2090737183099384193--d6d8b31c1c0304d690c59374481aa86e6d2accf4dec06c718c6373e5e882eebe.md) <!-- radar-tweet lf -->
>>
