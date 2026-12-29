# Summary

本文讨论NVIDIA论坛中关于Qwen模型部署的疑问。用户询问服务是否仅限本地访问，并报告了Hermes代理调用自定义模型端点时出现的HTTP 400错误，提示需添加自动工具选择与解析器参数。此外，用户确认测试目标应为dflash而非默认的dense模型。内容涉及网络配置、API参数调试及模型版本确认。

Source: https://forums.developer.nvidia.com/t/dflash-for-qwen3-5-122b-a10b-80-tok-s-on-1x-spark/374328/4


---

btw. this can be accessible only locally? 127.0.0.1? it cannot be reachable from intranet?

I’m asking because from Hermes agent I have:

⚠️ API call failed (attempt 1/3): BadRequestError [HTTP 400]

🔌 Provider: custom Model: qwen

🌐 Endpoint: [http://192.168.50.185:8000/v1](http://192.168.50.185:8000/v1)

📝 Error: HTTP 400: “auto” tool choice requires --enable-auto-tool-choice and --tool-call-parser to be set

📋 Details: {‘message’: ‘“auto” tool choice requires --enable-auto-tool-choice and --tool-call-parser to be set’, ‘type’: ‘BadRequestError’, ‘param’: None, ‘code’: 400}

⏱️ Elapsed: 0.13s Context: 2 msgs, ~5,622 tokens

⚠️ Non-retryable error (HTTP 400) — trying fallback…

🔄 Primary model failed — switching to fallback:

One more q: that “dense” is the one? (default) or dflash is what you want us to test?

I have this when on hermes tool bench rtun