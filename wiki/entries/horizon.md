# Horizon（自托管 AI 新闻雷达技能）

**Tags:** news, digest, self-hosted, chinese, skill
**Source:** [@wind2drain](https://x.com/wind2drain/status/2128199473298022558) · 2026-12-03 02:47（Asia/Shanghai）
**Engagement:** 本窗介绍帖 0 赞；仓库 [Thysrael/Horizon](https://github.com/Thysrael/Horizon) 现 15,605★，MIT。2026-02-20 建仓，2026-12-02 仍有推送。

## When to use
要自托管一套新闻雷达：聚合 X / Telegram / Reddit / GitHub / Hacker News / RSS 等来源，用 AI 评分去重并生成中英双语简报，再经 Pages / 邮件 / Webhook 推送，并且希望编码 agent 来安装、配源、跑日报、改 profile 或写爬虫时用。

## What it does
Horizon 本身是新闻雷达应用；仓库同时提供可加载的 `horizon` Agent Skill（[`skills/horizon/SKILL.md`](https://github.com/Thysrael/Horizon/blob/main/skills/horizon/SKILL.md)）。技能说明覆盖首次安装、选源与 onboarding、生成/阅读日报、调处理 profile 与篇幅、配置投递和定时、排障，以及向仓库贡献 scraper/extractor。需要 shell、Horizon 检出和 Python 3.11.5+；Horizon MCP 可选。

## Recipe / links
- Repo: https://github.com/Thysrael/Horizon（15,605★，MIT）
- 技能文档：https://github.com/Thysrael/Horizon/blob/main/docs/agent-skill.md
- 安装：
  ```bash
  npx skills add Thysrael/Horizon --skill horizon -g
  ```
  也提供 [Skill ZIP](https://thysrael.github.io/Horizon/downloads/horizon-skill.zip)。

## Why it made the cut
高星 MIT 仓，技能文件很长、场景清楚，安装命令写在 README。本窗介绍帖几乎无互动，按高星漏收补上。这是应用附带的可加载技能，不是只把产品名写成 skill。
