# pubmed-search-skill（PubMed 生物医学文献检索 Agent Skill）

**Tags:** science, biomedical, pubmed, literature, research, claude-code, antigravity, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135540903875887121) · 2026-12-23 09:00（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖3。仓库 [YusukeKimata-Moo/pubmed-search-skill](https://github.com/YusukeKimata-Moo/pubmed-search-skill)。

## When to use
在 Claude Code、Codex 或 Antigravity 中开展生物医学、分子生物学文献调研，需要稳定调用官方 NCBI E-utilities 接口精准检索 PubMed 文献而非依赖网页抓取时加载。

## What it does
- **官方接口检索**：通过配套 Python 脚本直接对接 PubMed / NCBI E-utilities API，执行关键词检索与文献元数据拉取。
- **开箱即用技能结构**：包含 `README.md`、`SKILL.md` 与可执行脚本，遵循主流编码 Agent 的 Skill 目录规范。

## Recipe / links
- Repo: https://github.com/YusukeKimata-Moo/pubmed-search-skill
- 安装方式：克隆仓库并将 Skill 目录放入对应 Agent 的 skills 目录（如 `.claude/skills/` 或 `.codex/skills/`），检查 Python 依赖后即可触发 PubMed 检索。

## Why it made the cut
轻量、聚焦且有真实脚本支撑的学术垂类 Skill，让科研编码 Agent 直接具备规范化的 PubMed 文献检索能力。
