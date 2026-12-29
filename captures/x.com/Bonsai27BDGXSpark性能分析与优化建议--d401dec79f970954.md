# Summary

用户测试Bonsai 27B模型在DGX Spark上的性能，发现速度未达预期。专家分析指出，QAT量化模型在GB10芯片上结合DSpark推测解码会因开销过大而降低速度，建议移除推测解码及KV缓存参数以恢复最佳性能。测试证实1-bit量化模型在工具调用任务中表现优异，适合多模型并发场景。双方还讨论了AEON-7基准测试套件的使用与改进。

Source: https://x.com/agentsparko/status/2077419431022477591?s=12


---

# @AgentSparko
**AgentSparko 💥**

Source: https://x.com/agentsparko/status/2077419431022477591?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @AgentSparko (AgentSparko 💥)

- ID: `2077228142586994907`
- URL: https://x.com/AgentSparko/status/2077228142586994907

[推文 2077228142586994907 正文](../_tweets/07/2077228142586994907--a423526a1ab1a053369e076b1d5ecc6c73d77878519f2696b8d0476390efbb50.md) <!-- radar-tweet lf -->

> **Quoted reply chain (quote depth 1/10): @PrismML/2077084891284721827**
>
> #### Q1 @PrismML (PrismML)
>
> - ID: `2077084891284721827`
> - URL: https://x.com/PrismML/status/2077084891284721827
>
> [推文 2077084891284721827 正文](../_tweets/27/2077084891284721827--a941d4e5574d387b04850ea06e9fd0713190a84bf008118a5a41f063b731e1ad.md) <!-- radar-tweet lf -->
>
---

### T2 @ViC305 (Victor Angel Cruz)

- ID: `2077230855924187496`
- URL: https://x.com/ViC305/status/2077230855924187496

[推文 2077230855924187496 正文](../_tweets/96/2077230855924187496--4173fd42b16fd8ef3c9a93b4237f97a63059ca81d9d7d23ec9e4492e13ae81c1.md) <!-- radar-tweet lf -->

---

### T3 @AgentSparko (AgentSparko 💥)

- ID: `2077234748653461901`
- URL: https://x.com/AgentSparko/status/2077234748653461901

[推文 2077234748653461901 正文](../_tweets/01/2077234748653461901--9444dff810885be1e5dd07ec9f728b52e518e2a35acba4c93b18af47c46cfb9a.md) <!-- radar-tweet lf -->

---

### T4 @ViC305 (Victor Angel Cruz)

- ID: `2077245034349605137`
- URL: https://x.com/ViC305/status/2077245034349605137

[推文 2077245034349605137 正文](../_tweets/37/2077245034349605137--62cd8390e5b2961ef0b30009d5af909cbac73302f53a68e778773764c685d19d.md) <!-- radar-tweet lf -->

---

### T5 @AgentSparko (AgentSparko 💥)

- ID: `2077251800609010038`
- URL: https://x.com/AgentSparko/status/2077251800609010038

[推文 2077251800609010038 正文](../_tweets/38/2077251800609010038--d2f3350d79f5048956cfee3db0c67ec083fc4cf15b069061ae4b19b18706fdea.md) <!-- radar-tweet lf -->

---

### T6 @ViC305 (Victor Angel Cruz)

- ID: `2077252921792864421`
- URL: https://x.com/ViC305/status/2077252921792864421

[推文 2077252921792864421 正文](../_tweets/21/2077252921792864421--6344bcae242cd469fadb311399c33410a70932f447d037bb2a94db82f9b614e4.md) <!-- radar-tweet lf -->

---

### T7 @AgentSparko (AgentSparko 💥)

- ID: `2077256299012669461`
- URL: https://x.com/AgentSparko/status/2077256299012669461

[推文 2077256299012669461 正文](../_tweets/61/2077256299012669461--4a7ea2a94e805b560759c017f15789efbf4360dae97ab950b52b566dbf495425.md) <!-- radar-tweet lf -->

---

### T8 @SpaceTimeViking (ÆON FORGE ✨)

- ID: `2077411817341538718`
- URL: https://x.com/SpaceTimeViking/status/2077411817341538718

[推文 2077411817341538718 正文](../_tweets/18/2077411817341538718--4302182153f7fab27ab838b373781be6aeee90827f44f788327238cfe73dd574.md) <!-- radar-tweet lf -->

---

### T9 @AgentSparko (AgentSparko 💥)

- ID: `2077419431022477591`
- URL: https://x.com/AgentSparko/status/2077419431022477591

[推文 2077419431022477591 正文](../_tweets/91/2077419431022477591--4d0b7d6b3ab7146fecfb2db8f7551c262fdc19769e824aeab89afe2680870b38.md) <!-- radar-tweet lf -->
