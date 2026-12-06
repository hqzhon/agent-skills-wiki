# uikits-md（84 套给编码 agent 的 UI 技能包）

**Tags:** design, ui, frontend, accessibility, skill-pack
**Source:** [@huishu96225748](https://x.com/huishu96225748/status/2129379124821254169) · 2026-12-06 08:55（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞；仓库 [vietlinhh02/uikits-md-kits](https://github.com/vietlinhh02/uikits-md-kits) 4★，MIT。2026-12-03 建仓，当前 v2.2.0。

## When to use
让编码 agent 做落地页、SaaS 工作台、仪表盘或交互组件，却不想再得到一套千篇一律的渐变卡片时用。每套包用 `SKILL.md` + `DESIGN.md` 把色板、动效和布局写成可执行的设计合同。

## What it does
开源 UI Skill Pack 注册表：84 套界面包，含设计系统、运动规格、多窗格应用模式、W3C 设计令牌和 React + Tailwind 模板，并带 anti-vibecode 检查（`lint.json` / `uikits-md check`）。作者给出 5 项无头 Chromium 对照：静态工艺分从 30.4 升到 100，WCAG AA 对比度错误 71→0，手机溢出 5/5→0/5。也可经 npm 上的 `uikits-md-mcp` 把全部包接到 MCP。预览站：[uikits.tech](https://uikits.tech)。

## Recipe / links
- Repo: https://github.com/vietlinhh02/uikits-md-kits（MIT，4★）
- 预览：https://uikits.tech
- 安装某一套（例如 canopy）到受支持的 agent：
  ```bash
  npx uikits-md@latest add canopy --platform all
  npx uikits-md@latest list
  npx uikits-md@latest recommend "developer analytics dashboard"
  npx uikits-md@latest check canopy --dir .
  ```
- MCP：`npx -y uikits-md-mcp`
- 示例请求：「Add the canopy UI skill pack for all agents, then implement this dashboard following DESIGN.md and run uikits-md check.」

## Why it made the cut
包结构具体，有安装 CLI、MCP、预览和可复现的对照数字。仓库星标很少、建仓仅数日，按可验证配方收录，后续需观察维护与评测是否可独立复核。
