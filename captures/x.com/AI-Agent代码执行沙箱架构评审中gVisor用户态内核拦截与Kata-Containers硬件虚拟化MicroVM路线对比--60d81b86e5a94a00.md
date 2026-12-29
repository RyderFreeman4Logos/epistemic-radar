# Summary

本文探讨AI Agent代码执行沙箱选型，对比gVisor与Kata Containers。普通Docker容器因共享内核存在安全漏洞。gVisor采用用户态内核拦截，启动快、开销小但I/O性能有损耗；Kata基于硬件虚拟化MicroVM，提供完整内核兼容性和真虚拟机级隔离，适合重度开发场景。建议根据需求选择：纯计算用gVisor，全功能环境选Kata。

Source: https://x.com/mylifcc/status/2123129614822224184?a=4_5Shw7GmbsxNvFjPqs&s=12


---

# @mylifcc
**lifcc**

Source: https://x.com/mylifcc/status/2123129614822224184?a=4_5Shw7GmbsxNvFjPqs&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @mylifcc (lifcc)

- ID: `2123129613710774480`
- URL: https://x.com/mylifcc/status/2123129613710774480

[推文 2123129613710774480 正文](../_tweets/80/2123129613710774480--8926d0bfc66be6bb1296bcc5384ac9e01fe4f87bd1db2c81221a651350570244.md) <!-- radar-tweet lf -->

---

### T2 @mylifcc (lifcc)

- ID: `2123129614822224184`
- URL: https://x.com/mylifcc/status/2123129614822224184

[推文 2123129614822224184 正文](../_tweets/84/2123129614822224184--a74dbb2367cae9ffe2182c9401c2630806abbface347f262934de93b49808ba4.md) <!-- radar-tweet lf -->
