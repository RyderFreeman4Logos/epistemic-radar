# @python_xxt
**Robinson · 鲁棒逊**

Source: https://x.com/python_xxt/status/2086316905187676248?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @python_xxt (Robinson · 鲁棒逊)

- ID: `2086290828893589945`
- URL: https://x.com/python_xxt/status/2086290828893589945

很显然，Tibo有一个数据面板，可以预测出每次重置预计消耗的算力。

按照之前送的重置点数，大多数人都刚刚重置过，这好比在人肚子不饿的时候，请吃饭，我谢谢您嘞。

> **Quoted reply chain (quote depth 1/20): @thsottiaux/2086188036493344823**
>
> #### Q1 @thsottiaux (Tibo)
>
> - ID: `2086188036493344823`
> - URL: https://x.com/thsottiaux/status/2086188036493344823
>
> That's right, GPT-5.6 Sol is awesome and can be used pretty much anywhere, including in the CC harness. 
>
> To celebrate this, together with the fact that I'm not going anywhere... I have reset usage limits for all paid users of ChatGPT Work and Codex. 
>
> Have fun out there!
>
>> **Quoted reply chain (quote depth 2/20): @bcherny/2086173812253729118**
>>
>> #### Q1 @thsottiaux (Tibo)
>>
>> - ID: `2086153754525712706`
>> - URL: https://x.com/thsottiaux/status/2086153754525712706
>>
>> I would love to help, but I don’t work at Anthropic. 
>>
>> It does seem odd that they would ban your account for using their harness with another model.
>>
>> Anyone else in the same situation?
>>
>>> **Quoted reply chain (quote depth 3/20): @alexgetmancom/2086092971024253117**
>>>
>>> #### Q1 @alexgetmancom (alex getman)
>>>
>>> - ID: `2086092971024253117`
>>> - URL: https://x.com/alexgetmancom/status/2086092971024253117
>>>
>>> Tibo, I followed the setup in this post almost exactly. Shortly afterward, Anthropic suspended my account.
>>>
>>> I’ve filed an appeal. Full implementation is public here:  https://github.com/alexgetmancom/claude-proxy
>>>
>>> @thsottiaux @OpenAIDevs @ClaudeDevs - would appreciate help figuring out what happened and whether this setup is actually prohibited.
>>>
>>>> **Quoted reply chain (quote depth 4/20): @thsottiaux/2076119366647894371**
>>>>
>>>> #### Q1 @thsottiaux (Tibo)
>>>>
>>>> - ID: `2076119366647894371`
>>>> - URL: https://x.com/thsottiaux/status/2076119366647894371
>>>>
>>>> If you aren't yet bold enough to install the Codex app, you can stay in the presence of your orange crab and point it at GPT 5.6 Sol. Takes 5 minutes. Kudos to Theo for explaining one of the ways to get this done.
>>>>
>>>> Step 1: Install CLIProxyAPI
>>>> Step 2: Connect
>>>> Step 3: Define following alias and enjoy claudex
>>>>
>>>> ```
>>>> alias claudex='CLAUDE_CODE_SUBAGENT_MODEL=gpt-5.6-sol \
>>>> CLAUDE_CODE_ALWAYS_ENABLE_EFFORT=1 \
>>>> CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY=3 \
>>>> ENABLE_TOOL_SEARCH=false \
>>>> claude --model gpt-5.6-sol'
>>>> ```
>>>>
>>>> If this gets blocked, I owe you a reset.
>>>>
>>>>> **Quoted reply chain (quote depth 5/20): @theo/2076114415368482854**
>>>>>
>>>>> #### Q1 @theo (Theo - t3.gg)
>>>>>
>>>>> - ID: `2075757587010929003`
>>>>> - URL: https://x.com/theo/status/2075757587010929003
>>>>>
>>>>> Trying something real quick (look closely at the top)
>>>>>
>>>>> ![image](https://pbs.twimg.com/media/HM6SeltaQAA471D.jpg?name=orig)
>>>>>
>>>>>> **Quoted reply chain (quote depth 6/20): @theo/2075742083370127504**
>>>>>>
>>>>>> #### Q1 @theo (Theo - t3.gg)
>>>>>>
>>>>>> - ID: `2075742083370127504`
>>>>>> - URL: https://x.com/theo/status/2075742083370127504
>>>>>>
>>>>>> If you set gpt-5.6-sol to "ultra", all the subagents it spawns will also be set to ultra.
>>>>>>
>>>>>> IMO this is a fumble. Causes massive token burn for no good reason. At the very least, I should be able to hard-set the subagent effort level to "medium".
>>>>>>
>>>>>> Claude Code is far ahead here
>>>>>>
>>>>>>> **Quoted reply chain (quote depth 7/20): @eidzoku/2075445272013095033**
>>>>>>>
>>>>>>> #### Q1 @eidzoku (Eidzoku)
>>>>>>>
>>>>>>> - ID: `2075445272013095033`
>>>>>>> - URL: https://x.com/eidzoku/status/2075445272013095033
>>>>>>>
>>>>>>> There's a flaw in Codex's (or should I say ChatGPT's?) subagent orchestration.
>>>>>>>
>>>>>>> The spawn_agent tool doesn't let you choose the model or reasoning effort.
>>>>>>>
>>>>>>> Therefore, every time 5.6 Sol Ultra spawns a subagent, you're getting another Sol Ultra instance.
>>>>>>>
>>>>>>> That's why your quota gets drained so fast.
>>>>>>>
>>>>>>> ![image](https://pbs.twimg.com/media/HM10AslbAAEsuTq.png?name=orig)
>>>>>>>
>>>>> ---
>>>>>
>>>>> #### Q2 @thsottiaux (Tibo)
>>>>>
>>>>> - ID: `2075830097488249060`
>>>>> - URL: https://x.com/thsottiaux/status/2075830097488249060
>>>>>
>>>>> @theo Share the recipe. People want to know how to use GPT-5.6 Sol in CC. We don't discriminate on the harness.
>>>>>
>>>>> ---
>>>>>
>>>>> #### Q3 @theo (Theo - t3.gg)
>>>>>
>>>>> - ID: `2076114415368482854`
>>>>> - URL: https://x.com/theo/status/2076114415368482854
>>>>>
>>>>> @thsottiaux tl;dr version:
>>>>> - set up CLIProxyAPI with Claude and Codex auth
>>>>> - Connect to Claude Code
>>>>> - Make "claudex" alias that sets some env vars
>>>>>
>>>>> Took like 2 prompts (I already had the proxy set up tbf)
>>>>>
>>>>> ![image](https://pbs.twimg.com/media/HM_W41sboAABwwA.jpg?name=orig)
>>>>> ![image](https://pbs.twimg.com/media/HM_W5sEbwAAPwu7.jpg?name=orig)
>>>>>
>> ---
>>
>> #### Q2 @bcherny (Boris Cherny)
>>
>> - ID: `2086173812253729118`
>> - URL: https://x.com/bcherny/status/2086173812253729118
>>
>> @thsottiaux We are hiring if you would like to work at Anthropic!
>>
>> We don’t ban people for using harnesses with other models. Almost certainly it was a different account classifier that triggered. Looking into it, thanks for escalating.
>>
---

### T2 @python_xxt (Robinson · 鲁棒逊)

- ID: `2086316905187676248`
- URL: https://x.com/python_xxt/status/2086316905187676248

绝了，还能这么玩

只要重置的时候，用户消耗的额度小于 14.3% × 当前天数，那么OpenAI就是赚的…

逻辑如下：

若用户在重置时点前的实际消耗量，小于该周期被授予的总额度，未消耗部分又不能结转，那么这部分额度就不会转化为实际算力成本；重置发生时，OpenAI 就回收了这部分未兑现的权益。

若按 7 天周期、额度均匀计入，第 n天的临界消耗比例是：

例如第 1 天为 14.3%。若用户在当天重置前消耗不足总额度的 14.3%，则相对于“额度随时间均匀累积”的模型，OpenAI 是赚的；
消耗越低，回收的未兑现额度越多。
