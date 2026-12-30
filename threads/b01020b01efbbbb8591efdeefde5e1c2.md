# @Pluvio9yte
**雪踏乌云**

Source: https://x.com/pluvio9yte/status/2077331442330431494?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @Pluvio9yte (雪踏乌云)

- ID: `2077331442330431494`
- URL: https://x.com/Pluvio9yte/status/2077331442330431494

Claude Code 读不了微信公众号文章，我花了十分钟解决，做成了一个开源 skill。

昨天让 Claude Code 帮我查看一篇公众号文章的稿，把链接丢进去，WebFetch 直接返回「环境异常，请完成验证」。换 Jina Reader 绕了一层，同样被拦。

两个工具都挂在同一个地方：微信检测到请求不是从微信 App 里发出的，直接弹验证码页面，连 HTML 都不给你。

查了一下微信的拦截逻辑，第一层检查很简单——看 HTTP 请求头里的 User-Agent 有没有 MicroMessenger 这个关键词。
普通浏览器的 UA 里不带这个词，微信服务器就判定你是外部访问，返回一个提示页让你在微信里打开。

解法也很直接：把 User-Agent 换成微信 iOS WebView 的格式，带上 MicroMessenger/8.0.49，再加一个 Referer: https://mp.weixin.qq.com/，用 curl 一打就通了。3MB 的完整 HTML 直接拿到手。

拿到 HTML 之后要做三件事：
从 JavaScript 变量 msg_title 里取标题，从 meta 标签里取作者名，从 id="js_content" 的 div 里取正文。
微信的 HTML 有个坑——msg_title 有时候用双引号包，有时候用单引号包，第一版正则只匹配了双引号，跑出来标题是空的。加了多模式匹配之后才全部提取成功。

写完脚本我跑了一遍，那篇井底之硅的文章，标题、作者、发布时间、7025 字正文全部拿到，是干净的 Markdown形式

整个脚本用的全是 Python 标准库——urllib 发请求，re 解析 HTML，json 输出结果。零依赖，不需要 API key，不需要装 Playwright 或 Selenium，任何装了 Python 的机器都能跑。

做完之后我把它包成了两个版本。

一个是项目内部用的 ra-公众号提取，绑定了我的内容创作系统的存储规则，提取的源文件自动存进 .internal/ 隐私区，洗稿、选题、视频制作流程可以直接调用。

另一个是可移植版 rn-wechat-extract，放进了 rnskill 开源仓库。这个版本不绑定任何项目结构，输出路径由 --output-dir 参数决定，装到任何 Claude Code / Codex 项目里都能用。

安装方式：

npx -y skills add Pluviobyte/rnskill --skill rn-wechat-extract

或者手动把 skills/rn-wechat-extract/ 目录复制到你项目的 .claude/skills/ 下面。

用法就一行命令：

python3 fetch_wechat.py "https://mp.weixin.qq.com/s/xxxx" --output-dir ./output

它会输出一个 JSON，告诉你标题、作者、字数和文件路径。

有几个边界情况要知道：短时间内对同一个 IP 大量请求会触发滑块验证码，等几分钟再试就行；需要登录或付费的文章拿不到；图片是懒加载的 data-src，脚本只提取文字，不下载图。

这个 skill 解决的问题很具体：Agent 工作流里遇到微信公众号链接时，不用再让用户手动复制粘贴文章内容。一行命令，全文提取，下游 skill 直接接。

> **Quoted reply chain (quote depth 1/10): @Pluvio9yte/2077330930663088245**
>
> #### Q1 @Pluvio9yte (雪踏乌云)
>
> - ID: `2077330930663088245`
> - URL: https://x.com/Pluvio9yte/status/2077330930663088245
>
> 开源公众号文章解析Skill，Claude Code或者Codex直接访问公众号链接是无法访问的
>
> 所以让Grok查了下原理，制作了这个skill，能够让Agent下载阅读公众号的内容和图片
>
> 地址  
> https://github.com/Pluviobyte/rnskill
>
>> **Quoted reply chain (quote depth 2/10): @Pluvio9yte/2077326405105529013**
>>
>> #### Q1 @Pluvio9yte (雪踏乌云)
>>
>> - ID: `2077326405105529013`
>> - URL: https://x.com/Pluvio9yte/status/2077326405105529013
>>
>> 接入anysearch后，我的agent搜索效率提高了
>>
>> Parallel、Perplexity、Tavily 这些搜索工具给 Agent 用，有个一直没解决好的问题——返回的是链接加摘要，Agent 拿到之后还要自己点开网页、筛选内容、判断哪条有用。金融、学术、代码这些垂直领域的搜索质量更差。输出没有结构，光解析内容就要烧掉大量 token。
>>
>> 分享一个我一直在用的为 AI Agent 设计的搜索基础设施 —AnySearch，一个为 Agent 量身打造的「搜索 Skill」：
>> - 实时网页搜索  
>> - 支持金融、学术、代码、社会媒体等垂直领域搜索  
>> - 直接把网页转成干净的 Markdown（extract）  
>> - 输出结构化，Agent 能直接拿来用
>>
>> 安装 AnySearch SKILL 超级简单：复制下方提示词并发送给你的 Agent，即可自动完成安装：
>>
>> [video](https://video.twimg.com/amplify_video/2077326297496489984/vid/avc1/3840x2152/uwdMI329Zd1e7gYq.mp4?tag=28)
>>
