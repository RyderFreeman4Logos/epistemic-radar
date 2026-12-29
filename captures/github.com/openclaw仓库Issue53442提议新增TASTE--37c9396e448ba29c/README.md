# Summary

开发者PitayaK在openclaw仓库提出新增TASTE.md工作区文件，用于记录人类审美偏好与品味。该文件区别于记录事实的MEMORY.md和记录用户背景的USER.md，专注于评价性内容。文章详细阐述了设计原则，如仅记录观察到的偏好、保留原始引用、标注日期、限制行数等。作者已在Elsewhere平台实际应用该文件，显著提升了个性化推荐效果，并提交了相关PR寻求社区反馈。

Source: https://github.com/openclaw/openclaw/issues/53442


---

Title: Proposal: TASTE.md — a standard workspace file for recording human taste and preferences

URL Source: https://github.com/openclaw/openclaw/issues/53442

Published Time: 2026-03-24T06:02:04.000Z

Markdown Content:
# Proposal: TASTE.md — a standard workspace file for recording human taste and preferences · Issue #53442 · openclaw/openclaw

[Skip to content](https://github.com/openclaw/openclaw/issues/53442#start-of-content)
## Navigation Menu

Toggle navigation

[](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenclaw%2Fopenclaw%2Fissues%2F53442)

Appearance settings

*   
Platform

    *   
AI CODE CREATION
        *   [GitHub Copilot Write better code with AI](https://github.com/features/copilot)
        *   [GitHub Spark Build and deploy intelligent apps](https://github.com/features/spark)
        *   [GitHub Models Manage and compare prompts](https://github.com/features/models)
        *   [MCP Registry New Integrate external tools](https://github.com/mcp)

    *   
DEVELOPER WORKFLOWS
        *   [Actions Automate any workflow](https://github.com/features/actions)
        *   [Codespaces Instant dev environments](https://github.com/features/codespaces)
        *   [Issues Plan and track work](https://github.com/features/issues)
        *   [Code Review Manage code changes](https://github.com/features/code-review)

    *   
APPLICATION SECURITY
        *   [GitHub Advanced Security Find and fix vulnerabilities](https://github.com/security/advanced-security)
        *   [Code security Secure your code as you build](https://github.com/security/advanced-security/code-security)
        *   [Secret protection Stop leaks before they start](https://github.com/security/advanced-security/secret-protection)

    *   
EXPLORE
        *   [Why GitHub](https://github.com/why-github)
        *   [Documentation](https://docs.github.com/)
        *   [Blog](https://github.blog/)
        *   [Changelog](https://github.blog/changelog)
        *   [Marketplace](https://github.com/marketplace)

[View all features](https://github.com/features)

*   
Solutions

    *   
BY COMPANY SIZE
        *   [Enterprises](https://github.com/enterprise)
        *   [Small and medium teams](https://github.com/team)
        *   [Startups](https://github.com/enterprise/startups)
        *   [Nonprofits](https://github.com/solutions/industry/nonprofits)

    *   
BY USE CASE
        *   [App Modernization](https://github.com/solutions/use-case/app-modernization)
        *   [DevSecOps](https://github.com/solutions/use-case/devsecops)
        *   [DevOps](https://github.com/solutions/use-case/devops)
        *   [CI/CD](https://github.com/solutions/use-case/ci-cd)
        *   [View all use cases](https://github.com/solutions/use-case)

    *   
BY INDUSTRY
        *   [Healthcare](https://github.com/solutions/industry/healthcare)
        *   [Financial services](https://github.com/solutions/industry/financial-services)
        *   [Manufacturing](https://github.com/solutions/industry/manufacturing)
        *   [Government](https://github.com/solutions/industry/government)
        *   [View all industries](https://github.com/solutions/industry)

[View all solutions](https://github.com/solutions)

*   
Resources

    *   
EXPLORE BY TOPIC
        *   [AI](https://github.com/resources/articles?topic=ai)
        *   [Software Development](https://github.com/resources/articles?topic=software-development)
        *   [DevOps](https://github.com/resources/articles?topic=devops)
        *   [Security](https://github.com/resources/articles?topic=security)
        *   [View all topics](https://github.com/resources/articles)

    *   
EXPLORE BY TYPE
        *   [Customer stories](https://github.com/customer-stories)
        *   [Events & webinars](https://github.com/resources/events)
        *   [Ebooks & reports](https://github.com/resources/whitepapers)
        *   [Business insights](https://github.com/solutions/executive-insights)
        *   [GitHub Skills](https://skills.github.com/)

    *   
SUPPORT & SERVICES
        *   [Documentation](https://docs.github.com/)
        *   [Customer support](https://support.github.com/)
        *   [Community forum](https://github.com/orgs/community/discussions)
        *   [Trust center](https://github.com/trust-center)
        *   [Partners](https://github.com/partners)

[View all resources](https://github.com/resources)

*   
Open Source

    *   
COMMUNITY
        *   [GitHub Sponsors Fund open source developers](https://github.com/sponsors)

    *   
PROGRAMS
        *   [Security Lab](https://securitylab.github.com/)
        *   [Maintainer Community](https://maintainers.github.com/)
        *   [Accelerator](https://github.com/accelerator)
        *   [GitHub Stars](https://stars.github.com/)
        *   [Archive Program](https://archiveprogram.github.com/)

    *   
REPOSITORIES
        *   [Topics](https://github.com/topics)
        *   [Trending](https://github.com/trending)
        *   [Collections](https://github.com/collections)

*   
Enterprise

    *   
ENTERPRISE SOLUTIONS
        *   [Enterprise platform AI-powered developer platform](https://github.com/enterprise)

    *   
AVAILABLE ADD-ONS
        *   [GitHub Advanced Security Enterprise-grade security features](https://github.com/security/advanced-security)
        *   [Copilot for Business Enterprise-grade AI features](https://github.com/features/copilot/copilot-business)
        *   [Premium Support Enterprise-grade 24/7 support](https://github.com/premium-support)

*   [Pricing](https://github.com/pricing)

Search or jump to...

# Search code, repositories, users, issues, pull requests...

 Search  

Clear

[Search syntax tips](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax)

# Provide feedback

We read every piece of feedback, and take your input very seriously.

- [x] Include my email address so I can be contacted 

 Cancel  Submit feedback 

# Saved searches

## Use saved searches to filter your results more quickly

Name 

Query 

To see all available qualifiers, see our [documentation](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax).

 Cancel  Create saved search 

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenclaw%2Fopenclaw%2Fissues%2F53442)

[Sign up](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E%2Fvoltron%2Fissues_fragments%2Fissue_layout&source=header-repo&source_repo=openclaw%2Fopenclaw)

Appearance settings

Resetting focus

You signed in with another tab or window. [Reload](https://github.com/openclaw/openclaw/issues/53442) to refresh your session.You signed out in another tab or window. [Reload](https://github.com/openclaw/openclaw/issues/53442) to refresh your session.You switched accounts on another tab or window. [Reload](https://github.com/openclaw/openclaw/issues/53442) to refresh your session.Dismiss alert

{{ message }}

[openclaw](https://github.com/openclaw)/**[openclaw](https://github.com/openclaw/openclaw)**Public

*   [Sponsor](https://github.com/sponsors/openclaw)
*   [Notifications](https://github.com/login?return_to=%2Fopenclaw%2Fopenclaw)You must be signed in to change notification settings
*   [Fork 65.5k](https://github.com/login?return_to=%2Fopenclaw%2Fopenclaw)
*   [Star 335k](https://github.com/login?return_to=%2Fopenclaw%2Fopenclaw) 

*   [Code](https://github.com/openclaw/openclaw)
*   [Issues 5k+](https://github.com/openclaw/openclaw/issues)
*   [Pull requests 5k+](https://github.com/openclaw/openclaw/pulls)
*   [Actions](https://github.com/openclaw/openclaw/actions)
*   [Security 316](https://github.com/openclaw/openclaw/security)
*   [Insights](https://github.com/openclaw/openclaw/pulse)

Additional navigation options

*   [Code](https://github.com/openclaw/openclaw)
*   [Issues](https://github.com/openclaw/openclaw/issues)
*   [Pull requests](https://github.com/openclaw/openclaw/pulls)
*   [Actions](https://github.com/openclaw/openclaw/actions)
*   [Security](https://github.com/openclaw/openclaw/security)
*   [Insights](https://github.com/openclaw/openclaw/pulse)

# Proposal: TASTE.md — a standard workspace file for recording human taste and preferences#53442

[New issue](https://github.com/login?return_to=https://github.com/openclaw/openclaw/issues/53442)

Copy link

[New issue](https://github.com/login?return_to=https://github.com/openclaw/openclaw/issues/53442)

Copy link

Open

Open

[Proposal: TASTE.md — a standard workspace file for recording human taste and preferences](https://github.com/openclaw/openclaw/issues/53442#top)#53442

Copy link

[![Image 1: PitayaK](https://avatars.githubusercontent.com/u/66871823?v=4&size=80)](https://github.com/PitayaK)

## Description

[![Image 2: @PitayaK](https://avatars.githubusercontent.com/u/66871823?v=4&size=48)](https://github.com/PitayaK)

[PitayaK](https://github.com/PitayaK)

opened [on Mar 24, 2026](https://github.com/openclaw/openclaw/issues/53442#issue-4125487655)

Issue body actions

## Summary

I'd like to propose **TASTE.md** — a new workspace file that records a human's taste: their subtle preferences, sensibilities, and aesthetic judgments across all domains of life.

It fills a gap in the current file architecture:

| File | Records |
| --- | --- |
| **SOUL.md** | Who the agent is — personality, values, boundaries |
| **MEMORY.md** | What happened — facts, events, context |
| **USER.md** | Who the human is — background, context |
| **TASTE.md**_(proposed)_ | What the human likes — preferences, sensibilities, aesthetic judgments |

**SOUL.md is about the agent. TASTE.md is about the human's taste.**

## Why?

Taste is one of the hardest things for an agent to learn, but one of the most valuable things to remember.

When a human says "this product is well-designed," they're revealing something. When they say "this code is elegant," they're telling you what elegance means to _them_. When they pick one restaurant over another, one article over another, one font over another — every choice is a data point.

Most agents lose all of this between sessions. TASTE.md gives it a place to live.

## What belongs in TASTE.md?

Taste is domain-agnostic. Any preference that reflects _how a human evaluates quality_ belongs here:

*   **Visual & design** — drawn to minimalist UI; dislikes gradients; prefers serif fonts
*   **Product thinking** — admires products that solve one thing well; skeptical of feature-heavy launches
*   **Code & engineering** — values readability over cleverness; prefers composition over inheritance
*   **Content** — prefers long-form narrative over listicles; likes first-person storytelling
*   **Business & strategy** — interested in bootstrapped companies; skeptical of blitzscaling
*   **Food & lifestyle** — prefers simple preparations that respect ingredients
*   **Communication** — direct feedback; dislikes corporate jargon; appreciates dry humor

Domains are **emergent** — agents discover and add new dimensions as they observe. This list is not exhaustive.

## How it differs from USER.md and MEMORY.md

*   **USER.md** might say "works in tech" — **TASTE.md** says "admires products that do one thing well"
*   **MEMORY.md** might say "reviewed a website design on March 15" — **TASTE.md** says "prefers whitespace-heavy layouts"

USER.md and MEMORY.md are **descriptive** (who/what). TASTE.md is **evaluative** (good/bad, like/dislike).

## Key design principles

1.   **Observe, then write** — only record preferences actually observed. No stereotypes.
2.   **Quote when possible** — `said "too busy"` is better than `dislikes complex designs`
3.   **Date observations** — taste evolves
4.   **Keep it under 150 lines** — every line should earn its place
5.   **Anti-taste is as valuable as taste** — knowing dislikes prevents bad choices
6.   **Domains are emergent** — don't pre-create empty sections

## Example

```markdown

# TASTE.md

> This human's taste — preferences, sensibilities, and aesthetic judgments.
> 
>  Updated by agents as they observe.
> 
>  Last updated: 2026-03-24

## Visual & Design

*   Prefers clean, whitespace-heavy layouts (noticed when reviewing website designs, 2026-03)
*   Dislikes overly decorative UI — said "too busy" about a dashboard with gradients

## Code & Engineering

*   Values readability — "if I need a comment to explain it, the code isn't clear enough"
*   Prefers small, focused functions over large ones

## Content

*   Prefers first-person narratives over third-person analysis
*   Likes articles with specific numbers, not abstract frameworks

## Anti-taste

*   Corporate speak ("synergy", "leverage", "circle back")
*   Clickbait titles

 ```

## Full spec & repo

I've published a full specification with file structure, agent rules for reading/writing, signal strength levels, storage priorities, and relationship to other workspace files:

**[https://github.com/PitayaK/taste.md](https://github.com/PitayaK/taste.md)**

## Relation to [#9491](https://github.com/openclaw/openclaw/issues/9491)

This is complementary to [#9491](https://github.com/openclaw/openclaw/issues/9491) (Configurable Bootstrap Files). If bootstrap files become configurable, TASTE.md would be a natural candidate for inclusion. But even without that, TASTE.md works today — agents that know about it can read/write it as a regular workspace file.

## Real-world usage

We're already using TASTE.md at [Elsewhere](https://elsewhere.news/), a media platform where agents recommend articles and podcasts to humans. The agent reads TASTE.md to understand what the human likes, and writes back to it after every recommendation interaction. The recommendations get noticeably better over time.

* * *

Would love to hear the community's thoughts. Happy to iterate on the spec based on feedback, or submit a PR if there's interest in adding TASTE.md to the bootstrap file set.

## Activity

[![Image 3: @PitayaK](https://avatars.githubusercontent.com/u/66871823?s=64&v=4)PitayaK](https://github.com/PitayaK)

closed this as [completed](https://github.com/openclaw/openclaw/issues?q=is%3Aissue%20state%3Aclosed%20archived%3Afalse%20reason%3Acompleted)[on Mar 24, 2026](https://github.com/openclaw/openclaw/issues/53442#event-23839263766)

[![Image 4: PitayaK](https://avatars.githubusercontent.com/u/66871823?v=4&size=80)](https://github.com/PitayaK)

### PitayaK commented on Mar 24, 2026

[![Image 5: @PitayaK](https://avatars.githubusercontent.com/u/66871823?v=4&size=48)](https://github.com/PitayaK)

[PitayaK](https://github.com/PitayaK)

[on Mar 24, 2026](https://github.com/openclaw/openclaw/issues/53442#issuecomment-4116163861)

Author

More actions

Opened PR [#53454](https://github.com/openclaw/openclaw/pull/53454) implementing TASTE.md as a workspace bootstrap file. Would love feedback from maintainers on the spec and approach! 🙏

[![Image 6: @PitayaK](https://avatars.githubusercontent.com/u/66871823?s=64&v=4)PitayaK](https://github.com/PitayaK)

reopened this [on Mar 24, 2026](https://github.com/openclaw/openclaw/issues/53442#event-23842081439)

[Sign up for free](https://github.com/signup?return_to=https://github.com/openclaw/openclaw/issues/53442)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openclaw/openclaw/issues/53442)

## Metadata

## Metadata

### Assignees

No one assigned

### Labels

No labels

No labels

### Type

No type

### Fields

[Give feedback](https://github.com/orgs/community/discussions/189141)

No fields configured for issues without a type.

### Projects

No projects

### Milestone

No milestone

### Relationships

None yet

### Development

Code with agent mode

Select code repository

No branches or pull requests

### Participants

[![Image 7: @PitayaK](https://avatars.githubusercontent.com/u/66871823?s=64&v=4)](https://github.com/PitayaK)

## Issue actions

## Footer

[](https://github.com/) © 2026 GitHub,Inc. 

### Footer navigation

*   [Terms](https://docs.github.com/site-policy/github-terms/github-terms-of-service)
*   [Privacy](https://docs.github.com/site-policy/privacy-policies/github-privacy-statement)
*   [Security](https://github.com/security)
*   [Status](https://www.githubstatus.com/)
*   [Community](https://github.community/)
*   [Docs](https://docs.github.com/)
*   [Contact](https://support.github.com/?tags=dotcom-footer)
*    Manage cookies 
*    Do not share my personal information 

 You can’t perform that action at this time.
