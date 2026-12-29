# Tweet by RookieRicardoR

Source: https://x.com/rookiericardor/status/2036609009759752573?s=12
Author: @RookieRicardoR

---

在做这个翻译 Skill 的过程中，我对比了大量国产模型的翻译效果。

我使用 Gemini 作为翻译裁判，最终结果是：Qwen、Seed 和 MiMo Pro 效果不错，GLM 和 MiniMax 效果都很差。

在只针对英语的翻译过程中，GLM 和 MiniMax 也还行，但是我一旦切到其他语种，比如说日文，各种错误非常多。

尤其是这俩模型会把一些名词不翻译，并不是专有名词，只是普通名词，直接中文夹杂日文给我，还出现过一篇文章只翻译了标题给我。

Qwen、Seed 效果都还不错，但是我接的是官方 API，一篇文章消费我 30-50W Token，最后实在消耗不起了，转用了免费的 MiMo 做测试，意外的效果很好。

这些模型在翻译日文的时候还全部都出现了同一个问题：敬语和平语混在一块。

国产模型目前似乎在刻意往工具调用和逻辑推理方面调，对文字方面的调教不多。