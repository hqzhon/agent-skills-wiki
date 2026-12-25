# TypeUI DESIGN.md Extractor（把任意网站设计规范一键抽取为 DESIGN.md / SKILL.md 的 Chrome 扩展）

**Tags:** design, design-system, chrome-extension, design-md, ui, frontend, claude-code, codex, stitch, mit, skill
**Source:** [@lzwAR82](https://x.com/lzwAR82/status/2136466775390982333) · 2026-12-25 22:19（Asia/Shanghai）
**Engagement:** 仓库 [bergside/design-md-chrome](https://github.com/bergside/design-md-chrome)（3.3k★，MIT）。

## When to use
用 Claude Code、Codex 或 Google Stitch 做前端页面时，想避免 AI 自由发挥出廉价模板感，直接把标杆网站的配色、字体、间距层级抽成结构化 `DESIGN.md` 或 `SKILL.md` 喂给 Agent 时使用。

## What it does
- **一键抓取页面设计系统**：在 Chrome 中打开任意目标网页，自动抽取视觉样式与排版信息。
- **导出标准 `DESIGN.md` / `SKILL.md`**：基于开源 TypeUI `DESIGN.md` 格式输出清晰的设计规范蓝图，可直接放进项目或技能目录约束前端 Agent 产出。
- **轻量本地加载**：无需后端服务，通过 Chrome 开发者模式 `Load unpacked` 即可本地加载使用。

## Recipe / links
- Repo: https://github.com/bergside/design-md-chrome
- Format spec: https://www.typeui.sh/design-md
- Install: 克隆仓库后在 `chrome://extensions` 开启开发者模式 → `Load unpacked` 加载扩展目录

## Why it made the cut
3.3k★ MIT 开源工具，直接打通「参考真实优秀网站 → 生成可复用 `SKILL.md` 设计蓝图」的关键一环，解决 AI 前端排版失控痛点。
