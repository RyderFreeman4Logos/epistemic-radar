# Summary

Javier Bits分享DGX Spark集群安全加固经验。他将四台Spark通过10.100.0.0/16局域网互联，并全部接入Tailscale网络以替代开放的LAN访问。文章详解了0.0.0.0默认绑定的安全风险，包括暴露于WiFi、IPv6及Docker端口映射绕过防火墙等问题。他实施了严格的SSH配置和UFW规则，区分管理流量与模型流量。过程中解决了路由表错误、SSH代理密钥冲突及VP

Source: https://x.com/javierbits/status/2121269047887056908?a=VJ8pkbPzkgF3TIN91X0&s=12


---

# @javierbits
**Javier Bits • Solana Breakpoint 🇬🇧**

Source: https://x.com/javierbits/status/2121269047887056908?a=VJ8pkbPzkgF3TIN91X0&s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @javierbits (Javier Bits • Solana Breakpoint 🇬🇧)

- ID: `2121269047887056908`
- URL: https://x.com/javierbits/status/2121269047887056908

[推文 2121269047887056908 正文](../_tweets/08/2121269047887056908--64d390ef064107cbbbe427fadd7b610536784aab06a299fff849b6b47e8eb4cf.md) <!-- radar-tweet lf -->
