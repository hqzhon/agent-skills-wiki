# Roots & Fruit Skills（营销 GEO/SEO 与产品发布 Changelog 工作流 Skill 套件）

**Tags:** seo, geo, content-strategy, changelog, release-notes, wordpress, cursor, mit, skill-pack, skill
**Source:** [@Within_WP](https://x.com/Within_WP/status/2136054281832935757) · 2026-12-24 19:00（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [Roots-and-Fruit/skills](https://github.com/Roots-and-Fruit/skills)（MIT）。

## When to use
需要把营销 SEO / AI 搜索（GEO）调研和产品发版 Changelog 维护标准化为可复用 Agent 工作流时使用，尤其适合结合 DataForSEO / Ahrefs MCP 或 CSV 导出做内容分析，以及维护遵循 Keep a Changelog 2.0.0（含 WordPress `readme.txt` 同步）的发版记录。

## What it does
- **Product Development（`product-dev/`）**：
  - `keep-a-changelog`：以 `CHANGELOG.md` 为单一事实源，在开发期持续维护 `Unreleased`，发版时整理版本号与 GitHub Release Notes；若检测到 WordPress `readme.txt`，自带脚本可自动切片同步已发布版本到其 Changelog 区块。
- **Marketing（`marketing/`）**：
  - `fan-out-coverage-analysis`：拆解核心搜索词衍生出的子问题（PAA、相关搜索、Labs 扩展）并核查站点覆盖度。
  - `information-gain-evaluator`：对比 SERP 评估页面的信息增量与引用匹配度。
  - `site-content-catalog` 等：系统盘点站点内容资产。
- **Utilities（`utilities/`）**：内置编写与打包规范化 Skill 的元技能。

## Recipe / links
- Repo: https://github.com/Roots-and-Fruit/skills
- Keep-a-Changelog SKILL.md: https://github.com/Roots-and-Fruit/skills/blob/master/product-dev/skills/keep-a-changelog/SKILL.md

## Why it made the cut
每个 Skill 都是带参考文档、示例和可选脚本的完整工作流包（而非单句提示词），同时覆盖了 GEO/SEO 数据分析和发版 Changelog 自动化两类高频刚需场景。
