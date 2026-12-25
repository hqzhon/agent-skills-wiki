# no-slop-design（先调研定 Token、防自我重复并诚实自评分的反 AI 味设计 Skill）

**Tags:** design, ui, ux, frontend, design-tokens, anti-slop, claude-code, cursor, mit, skill
**Source:** [@RealMarvelX](https://x.com/RealMarvelX/status/2136337603599200563) · 2026-12-25 13:45（Asia/Shanghai）
**Engagement:** ❤️2 🔖1。仓库 [agshinrajabov/no-slop-design](https://github.com/agshinrajabov/no-slop-design)（MIT）。

## When to use
用 Claude Code / Codex / Cursor / Copilot / OpenClaw 生成前端页面时，想避免套路化间距、千篇一律布局与僵硬动效（AI slop），强制先调研、定设计 Token 再写代码时使用。

## What it does
- **先调研再动笔**：先收集真实参考建立设计方向与独立 Design Tokens，并尊重目标平台规范而非盲套模板。
- **防自我重复检查**：把当前方案与近期生成的页面做对比审计，防止 Agent 反复吐出雷同视觉套路。
- **交付前诚实自评分**：按既定维度自评并迭代后再交付，支持 Claude Code skill/plugin 以及任意 `SKILL.md` 兼容 Agent（已迭代至 v1.24.0 并配 CI 检查）。

## Recipe / links
- Repo: https://github.com/agshinrajabov/no-slop-design
- Install: 见仓库 README（支持 Claude Code skill/plugin 及 agentskills.io `SKILL.md` 标准）

## Why it made the cut
设计过程约束完整（调研→Token→跨页反重复→交付前自评分），持续维护迭代到 v1.24.0 且带 CI 校验与未修图效果对比。
