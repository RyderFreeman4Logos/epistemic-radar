# @blackanger
**AlexZ 🦀**

Source: https://x.com/blackanger/status/2088338508046053517?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @blackanger (AlexZ 🦀)

- ID: `2088338508046053517`
- URL: https://x.com/blackanger/status/2088338508046053517

Rust 不保证 AI 生成正确的软件。

Rust 的价值在于，它让一大类错误程序根本无法被表达，

从而缩小 AI 的错误空间，而剩余的正确性必须由验证体系完成。

> **Quoted reply chain (quote depth 1/20): @blackanger/2088333124220621281**
>
> #### Q1 @blackanger (AlexZ 🦀)
>
> - ID: `2088333124220621281`
> - URL: https://x.com/blackanger/status/2088333124220621281
>
> 更精确地说，
>
> 不是“Crossterm 所有 TTY error 都会 busy-loop”，而是当前 Unix event source 这个 TTY read loop 中，除 WouldBlock 和 Interrupted 外的持久性 read error 没有被传播，从而可能形成无限 busy loop。
>
> Rust 编译通过 → 程序就很难错 → 所以 AI 写 Rust 特别可靠。
>
>> **Quoted reply chain (quote depth 2/20): @dcolascione/2087993581910769836**
>>
>> #### Q1 @dcolascione (Daniel Colascione)
>>
>> - ID: `2087993581910769836`
>> - URL: https://x.com/dcolascione/status/2087993581910769836
>>
>> Theory: "Oh, Rust makes software hard to get wrong! Best for AI!" 
>>
>> Reality: crossterm busy-loops on all TTY errors (except EWOULDBLOCK and EINTR) forever. So if you suppress SIGTTIN and put a process in background, crossterm will spin forever.
>>
>> We are a fallen people.
>>
