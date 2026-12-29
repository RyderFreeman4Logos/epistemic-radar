# Summary

本文分享将Obsidian配置为类Typora写作体验的方案。核心是关闭Wikilinks改用标准Markdown与相对路径，统一图片至images文件夹，关闭严格换行并开启链接自动更新。仅保留图片重命名等三项插件，避免过度依赖。通过调整快捷键与写作规范，在保持100%Markdown兼容性的同时，获得接近Typora的流畅体验，适合追求轻量跨平台兼容的写作者。

Source: https://x.com/pluvio9yte/status/2063301694428217823?s=12


---

# @Pluvio9yte
**雪踏乌云**

很多人从 Typora 迁移到 Obsidian，真正不适应的不是功能不够，是 Obsidian 默认的工作方式完全不同。其实MD语法是有些反人类的，这篇文章的配置教程能够极大优化Obsidian的人类体验。

声明：此篇文章最好给你的AI看，让AI帮你配置

Typora 的核心体验是：

写作时像排版器，文件仍然是标准 Markdown，图片粘贴后自动落盘、自动引用、路径清楚。

而 Obsidian 默认更偏知识库：

[[wikilink]]、![[image.png]]、vault 结构、反链、图谱、插件生态。

所以如果目标是“像 Typora 一样写 Markdown”，第一步不是装插件，而是先把 Obsidian 从“知识图谱模式”切回“标准 Markdown 模式”。

我的目标只有三个：

1. 写作体验尽量接近 Typora

1. 文件保持标准 Markdown，Typora / VSCode / GitHub 都能正常打开

1. 尽量少依赖容易失效的插件链

最后我采用的是这套配置。

首先，最关键的是关闭 Wikilinks。

路径：

Settings → Files & Links → Use Wikilinks

必须关闭。

这样 Obsidian 不再生成：

[[note]]

或：

![[image.png]]

而是改成标准 Markdown：

note

和：

![](images/image.png)

这是整套方案里最重要的开关。只要还在用 [[ ]]，文件就仍然强绑定 Obsidian，Typora 和 VSCode 打开时体验都会打折。

第二步，把新链接格式改成相对路径。

Settings → Files & Links → New link format

选择：

Relative path to file

这样笔记之间的引用会尽量保持普通文件系统逻辑，而不是依赖 Obsidian 自己的 vault 解析。

对写作者来说，这比“最短路径”或“仅文件名”更稳定，也更适合 Git、博客系统、Typora 和 VSCode。

第三步，统一图片目录。

Settings → Files & Links → Default location for new attachments

推荐设置为：

In subfolder under current folder
Folder name: images

最终结构就是：

txt

/vault   note.md   /images     img1.png     img2.png

这基本就是 Typora 用户最熟悉的图片管理方式。

粘贴图片后，图片进入 images/，正文里生成：

添加到对话

![](images/img1.png)

这比 Obsidian 默认的 ![[img1.png]] 更通用，也更适合以后迁移。

第四步，关闭严格换行。

Settings → Editor → Strict line breaks

关闭。

Typora 用户通常习惯自然换行，而不是严格遵守 Markdown 的双空格换行规则。关闭后，日常写作体验会更接近 Typora。

第五步，开启自动更新链接。

Settings → Files & Links → Automatically update internal links

开启。

这样移动或重命名文件时，Obsidian 会自动帮你更新已有链接，减少断链。

插件方面，我的原则是：少装，只补关键体验。

不建议为了“还原 Typora”堆一长串图片插件。插件链越复杂，未来 Obsidian 升级时越容易坏。

我只推荐三类：

Paste image rename：负责粘贴图片后自动重命名。

推荐命名规则：

txt

{{fileName}}-{{DATE:YYYYMMDDHHmmss}}

比如当前笔记叫“写作工具”，粘贴图片后生成：

txt

写作工具-20260607123456.png

Attachment Management：负责后续管理附件、整理引用、清理冗余图片。

QuickAdd：用于快速新建笔记、套模板、固定写作入口。它不是图片体验的核心，但对长期使用很有帮助。

真正长期稳定的关键，不是插件，而是写作规范。

我的规范很简单：

永远不用 [[ ]]
永远不用 ![[image.png]]
尽量不用 Obsidian 特殊语法
只写标准 Markdown

也就是：

添加到对话

[链接文字](note.md)  ![](images/image.png)

这样写出来的文件，不管以后用 Typora、VSCode、GitHub、静态博客，还是别的 Markdown 工具，都能正常打开。

最后再把快捷键调成 Typora 肌肉记忆：

H1：Cmd / Ctrl + 1
H2：Cmd / Ctrl + 2
H3：Cmd / Ctrl + 3
加粗：Cmd / Ctrl + B
斜体：Cmd / Ctrl + I
链接：Cmd / Ctrl + K
代码块：Cmd / Ctrl + Shift + K

路径：

Settings → Hotkeys

这套配置的取舍很明确。

Typora 输入体验：85% - 90%
图片体验：90% 左右
Markdown 兼容性：100%
知识图谱能力：基本放弃

我的结论是：

如果你想把 Obsidian 当知识库，那就接受它的 wikilink、反链和图谱体系。

但如果你想要的是“Typora 式 Markdown 写作体验”，就应该反过来配置：

关闭 Wikilinks，使用相对路径，把图片放进 images，只写标准 Markdown，再用少量稳定插件补齐图片命名和附件管理。

这样 Obsidian 会更像一个增强版 Typora，而不是一个被插件链绑住的复杂知识库。
