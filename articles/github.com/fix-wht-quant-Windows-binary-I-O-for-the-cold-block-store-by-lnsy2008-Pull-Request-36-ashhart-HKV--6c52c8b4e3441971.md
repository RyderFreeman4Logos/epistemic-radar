# fix(wht_quant): Windows binary I/O for the cold block store by lnsy2008 · Pull Request #36 · ashhart/HKV

<https://github.com/ashhart/HKV/pull/36>

摘要 · 网站简介或正文摘录

> What HorizonWHTColdArchive (the v0.6.0 WHT-quantized cold KV block store) does its positional block I/O with bare os.pwrite / os.pread, and opens the block file without O_BINARY. Both are broken on...

提及这篇文章的推文 · [2138221141869367575](https://x.com/i/status/2138221141869367575)

归档文件 SHA-256 `4bf8fed37cebbc9beac2bf868dfed023ead3b963e349a98f7972e036bae7c7ea`
