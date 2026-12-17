# no-slop-ui（前端设计与 UI 审查：找出 AI 生成界面里的通用套路）

**Tags:** ui, frontend, design-review, dashboards, forms, tables, anti-slop, design-system, skill
**Source:** [@wtf_heroes](https://x.com/wtf_heroes/status/2132444180995817602) · 2026-12-14 19:54（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞。仓库 [LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui) 191★，MIT，技能版本 0.8.3。

## When to use
让 Codex、Claude Code、OpenClaw 或 Cursor 设计、实现或审查仪表盘、表单、表格等操作型界面，或用户明确要求 UI 设计 / 视觉打磨时用。后端任务、文案、基础设施不触发。

## What it does
- 先找相邻页面、产品 token、组件和真实数据，复用现有设计系统，再决定布局。
- 用 `references/banned-patterns.md` 检查常见 AI 套路，另有配色与技术栈参考。
- 检查响应式布局、信息层级可读性和缺失状态（如空状态）。
- 明确不覆盖产品需求、无障碍、安全、本地化和数据正确性；冲突时保留需求并说明取舍。

## Recipe / links
- Codex / Claude Code 等：`npx skills add LeoStehlik/no-slop-ui`（需 Node.js 22.20+）
- OpenClaw：`openclaw skills install @leostehlik/no-slop-ui`
- 前后对比演示：[no-slop-ui.dev](https://no-slop-ui.dev/compare/)
- Skill：[SKILL.md](https://github.com/LeoStehlik/no-slop-ui/blob/main/SKILL.md)

## Why it made the cut
有完整 SKILL.md 和参考文档、触发边界写得清楚，有交互式前后对比演示可验证。与已收录的 unslop-ui 是不同仓库。
