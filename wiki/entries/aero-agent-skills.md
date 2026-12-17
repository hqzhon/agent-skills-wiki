# Aero Agent Skills（航空航天工程知识层：3,200 个标准映射技能，覆盖 ECSS / DO-178C / NASA）

**Tags:** aerospace, engineering, standards, do-178c, nasa, ecss, mcp, skill-pack
**Source:** [@VoltableCom](https://x.com/VoltableCom/status/2133641919779545230) · 2026-12-18 03:14（Asia/Shanghai）
**Engagement:** 源帖刚发布。仓库 [ashfordeOU/aero-agent-skills](https://github.com/ashfordeOU/aero-agent-skills)，Apache-2.0。

## When to use
让编码或工程 agent 处理航空航天设计与认证流程（轨道摄动、航电 DO-178C、ECSS / NASA 标准映射等），需要按规范流程而非仅凭缩写发挥时。

## What it does
- 收录 3,200 个经验证的航空航天技能，按 12 个工程大类拆成 86 个可安装包，映射 30 项标准（ECSS、DO-178C、NASA 等）
- 支持 `agentskills.io` 开放格式（`SKILL.md`），同时提供零依赖 npm CLI、MCP server（`search_skills` / `get_skill` / `list_skills`）、Claude Code 插件与 JetBrains IDE 插件
- 12 个大类路由常驻（仅数百 token），按需拉取具体叶子技能

## Recipe / links
- 仓库：https://github.com/ashfordeOU/aero-agent-skills
- 安装全部：`npx skills add ashfordeOU/aero-agent-skills`
- 单技能试用：`npx skills use ashfordeOU/aero-agent-skills --skill avionics/do178c/planning | claude`
- Claude Code 插件：`claude plugin marketplace add ashfordeOU/aero-agent-skills`

## Why it made the cut
满足 ①②③：技能目录与多端安装方式完整，使用场景清晰，Apache-2.0 公开仓库可验证。
