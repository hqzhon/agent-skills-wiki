# unprompted（反 AI 味网页设计引擎）

**Tags:** design, anti-slop, frontend, wcag, skill-pack
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128089528543928830) · 2026-12-02 19:30（Asia/Shanghai）
**Engagement:** 出现在技能盘点中（该帖 0 赞 / 3 收藏）· [mocasus/unprompted](https://github.com/mocasus/unprompted) · MIT · 516★ · 有 CI；2026-11-29 建仓，当天仍有推送

## When to use
要让编码 agent 做网页，但想避开紫粉渐变、发光圆球和千篇一律卡片，并在交付前用规则和对比度检查把关的时候。它偏向「艺术指导 + 机械检查」，不是通用文案去 AI 腔（见 [Humanizer](humanizer.md)、[unslop-anything](unslop-anything.md)）。

## What it does
三层工具：40 条反套路规则（7 个递进技能，覆盖 UI、文案、无障碍、移动端、图表和源码，交付前过 `UNPROMPTED DELIVERY GATE`）；视觉方向（自带或提取 `DESIGN.md`，或在 `atelier` / `ledger` / `press` / `instrument` / `nordic` / `brutalist` 六种 WCAG 原型里选，导出 CSS / Tailwind v4 `@theme` / shadcn 变量）；以及零依赖的确定性门禁（25 条 `slop-audit`、自动修复、WCAG 2.2 对比度求解、pre-commit、GitHub Action 和 5 工具 Stdio MCP）。有在线 Studio 可预览。

## Recipe / links
- 仓库：https://github.com/mocasus/unprompted （MIT，516★）
- 推荐安装：`npx github:mocasus/unprompted` 或 `npx skills add mocasus/unprompted`（可检测约 19 种 agent 环境）
- 在线演示：https://mocasus.github.io/unprompted/ · 指南：[GUIDE.md](https://github.com/mocasus/unprompted/blob/main/GUIDE.md)

## Why it made the cut
技能、检查器和导出器都在仓库里，MIT、有 CI，和已收录的文案/UI 检测器分工清楚。本窗来自盘点帖，但三天内到 516★，材料可复核。
