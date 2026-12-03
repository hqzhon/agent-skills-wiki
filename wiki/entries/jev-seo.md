# jev-seo（按页现场 SEO 审计）

**Tags:** seo, audit, cli, skill
**Source:** [@KROEHSv](https://x.com/KROEHSv/status/2128204105013252600) · 2026-12-03 03:06（Asia/Shanghai）
**Engagement:** 介绍帖 4 赞 / 3 收藏；仓库 [AgriciDaniel/jev-seo](https://github.com/AgriciDaniel/jev-seo) 现 1,082★，MIT。2026-09-22 建仓，推送也停在当天；有 CI。

## When to use
给任意网站首页 URL 做一次现场 SEO 审计：爬站点、对照 Google Search Central 相关规则、看 Core Web Vitals，并要 PDF / XLSX / Markdown 报告时用。可在 Claude Code 里跑 `/jev-seo https://example.com`，也可走命令行。标准模式不必买 SEO 数据订阅。

## What it does
现场爬取（robots、sitemap、重定向、死链、canonical、结构化数据、JS 渲染页等），用 Jev 对页面类型、搜索意图、帮助性、标题/meta 匹配等做判断，再输出带优先级、证据和官方来源的改法。同一份 `audit.json` 可出 PDF、XLSX 和 Markdown。仓库提供示例报告和 [`SKILL.md`](https://github.com/AgriciDaniel/jev-seo/blob/main/SKILL.md) 工作流。README 写明分数只用来排工作，不预测排名或流量。

## Recipe / links
- Repo: https://github.com/AgriciDaniel/jev-seo（1,082★，MIT）
- 技能工作流：https://github.com/AgriciDaniel/jev-seo/blob/main/SKILL.md
- 在 Claude Code 中把仓库链到技能目录，例如：
  ```bash
  ln -s "$PWD" ~/.claude/skills/jev-seo
  ```
  然后跑 `/jev-seo https://example.com`。

## Why it made the cut
高星 MIT，既是 CLI 也是可加载技能，报告格式和示例都公开。介绍帖互动一般；仓在 2026-09-22 之后未见推送，用前要核对本机环境与依赖是否仍可用。
