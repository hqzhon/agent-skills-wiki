# Squaremetry Agent Skills（3 个官方 MIT 户型图技能：.sqm v1 读写、住宅面积规范校验与 22 工具 MCP）

**Tags:** official, cad, architecture, floorplan, real-estate, mcp, skill-pack
**Source:** [@squaremetry](https://x.com/squaremetry/status/2133721652311601291) · 2026-12-18 08:30（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Squaremetry/squaremetry-skills](https://github.com/Squaremetry/squaremetry-skills)（MIT）。

## When to use
需要让 Claude Code、Cursor、Codex 等编码 Agent 编写或校验开放 `.sqm` v1 住宅户型图文件、按住宅面积测量标准检查合规性，或对接 Squaremetry 22 个工具的 MCP Server 与 Public API v1 时。

## What it does
- 提供 3 个遵循 Agent Skills 标准的官方技能：`squaremetry-floorplan`（户型图编绘与 `.sqm` v1）、`squaremetry-norms`（住宅面积测量规范检查）、`squaremetry-api`（MCP 与 Public API v1 接入）
- 无需本地桌面 CAD 软件，附带本地校验脚本及 Cursor / VS Code 的 MCP 配置模板

## Recipe / links
- 仓库：https://github.com/Squaremetry/squaremetry-skills
- 一键安装：`npx skills add Squaremetry/squaremetry-skills`（也可通过 `--skill squaremetry-floorplan` 等按需单装）

## Why it made the cut
满足 ①②③：厂商官方 MIT 开源、标准 `npx skills add` 支持、垂直建筑/户型数据建模领域少见的规范技能包。
