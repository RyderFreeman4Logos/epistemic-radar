# Summary

本文指出SecondFi钱包在Ed25519签名实现中存在严重安全漏洞。标准做法应使用秘密前缀与消息生成随机数k，但SecondFi仅使用消息哈希，导致k值公开。攻击者只需获取一笔已签名交易即可推算出用户私钥。专家批评这是典型的自造加密轮子失误，属根本性设计缺陷，呼吁生态正视问题并问责开发团队。

Source: https://x.com/evilcos/status/2070314113105080353?s=12


---

# @evilcos
**Cos(余弦)😶‍🌫️**

所以 @secondfiapp 把 Ed25519 签名中的机密 k 值变相暴露了？

正确做法：

k = SHA512(secret_prefix || message) mod L

SecondFi 做法：

k = SHA512(M) mod L

只要用户签过一笔交易（这里是 tx_hash），M 任何人可以得到，于是 k 值也就知道，接着根据公式：

S = k + H(R || A || M) · a mod L

> **Tay 💖** (@tayvano_):
> One of my 4am tweets mentions nonce reuse. I was speaking casually bc I was flabbergasted by just how fucking stupid this is. And nonce reuse is historically the stupidest thing so they got crossed in my heads.
>
> I got the other one right, so I'll repeat it now:
>
> These guys rolled their own crypto so fucking hard that anyone could get your private key from public information.
>
> Cardano should stop obsessing over whether this is a Cardano hack and realize that THIS IS INSANE. Fucking up the nonces is common with ECDSA. It is NOT EdDSA/Ed25519. This shit was intentionally DESIGNED to eliminate the footguns that are common with EDCSA.
>
> It took WORK for the developers of this wallet to accomplish this. Using the standard crypto libs—which are used by all wallets in a sane universe—would NOT result in this issue.
>
> If you are building a wallet and cant get the bare minimum correct, you deserve to die a violent and bloody death.
>
> NO ONE should not expect someone who cannot even walk to be able to run, jump, skip, hop, etc. And ALL of those skills are necessary when building a wallet in this adversarial ass space.
>
> This must be the end of Emurgo/SecondFi/Yoroi. If you forgive and forget, you are sealing your own fate and being willfully fucking retarded.
>
>> **Mark Karpelès** (@MagicalTux):
>> SecondFi security issue wasn't a nonce reuse, or a weak key, but a public nonce used to sign keys. The Ed25519 standard defines how you are supposed to generate nonces, using a secret prefix. SecondFi didn't have a secret prefix at all, meaning anyone could derive the nonce by just seeing a signed transaction.
>>
>> Rolling your own crypto code is dangerous, I'm guessing the wallet wasn't audited, resulting in this problem going undetected.
>>
>> Read more at Tibane: https://www.tibane.net/research/secondfi-cardano
