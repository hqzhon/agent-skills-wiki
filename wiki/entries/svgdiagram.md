# svgdiagram（1,073 套出版级 SVG 图表模板的本地确定性渲染 Skill / CLI / MCP）

**Tags:** diagram, svg, architecture, flowchart, infographic, mcp, cli, json, local-first, agpl-3.0, skill
**Source:** [@Rick6563](https://x.com/Rick6563/status/2136362359358714076) · 2026-12-25 15:24（Asia/Shanghai）
**Engagement:** ❤️2 · 🔖1。仓库 [tonyzedginidze/svgdiagram](https://github.com/tonyzedginidze/svgdiagram)（324★，AGPL-3.0，生成的 SVG 产出物无使用限制）。

## When to use
让 Coding Agent 为 README、技术文档或幻灯片生成系统架构图、流程图、时间线、路线图、对比矩阵、组织架构、思维导图、漏斗或信息图，且不希望手写 SVG 文字重叠或 Mermaid 观感粗糙时使用。

## What it does
- **职责拆分（Agent 填 JSON + 本地引擎算排版）**：Agent 负责读代码、选模板、填结构化 JSON，文字宽度计算与布局全部交由本地确定性引擎完成，彻底消除文字重叠与溢出。
- **1,073 套出版级模板**：覆盖架构/系统图、分层图、流程、时间线、路线图、SWOT、漏斗、金字塔、维恩图、KPI 卡片与信息图等 27 大类。
- **全本地零外部依赖**：基于 Node 20.6+ / Bun 运行，安装后零网络请求、零浏览器、零 API key；同时提供本地 CLI、stdio MCP Server、`SKILL.md` 与 JS SDK，支持多语言文档（含简体中文）。

## Recipe / links
- Repo: https://github.com/tonyzedginidze/svgdiagram
- SKILL.md: https://github.com/tonyzedginidze/svgdiagram/blob/main/SKILL.md
- 中文文档: https://github.com/tonyzedginidze/svgdiagram/blob/main/docs/zh-Hans.md

## Why it made the cut
324★，用「结构化 JSON + 本地确定性排版引擎」直击 AI 手写 SVG 错位与 Mermaid 颜值受限两大顽疾，且同时打包为标准 `SKILL.md` 与 stdio MCP，生成的 SVG 无版权限制。
