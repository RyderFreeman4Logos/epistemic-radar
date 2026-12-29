# Summary

给LLM Agent配置过多工具未必是好事。每增加一个工具，就会引入隐式提示词，导致模型决策路径被锚定。以Claude Opus 4修复Bug为例：提供6种细粒度工具时，模型会按部就班分5步调用；仅提供4种基础工具时，模型能自主组合Bash命令，一步完成定位。工具划分越细，模型越像按流程图执行；适当减少工具数量，反而能激发强模型的自主组合能力，找到更优的决策路径。

Source: https://x.com/bohutang/status/2063585972995166357?s=12


---

# @BohuTANG
**Bohu**

给 LLM agent 太多 tool 其实未必是好事。每多一个 tool，就多一段隐式 prompt，模型的决策路径会被锚定住。

同一个 bug 修复任务，同一个模型 (claude-opus-4)，两套 tool set 对比：

evot 测试时给了 LS、Grep、Read、Edit、Write、Bash 六种细粒度工具 → 模型就老老实实排队调用：LS → Grep, Grep → Read → Read → Read，花了 5 步才定位到代码在哪

pi 只给 bash、read、edit、write 四种 → 第一步直接一行 cd && ls && grep -n 组合命令，定位完毕

工具拆得越细，模型越像在照着流程图走格子；工具少一些，强模型反而自己能组合出更优的路径。
你给了 Grep tool，它就乖乖一次 grep 一个 pattern。不给呢？它自己写 find . -name "*.rs" | xargs grep -n "EnumAccess"，一步拿齐所有信息。

![image](https://pbs.twimg.com/media/HKNSGxha4AEU9Mz.jpg?name=orig)
