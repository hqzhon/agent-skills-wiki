# tldr-strip（把文章与长帖一键转为 4:5 色块视觉 TL;DR 轮播图的 Agent Skill + CLI）

**Tags:** design, carousel, social-media, visual-summary, png, cli, mit, skill
**Source:** [@little_midas](https://x.com/little_midas/status/2136092115763696028) · 2026-12-24 21:30（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [yudawdev/tldr-strip](https://github.com/yudawdev/tldr-strip)（MIT）。

## When to use
想把长文章、X 长帖或工程笔记快速提炼成高对比度 4:5 色块视觉轮播卡片（`2160×2700` 矢量渲染 PNG），发到 X、小红书、LinkedIn 或 Instagram 时使用。

## What it does
- **三种零门槛用法**：支持浏览器免登录 Live Web Studio（复制提示词→粘贴 JSON→切主题与吉祥物→导出 PNG）、标准 `SKILL.md` Agent Skill，以及零安装 CLI。
- **高分辨率结构化排版**：自动把内容拆成封面页（Slide 1）与分组要点卡片（Cards 1–3 / 4–6），输出清晰锐利的 `2160×2700` PNG。

## Recipe / links
- Repo: https://github.com/yudawdev/tldr-strip
- Live Studio: https://yudawdev.github.io/tldr-strip/
- Install: `npx skills add yudawdev/tldr-strip`

## Why it made the cut
同时提供在线免登录演示、`npx skills add` 一键安装与 MIT 开源代码，把内容二次视觉化做成了极轻量的可复用工作流。
