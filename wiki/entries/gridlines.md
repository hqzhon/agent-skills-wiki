# gridlines（界面对齐检查：沿界面画参考线，找出没对齐的元素并修 padding）

**Tags:** design, ui, alignment, layout, audit, skill
**Source:** [@unpaidalpha](https://x.com/unpaidalpha/status/2133502927348085091) · 2026-12-17 18:01（Asia/Shanghai）（串推 5/7）
**Engagement:** 串推互动很少。仓库 [pritamux/gridlines](https://github.com/pritamux/gridlines)，288★，MIT。

## When to use
界面「看着别扭」但说不出原因时，做一轮对齐检查：侧栏、工具栏、面板、菜单、表格的边缘是否落在同一条线上。

## What it does
- 沿界面画竖直参考线，找出每个偏离参考线的元素，并修正 padding
- `probe.js` 在页面里测量文字、图标和控件的实际边缘，画出参考线并列出偏差
- `audit.mjs` 用无头 Chromium 跑 probe，保存带参考线的 2x 截图和 JSON 报告（需 Playwright）

## Recipe / links
- 安装：`npx skills add pritamux/gridlines`，或把 `skills/gridlines/` 复制到技能目录

## Why it made the cut
满足 ①②③④：有 SKILL.md 和测量脚本，场景明确，仓库 288★、MIT。
