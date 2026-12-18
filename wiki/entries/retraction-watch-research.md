# Retraction Watch Research Skill（基于真实撤稿数据库的学术参考文献批量审计技能与 MCP）

**Tags:** research, academic, citations, fact-check, mcp, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2133732730269827310) · 2026-12-18 09:15（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [ToruOkadaOi/retraction_api](https://github.com/ToruOkadaOi/retraction_api)（MIT）。

## When to use
投稿前、写综述或审稿时，需要把论文里的 DOI / PubMed ID 批量对照真实 Retraction Watch 数据库，排查撤稿、更正、关注声明与撤稿撤销记录，防止引用已撤稿文献。

## What it does
- 提供 `skills/retraction-watch-research/SKILL.md`，规范 Agent 的文献批量筛查、公告类型解读、来源归因与歧义匹配处理流程
- 强制基于真实数据库返回结果输出审计报告，查询失败或未匹配条目必须标为待复核，禁止靠模型记忆推测
- 配套 FastAPI + SQLite 实现的 REST API 与托管 MCP Server（`https://retraction-watch-mcp.onrender.com/mcp`）

## Recipe / links
- 仓库：https://github.com/ToruOkadaOi/retraction_api
- Skill 路径：`skills/retraction-watch-research/SKILL.md`
- 托管 MCP：`https://retraction-watch-mcp.onrender.com/mcp`

## Why it made the cut
满足 ①②③：垂直学术合规场景明确、自带 `SKILL.md` 与可验证的开源 MCP/API 后端。
