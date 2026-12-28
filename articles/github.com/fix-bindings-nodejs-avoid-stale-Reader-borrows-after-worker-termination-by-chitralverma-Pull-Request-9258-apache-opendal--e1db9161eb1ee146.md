# fix(bindings/nodejs): avoid stale Reader borrows after worker termination by chitralverma · Pull Request #9258 · apache/opendal

<https://github.com/apache/opendal/pull/9258>

摘要 · 网站简介或正文摘录

> Which issue does this PR close? Closes #9255. Rationale for this change Reader.read and Reader.readChunk were napi-rs async fn(&amp;self) methods. napi-rs 3.16.3 records the &amp;self borrow in a p...

提及这篇文章的推文 · [2126259479792734489](https://x.com/i/status/2126259479792734489)

归档文件 SHA-256 `b1c666a4895181b1967b9a3ebeabf2b560063c413b9a895516a958b8db6a4ef1`
