# Atelier UI（三个 UI 设计技能：杂志排版风、Apple HIG 原生风、克制的 iOS 玻璃材质）

**Tags:** ui-design, ios, apple-hig, glassmorphism, editorial, taste, skill-pack
**Source:** [@NkaNkOMG](https://x.com/NkaNkOMG/status/2132817373904408743) · 2026-12-15 20:37（Asia/Shanghai）
**Engagement:** 第三方安装体验帖 2 赞 / 2 收藏。仓库 [heyman333/atelier-ui](https://github.com/heyman333/atelier-ui)；许可证和 Star 数本轮未确认（GitHub API 限流）。

## When to use
agent 做出的界面「一眼 AI 味」，想给它指定一种明确的设计语言，尤其是 iOS 应用。

## What it does
- `editorial-designer`：时尚杂志风，大胆排版、深浅对比、单一强调色、卡片化布局、大量留白
- `apple-ui-designer`：按 iOS Human Interface Guidelines 做，像 Apple 自家应用一样原生、安静
- `ios-glass-ui-designer`：用 iOS 材质系统做半透明、模糊和层次，玻璃效果只用来表达层级和焦点，不做装饰
- README 附设计样例和拆解。

## Recipe / links
- Claude Code：`claude plugin marketplace add heyman333/atelier-ui` → `claude plugin install heyman333@atelier-ui`
- Codex：把 `skills/<skill-name>/` 拷进项目并在 AGENTS.md 里登记，或放进 `~/.codex/skills/`，用 `$apple-ui-designer` 调用

## Why it made the cut
满足 ①②④：风格指引具体，适用场景清楚，有第三方实装反馈。适合 StampCam 这类 iOS 应用的界面打磨。
