# Summary

AlexZ 指出 crossterm 在 Unix 事件源中，除 WouldBlock 和 Interrupted 外的持久性 TTY 读取错误未被传播，可能导致无限忙等待循环。他反驳了“Rust 编译通过即无错、适合 AI 编程”的观点，强调底层库如 crossterm 在处理特定信号（如 SIGTTIN）时仍存在缺陷，证明 Rust 程序并非绝对可靠。

Source: https://x.com/blackanger/status/2088333124220621281?s=12


---

# @blackanger
**AlexZ 🦀**

Source: https://x.com/blackanger/status/2088333124220621281?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @blackanger (AlexZ 🦀)

- ID: `2088333124220621281`
- URL: https://x.com/blackanger/status/2088333124220621281

[推文 2088333124220621281 正文](../_tweets/81/2088333124220621281--3a275dd0569ee5c76711056fbacfef59f5481adffedc62723a19debcbcc82c3a.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/20): @dcolascione/2087993581910769836**
>
> #### Q1 @dcolascione (Daniel Colascione)
>
> - ID: `2087993581910769836`
> - URL: https://x.com/dcolascione/status/2087993581910769836
>
> [推文 2087993581910769836 正文](../_tweets/36/2087993581910769836--2ad3295144469ff4042ce1feec9bccec298017dc2762ee432ccbc3169c540602.md) <!-- radar-tweet lf -->
>
