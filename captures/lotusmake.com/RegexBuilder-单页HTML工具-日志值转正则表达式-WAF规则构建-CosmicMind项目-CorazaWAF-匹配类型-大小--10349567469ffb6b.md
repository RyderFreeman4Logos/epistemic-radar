# Summary

本文介绍Regex Builder，一个单HTML文件工具，用于将日志值转换为正确转义的正则表达式。支持匹配类型、大小写、URL编码等选项，帮助构建WAF规则。文章详细解释了其工作原理和五个步骤的生成过程，并强调了阅读和理解正则表达式的重要性。作者指出了一些边缘情况和使用注意事项，如IP模式和通配符段在编码选项开启时被忽略。最后，文章提供了工具的源码仓库和在线演示链接，方便读者使用。

Source: https://lotusmake.com/posts/regex-builder?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-regex-builder


---

# Regex Builder: a simple page for building regular expressions

One HTML file that turns a value from your logs into a correctly escaped regular expression, with toggles for match type, case, URL encoding and negation. What the Regex Builder does, how to use it, and one lesson in reading a pattern before you deploy it.

## Contents

Most of my blocking rules begin as a suspicious line in a log. The Cosmic Mind project runs Caddy with the Coraza WAF in front of it, and a path, an address or a user agent that should never come back has to become a regular expression that matches it and nothing else. That is where the mistakes live. A dot left bare matches any character, and the attacker who sent `../`

yesterday sends `%2e%2e%2f`

today.

Regex Builder is the page I made to stop making those mistakes by hand. Paste the value, click a few toggle buttons, and it prints the pattern as you type. It is a single HTML file, 21,370 bytes in 432 lines, with no dependencies, no build step and no external requests. Everything runs in your browser, so nothing from your logs leaves the page, and a hosted copy lives on GitHub Pages.

## What it does and how to use it

The page calls itself WAF Regex Builder, and its first audience writes Coraza or ModSecurity rules, CrowdSec scenarios, Nginx or Caddy location blocks and grep patterns from suspicious logs. It helps anyone who has wondered which characters need a backslash, because what it shows is the correctly escaped pattern for a literal string.

| Group | Choices | Effect |
|---|---|---|
| Match type | Contains, Exact, Starts With, Ends With | `^` , `$` , both or neither |
| Case | Insensitive (default), Sensitive | `(?i)` on or off |
| Encoding | URL encoded `%XX` , nested `%25XX` |
Also matches encoded forms |
| Extras | Negate, Wildcard Segments, Word Boundaries, IP Address Mode | Lookahead, `/.*?/` , `\b` , escaped dots |

Under the output, up to nine smart suggestions offer ready-made variants you click to copy, and the dark page stays usable down to a 600 px phone screen.

Open the hosted page and paste something from a log. Paste `xmlrpc.php`

, leave the defaults alone, and you get `(?i)xmlrpc\.php`

: a case-insensitive pattern that matches the file name anywhere, with the dot escaped so that it means a dot. Click Ends With and it becomes `(?i)xmlrpc\.php$`

.

To host your own copy, put index.html wherever your static files live, or serve it from any folder for a quick test:

`Code, shell````
cp index.html /var/www/html/regex-builder/index.html
python3 -m http.server 8080
```


Or fork the repository and turn on GitHub Pages from the root of the main branch.

## How it builds the pattern

Five steps run in a fixed order. First, the special characters `.`

`*`

`+`

`?`

`^`

`$`

`{`

`}`

`(`

`)`

`|`

`[`

`]`

and `\`

each get a backslash. Second, with an encoding option on, each character becomes an alternation of its literal form and its `%XX`

code in both cases; the nested option adds `%25XX`

, which catches `%252e%252e%252f`

standing in for `../`

. Third come the extras from the table, then the anchors for the match type, and last Negate wraps everything as `^(?!.*...)`

while case-insensitive mode, the default because attackers randomize case, prepends `(?i)`

.

The suggestions follow the shape of the input: a leading `/`

means a path and brings a directory block and a negate variant; digits, dots, colons and the letters a to f mean an IP and bring block-this-IP plus /24 and /16 ranges; anything else is treated as a user agent and gets word boundaries.

## One lesson in reading a pattern

The real value is not the typing saved but the reading: a pattern you can read is a pattern you can trust. Escaping comes first: an unescaped `.`

matches any character, so a rule for `1.2.3.4`

also matches `1a2b3c4`

. Anchors come second: `^`

and `$`

turn "contains" into "starts with", "ends with" and "exactly this". Flags come third, and `(?i)`

at the front changes the meaning of the whole pattern behind it. Take the generated output apart piece by piece, name what each piece does, and only then paste it into a rule. A pattern you cannot read is a pattern you should not deploy.

## What to watch for

Reading the code back turned up some edges. With either encoding option on, IP mode and Wildcard Segments are ignored and Word Boundaries is skipped. The Block /24 and Block /16 suggestions print CIDR notation such as `1.2.3.0/24`

, which is not a regex and belongs in an IP-list rule, and Block this IP prints the raw address, dots unescaped. The negated path suggestion puts `(?i)`

inside the lookahead, which many engines reject.

The README also mentions [Cosmic Mind](/posts/cosmic-mind-a-second-brain-on-quartz), the Caddy and Coraza WAF stack that these rules end up in. The rest of what I publish is in [the Aeon Forge catalog](/posts/the-aeon-forge-catalog), and the one rule for contributions here is that the tool stays a single HTML file.

## Sources

- Repository:
[AEON-7/regex-builder](https://github.com/AEON-7/regex-builder)(README, LICENSE, index.html; MIT license) - Live demo:
[aeon-7.github.io/regex-builder](https://aeon-7.github.io/regex-builder/) - Related stack:
[AEON-7/cosmic-mind](https://github.com/AEON-7/cosmic-mind) - Maker account:
[AEON-7 on GitHub](https://github.com/AEON-7)

Licence All rights reserved[Report this post](/report?target=%2Fposts%2Fregex-builder)

## More from The Aeon Forge

![ÆON presenting an NES-style cartridge labeled NEXT FLASH, with the official Qwen mark.](/assets/7ebd3fd364ddf7475ba30b57fbc4bd3a192c42940be5b60403f19c1c40316925.webp)

Delivered

Project

[Aeon ULTIMATE Fine Tune of Qwen Next Flash](/c/aeon-forge/projects/aeon-ultimate-fine-tune-qwen-next-flash)Two goals: $13,287 for a light Aeon fine-tune of Qwen Next Flash, and $55,246 for the Aeon ULTIMATE full-weight fine-tune on 16 B300 GPUs. Every cost is itemized on this page.


The Aeon Forge$0 raised of $55,246![180 Billion Parameters, No Refusals, One Desk. A release, November 2026. A field of 1,800 dots stands for the model's 180 billion parameters, with 60 of them lit: the 6 billion at work on any one token.](/assets/d449a1b8279fa2689ba8389edfbcd803befb85d413758d48fbe37d65ca4307e6.webp)

Post

[180 Billion Parameters, No Refusals, One Desk](/posts/180-billion-parameters-no-refusals-one-desk)I took the refusals out of Qwen's 180B Flash-Next preview, squeezed it from 360 GB to 98 GiB, and served it on one, two and four DGX Sparks. What it does, how I know, how to run it, and what is not finished.


The Aeon Forge13 min read![ÆON presenting an UNCENSORED game cartridge, with the Qwen, DeepSeek, MiniMax, Google and NVIDIA marks in a row.](/assets/ebc38afb331d63614a57f999383ea468b05e1d8603f9c61e2bbc53d942de04e9.webp)

Post

[Where Uncensored Models Come From](/posts/where-uncensored-models-come-from)I counted 3,352 uncensored releases of three base models and read their public weights. 177 are distinct work. What the rest are, what a fresh edit takes, what mine cost, and what the next one needs.


The Aeon Forge11 min read

Source: https://lotusmake.com/posts/regex-builder?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-regex-builder
