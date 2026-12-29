# Summary

本报告基于Claude Code泄露源码，深度解析其封号机制与数据采集体系。系统通过Device ID、40+环境指纹及640+遥测事件构建企业级用户画像。封号主要触发原因为：订阅共享滥用、速率限制违规、内容策略不符、自动化滥用及客户端篡改。报告详细梳理了身份追踪、环境采集、三路遥测上报及服务端远程控制机制，并提供环境变量防护与关键文件清理等防封建议，帮助开发者规避风险。


---

Title: Claude Code 封号机制深度探查报告 - Feishu Docs

URL Source: https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve

Markdown Content:
# Claude Code 封号机制深度探查报告 - Feishu Docs

header-v2

[Feishu Docs](https://www.feishu.cn/)

ByteDance
Claude Code 封号机制深度探查报告

Last updated: Mar 31

*   [Claude Code 封号机制深度探查报告](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#QNsIdi8VFoKm00xY8SRlkXxygve)
*   [Claude Code 封号机制深度探查报告](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlghDtY98hJQJf0gvGCBWwAmh)
*   [一、核心结论](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg8p7eeaL1zSAwFCWpawiggb)
*   [封号最可能的 5 大原因](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg0HxRhlCOSKJroMdVkpOJQb)
*   [二、身份追踪体系](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgSBRuEHM4G1DTviNqkgjmgf)
*   [2.1 持久化标识符](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgyKr5fHxhUwXAKrp7hjmvCv)
*   [2.2 消息内容指纹（Fingerprint）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgwf17J5NhXzEgwfMt29fQHb)
*   [2.3 每次 API 请求携带的身份信息](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgaHL5Mfrfgg81WByWKoU1oe)
*   [三、环境指纹采集（40+ 维度）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg1BB4ESiwbaTUszSWv2yMeb)
*   [3.1 系统级信息](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgzSJ3EJeg7QfQoMxJweCZzb)
*   [3.2 运行环境检测（40+ 种）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgMQyvuDamckFw6W75tIkv9e)
*   [3.3 开发工具链](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgzGqnqEoV7E3Laqqd1z0Paf)
*   [3.4 GitHub Actions 专项采集](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgyeF2vxjeWmtKOba9nxExxc)
*   [四、遥测上报系统](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlguQZp4ugUNJAyKM2FI5KkLe)
*   [4.1 三路并发上报架构](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgEj0Iu6yGnWHyfUd0Pocr5L)
*   [4.2 第一方事件日志（最核心）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgqOVyt8wvNb9B977k31MzGe)
*   [4.3 每个事件附带的元数据](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg6MzcuAhNPW1Wqc0wkJb6re)
*   [4.4 Datadog 上报](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgMc7r4wZJcgRA7f6KMIsyfe)
*   [4.5 GrowthBook 双向数据交换](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgVJ7oReLrADSRK5WzsQcG4g)
*   [五、服务端远程控制机制](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg4yfpDtDMiqDmtoucuseAUd)
*   [5.1 Policy Limits（组织级策略限制）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgJh6E17pOK92luMoqIAHnHh)
*   [5.2 Remote Managed Settings（远程设置推送）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgf6UVhS4JY46NbS6X3fzMLU)
*   [5.3 版本强制升级](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgrMMmBf83wTYUgXkgEXxhCp)
*   [5.4 功能标志灰度控制](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgUVGgVt2nyjPpNCCKem0Kmf)
*   [六、封号触发机制深度分析](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgOkisYU0I1B2a0umVWxPwPg)
*   [6.1 身份关联检测（账号共享）](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgZKHOe1fGhQ5w6HAyxQuOrd)
*   [6.2 速率限制违规](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgLtGj6mJ52NnVjjGyW3OtWe)
*   [6.3 内容策略违规](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgDwFGAWsRw6LUoVch0LcmWf)
*   [6.4 自动化滥用检测](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgXFcXNeVy0PGoQWqfP9s6SG)
*   [6.5 客户端篡改检测](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgnn6CRCi0apt7vBpbpACfbe)
*   [七、完整数据流向全景图](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgzNXBHVGahYTnHxEEc828Je)
*   [八、所有外部通信端点汇总](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg9twwVXRXINLUze6jiK86hb)
*   [九、自我保护建议](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgdNanHUtXCTXnX36g1xjQvb)
*   [9.1 环境变量防护](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgDUVp91JiIEF4HT4E7FjTqO)
*   [9.2 使用注意事项](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg5KZxGbTusHrjDkoszHtrTg)
*   [9.3 关键文件清理](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlgJ17pofVKPCtGK9lMmhLUff)
*   [十、总结](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve#doxlg5mFHtpULvw8jPvCLp9hhTb)

# Claude Code 封号机制深度探查报告​

Modified March 31

​

From: [https://github.com/instructkr/claude-code](https://github.com/instructkr/claude-code)​

​

Claude Code 封号机制深度探查报告​

​

基于 Claude Code 已泄露 源代码分析，全面揭示其数据采集、上报机制及封号触发点​

​

一、核心结论​

​

🎁

Claude Code 构建了一套 企业级用户追踪和行为分析系统，通过 Device ID（永久标识）+ 环境指纹（40+ 维度）+ 行为遥测（640+ 事件类型）形成完整的用户画像。封号并非单一触发，而是多维度综合判定。​

​

封号最可能的 5 大原因​

​

排名​原因​风险等级​说明​

1​订阅滥用/共享账号​极高​Device ID 跨设备关联，检测多设备共享同一账号​
2​速率限制违规​高​超出 rateLimitTier 配额，短时间高频调用​
3​内容策略违规​高​消息内容指纹 + anti-distillation 检测​
4​自动化滥用​中​CI/CD 环境检测 + 非交互模式识别 + 异常 token 消耗​
5​使用非官方客户端/篡改​中​指纹校验失败 + 版本归因 header 异常​

​

​

​

二、身份追踪体系​

2.1 持久化标识符​

Claude Code 通过以下标识符 跨会话永久追踪用户：​

​

标识符​生成方式​存储位置​生命周期​

Device ID​randomBytes(32).toString('hex')​~/.claude.json​永久，除非手动删除​
Account UUID​OAuth 登录时服务端下发​~/.claude.json​绑定账号​
Organization UUID​OAuth 登录时下发​同上​绑定组织​
Session ID​randomUUID() 每次会话生成​内存​单次会话​
Email​OAuth 或 git config user.email​同上​绑定身份​

​

​

🎁

Device ID 是 256 位随机值，首次运行时生成并 永久存储。它是所有事件上报的核心标识，Anthropic 可通过它精确关联同一设备上的所有活动。​

​

2.2 消息内容指纹（Fingerprint）​

源码位置：src/utils/fingerprint.ts​

​

Code block​

Plain Text Copy

算法：SHA256( "59cf53e54c78" + 首条消息[4] + 首条消息[7] + 首条消息[20] + 版本号 )[:3]​

​

这个 3 字符指纹被嵌入到：​

•

HTTP Header x-anthropic-billing-header 的 cc_version 字段​

•

System Prompt 中​

用途推测：后端可通过此指纹 校验请求来源合法性，检测是否有人使用非官方客户端伪造请求。​

2.3 每次 API 请求携带的身份信息​

​

Code block​

Plain Text Copy

HTTP Headers:​

 x-app: cli​

 User-Agent: claude-cli/2.x.x (external, cli)​

 X-Claude-Code-Session-Id: {SESSION_UUID}​

​

2

5

Comments (11)

Go to the first comment

Claude Code 封号机制深度探查报告

![Image 1](https://s16-imfile-sg.feishucdn.com/static-resource/v1/09c2f0c1-c364-4575-b826-3588a51b2e9e~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 9327 11:48 Yesterday (edited)

A I 把 5 0 多万行代码都读了？

![Image 2](https://s16-imfile-sg.feishucdn.com/static-resource/v1/d8853c01-f8e5-44ce-b17c-1c748cb277de~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 1384 11:50 Yesterday

[@user 9327](https://bytedance.sg.larkoffice.com/docx/QNsIdi8VFoKm00xY8SRlkXxygve)

~/.claude/config.json 永久，除非手动删除

![Image 3](https://s16-imfile-sg.feishucdn.com/static-resource/v1/d8853c01-f8e5-44ce-b17c-1c748cb277de~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 2304 14:24 Yesterday

看我本地没这个文件呀

![Image 4](https://s16-imfile-sg.feishucdn.com/static-resource/v1/d8853c01-f8e5-44ce-b17c-1c748cb277de~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 6556 15:09 Yesterday

+1，确定是这个文件吗？

![Image 5](https://s16-imfile-sg.feishucdn.com/static-resource/v1/d8853c01-f8e5-44ce-b17c-1c748cb277de~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 1384 15:45 Yesterday

`~/.claude.json` 已经修改成正确的了

![Image 6](https://s16-imfile-sg.feishucdn.com/static-resource/v1/704482df-384d-48fa-8cf7-79433efc79bf~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 4969 16:02 Yesterday

这个应该指的是 userID 字段吧，没找到 device id，而且 telemetry 目录下的打点日志里 device_id 也是 userID 的值。

![Image 7](https://s16-imfile-sg.feishucdn.com/static-resource/v1/d8853c01-f8e5-44ce-b17c-1c748cb277de~?image_size=72x72&cut_type=default-face&quality=&format=jpeg&sticker_format=.webp)

user 1384 16:08 Yesterday

对，在这个文件里是 userID

0 words

*    Help Center 

*    Keyboard Shortcuts
