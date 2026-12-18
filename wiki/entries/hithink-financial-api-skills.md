# 同花顺 Financial-API Agent Skills（官方 A 股金融数据 REST / MCP / CLI 技能包）

**Tags:** official, finance, a-share, china, mcp, cli, zh, skill-pack
**Source:** [@SpadeGao](https://x.com/SpadeGao/status/2133802395415232945) · 2026-12-18 13:51（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Hithink-Tech-Org/Financial-API](https://github.com/Hithink-Tech-Org/Financial-API)（MIT）。

## When to use
给 Claude Code、Cursor 等 Agent 或量化研究脚本接入 A 股官方金融数据（涨跌停池、炸板池、连板天梯、龙虎榜、集合竞价、日 K 批量导出、财报查询），替代不稳定爬虫。

## What it does
- 仓库 `skills/` 目录提供两套独立 Agent Skill 及 `references/` 接口文档：HTTP REST 接入用 `hithink-finance/SKILL.md`，已接 MCP 时用 `hithink-finance-mcp/SKILL.md`；CLI 路径也随 CLI 分发对应 Skill
- 配套提供 REST API、MCP Server、CLI、Python SDK 与 DeepSeek Harness 插件（`@hithink-tech/dsh-finance`）
- 边界明确：公开接口主打日线与特色复盘数据，分钟 K / Tick / Level-2 与港美股行情不在公开接口内，调用需同花顺账号/API Key

## Recipe / links
- 仓库：https://github.com/Hithink-Tech-Org/Financial-API
- REST Skill：`skills/hithink-finance/SKILL.md`
- MCP Skill：`skills/hithink-finance-mcp/SKILL.md`

## Why it made the cut
满足 ①②③：厂商官方开源、双路径 `SKILL.md` + `references/` 结构规范，解决 A 股数据接入刚需。
