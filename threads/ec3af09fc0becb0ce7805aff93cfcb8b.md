# @yaogangqiang
**Gangqiang Yao**

Source: https://x.com/yaogangqiang/status/2099801094876799347?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @yaogangqiang (Gangqiang Yao)

- ID: `2099757363519709283`
- URL: https://x.com/yaogangqiang/status/2099757363519709283

上一条说，只靠测试不能保证软件质量。这条先聊也应该怎么写测试，因为这是基础。下次聊关键设计，以及 review 应该看什么。

针对业务项目，我的理解大概是这么几条：

1 测试行为，不测试实现。比如重复下单不会重复扣款，而不是某个方法调用了几次。业务没变，重构一下测试就碎一地，那多半写错了。AI 特别容易写这种测试。

2 用 BDD，先写验收场景，再写代码。测试描述统一用 user 开头，用 Given / When / Then 描述，用户和 PM 也能看懂。别让 AI 写完代码，再照着自己的实现证明自己没错。

3 禁止 mock。Redis、PostgreSQL 能用真的就用真的，外部系统不好接就注入 fake，但要校验它和真实系统的契约。时间逻辑用 fake timer，别 sleep 几秒再祈祷。AI 真的太喜欢随手 mock 了。

4 我倾向大部分写 E2E，从用户入口走到可见结果，外部依赖可以 fake，实在不合适再写其他测试。测试多了就分级，按改动和依赖关系精准测试，定期完整跑。别改两行代码，等 CI 半天。

5 前面做好了，再看分支覆盖率，先定个 90%。但重点是剩下的为什么没测，尤其是失败路径，别让 AI 为了凑数字再写一堆垃圾测试。

6 前边的规则尽量都写成 lint

![image](https://pbs.twimg.com/media/HSPVqF-a0AAQP2K.jpg?name=orig)

> **Quoted reply chain (quote depth 1/20): @yaogangqiang/2099403258045538435**
>
> #### Q1 @yaogangqiang (Gangqiang Yao)
>
> - ID: `2099403258045538435`
> - URL: https://x.com/yaogangqiang/status/2099403258045538435
>
> 随着 vibe coding 产出大量代码，大部分项目质量并没有提高。整个软件研发历史里，写代码一直是最容易的环节，有了 AI 之后，只是让这个环节变得更容易了。
>
> 我甚至听到某创业公司的人因为 bug 太多，跟我说：「我觉得可能人肉写写代码，稍微长期来看，速度更快，因为现在天天修 bug。」
>
> 有很多人说：那你让 AI 写测试啊。 现实是，如果不做任何调教，AI 写出来的全都是充满 mock 的、测试实现细节的脆弱测试，而不是验证行为的测试。此外更残酷的是：即使你教会了 AI 写对测试，照样不能保证软件的质量。
>
> 因为测试从来不是高质量软件的关键，Quality is designed in, not tested in.
>
> ![image](https://pbs.twimg.com/media/HSKUIbEaUAALN36.jpg?name=orig)
>
---

### T2 @xilixjd (dreaming)

- ID: `2099772847107486177`
- URL: https://x.com/xilixjd/status/2099772847107486177

@yaogangqiang 主要是 e2e 是个大难题，我开发 app 和 im 上的 bot agent 产品，能用的只有 codex 的 computer use（很强但是太慢了，而且受限于 mac 环境了），app 最好用 electron 转为 cli 可省略很多鼠标点击之类的操作

还有 skill 的测试就更难了

---

### T3 @yaogangqiang (Gangqiang Yao)

- ID: `2099801094876799347`
- URL: https://x.com/yaogangqiang/status/2099801094876799347

@xilixjd 不好意思，可能我没有说清楚。我说的 e2e 是要写成测试代码，每次 CI 要跑的，这些测试尽量使用真实的环境，但是也会 fake 掉一些外部服务，例如 S3。

你说的这类 e2e ，需要使用 computer use 的，我一般只会跑一些基础的 happy path，确保产品或者新 feature 的核心没有问题。
