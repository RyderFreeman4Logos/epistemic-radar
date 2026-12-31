# perf(scan): read wide columns only for the rows an aggregate needs them for by jiaoew1991 · Pull Request #537 · lance-format/lance-duckdb

<https://github.com/lance-format/lance-duckdb/pull/537>

摘要 · 网站简介或正文摘录

> count(*) FILTER (WHERE status = 'ok' AND payload IS NOT NULL) needs payload only where status = 'ok' holds, but the scan reads the whole column. The same happens with WHERE status =...

提及这篇文章的推文 · [2138455755456233768](https://x.com/i/status/2138455755456233768)

归档文件 SHA-256 `97ee7f4231a9f4cf9d0338e071e1ca4e0a5c635b117ff6ffdbd7272c444dc08c`
