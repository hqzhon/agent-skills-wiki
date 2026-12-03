# GSAP Skills（官方）

**Tags:** official, gsap, animation, frontend, skill-pack
**Source:** [@EdgeFillAI](https://x.com/EdgeFillAI/status/2128185033982615672) · 2026-12-03 01:50（Asia/Shanghai）
**Engagement:** 来自盘点帖 32 赞 / 24 收藏；仓库 [greensock/gsap-skills](https://github.com/greensock/gsap-skills) 现 19,448★，MIT。2026-03-04 建仓，README 写明面向 Claude / Cursor / Copilot 等 40+ agent。

## When to use
要用 GSAP 写时间线、ScrollTrigger、插件或 React/Vue/Svelte 里的动画，又不想让 agent 按过时的 Club 插件/付费许可记忆来写时用。GSAP 在 Webflow 收购后全部插件（含 SplitText、MorphSVG）已免费，安装走公开 `gsap` npm 包即可。

## What it does
官方 8 个按需加载技能，教正确的 GSAP 用法、常见模式和性能注意：

- `gsap-core`、`gsap-timeline`、`gsap-scrolltrigger`、`gsap-plugins`
- `gsap-utils`、`gsap-react`、`gsap-frameworks`、`gsap-performance`

`gsap-plugins` 覆盖 ScrollTo、ScrollSmoother、Flip、Draggable、Inertia、SplitText、SVG/物理插件、CustomEase 等。仓内有 `llms.txt` 技能索引。

## Recipe / links
- Repo: https://github.com/greensock/gsap-skills（19,448★，MIT）
- 安装：
  ```bash
  npx skills add https://github.com/greensock/gsap-skills
  ```
  Claude Code 也可用 `/plugin marketplace add greensock/gsap-skills`。

## Why it made the cut
GreenSock 官方包，8 个 `SKILL.md` 可复核，星数高、MIT。本窗由盘点帖带出，属于此前漏收的官方技能包，不是第三方教程转载。
