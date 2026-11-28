# AI Visibility Audit（本地服务商在 AI 回答里好不好找）

**Tags:** aeo, geo, seo, local-business, audit, skill
**Source:** [@JordanVossAI](https://x.com/JordanVossAI/status/2126818135185465745) · 2026-11-29 07:18（Asia/Shanghai）；技能作者为 Max Braglia（[jmedia65](https://github.com/jmedia65/ai-visibility-audit)）
**Engagement:** 本窗第三方介绍帖 1 赞；介绍者写明自己只跑过爬虫脚本、尚未做完整审计。仓库 [jmedia65/ai-visibility-audit](https://github.com/jmedia65/ai-visibility-audit) 现 1★，MIT，2026-11-27 建仓。社区信号弱，按可验证配方收录。

## When to use
本地或区域服务商（水电、牙科、律所、中介等）想知道 **ChatGPT / Claude / Perplexity / Gemini / Google AI Overviews 会不会推荐自己**，并拿到按影响和成本排序的五条下一步时用。适合店主或站点维护者做月度检查。技术向的站点 SEO / GEO 审计见 [SEO Prompt Master](seo-prompt-master.md) / [SEO Skills](seo-skills.md)，不是同一件事。

## What it does
根目录 `SKILL.md` 把交付定为「能执行的修复清单」，分数只是复测趋势。流程包括：13 种 AI / 搜索爬虫能否真正访问（含静默拦截的防火墙）、站点是否说清谁在哪做什么、服务页和评价、Google 商家资料与网站是否一致、复制内容，以及一轮 AI 回答近似测试。附带的 `scripts/check_ai_access.py` 只需 Python 3.9+ 标准库。技能写明：人工确认每条发现后才能改防火墙或资料。介绍帖也提醒：AI 回答测试是近似，不是 ChatGPT 的真实线上结果。

## Recipe / links
- Repo: https://github.com/jmedia65/ai-visibility-audit（1★，MIT）
- 安装（Claude Code 插件）：
  ```bash
  claude plugin marketplace add jmedia65/ai-visibility-audit
  claude plugin install ai-visibility-audit@ai-visibility-audit
  ```
  根目录就是技能，也可把仓库拷进 skills 目录或尝试 `npx skills add jmedia65/ai-visibility-audit`。需要网络；有网页搜索时才能做回答近似和抄袭检查。
- 技能正文：[SKILL.md](https://github.com/jmedia65/ai-visibility-audit/blob/main/SKILL.md)
- 爬虫预检：`python3 scripts/check_ai_access.py <https://your-site.example>`

## Why it made the cut
场景具体，步骤和脚本都能打开核对，而且把「先人工确认再改线上」写成护栏。仓很新、介绍者未做完整实测，条目里保留了这些限制。
