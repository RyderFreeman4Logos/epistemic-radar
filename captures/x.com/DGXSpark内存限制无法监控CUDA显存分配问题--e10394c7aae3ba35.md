# Summary

在DGX Spark上，Linux标准内存限制（cgroup MemoryMax）无法监控CUDA显存分配。测试显示，在8GB限制下分配12GB GPU内存时，系统仅识别0.41GB且未触发限制，导致机器可能因内存耗尽而重启。普通malloc测试正常，说明限制器有效但无法感知GPU驱动分配的内存。建议通过监控/proc/meminfo中的MemAvailable来跟踪CUDA内存使用，该指标与CU

Source: https://x.com/blackwellboy/status/2091532929856057360?s=12


---

# @Blackwellboy
**BlackwellBoy**

Source: https://x.com/blackwellboy/status/2091532929856057360?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @LeimrothScott (Scott R. Leimroth)

- ID: `2091530947607020031`
- URL: https://x.com/LeimrothScott/status/2091530947607020031

[推文 2091530947607020031 正文](../_tweets/31/2091530947607020031--31065bcefd120980cab12c17927861fbf8350610b6147a6c8ef246dcfa51692d.md) <!-- radar-tweet lf -->

---

### T2 @Blackwellboy (BlackwellBoy)

- ID: `2091532929856057360`
- URL: https://x.com/Blackwellboy/status/2091532929856057360

[推文 2091532929856057360 正文](../_tweets/60/2091532929856057360--21731f70070341aa97751ce6f5fd075846af9fabb7b0075f7036b79de89e6ef2.md) <!-- radar-tweet lf -->
