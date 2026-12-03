# world-taste（给 3D 世界加艺术指导）

**Tags:** 3d, threejs, art-direction, webgl, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2128356192431005933) · 2026-12-03
**Engagement:** 介绍帖互动很低（0 赞）；仓库 [StarKnightt/world-taste](https://github.com/StarKnightt/world-taste) 现 204★，MIT。2026-12-02 仍有推送。

## When to use
用 coding agent 搭 three.js / React Three Fiber / WebGPU 场景、可走的环境、立体模型或电影式浏览，却总得到平光、塑料水和悬浮机位时用。不要用它做 2D 界面、图表或平面插画。

## What it does
可加载的艺术指导技能：先选定世界和那一个会记住的镜头，再从约 20 套艺术方向里选出阳光角度、色温、雾、曝光和调色，并为每台计划中的相机从 Wikimedia Commons 拉取 2–3 张自由版权参考图（带署名）。然后按系统搭建地形、天空与光、水、草、树、道具、角色和声音；每一步在真实浏览器里从固定机位截图检查。演示页用 Vite + SingleFile 打成一份 HTML，方向键 1–5 切五个机位，C 键导播，拖拽转视角。

## Recipe / links
- Repo: https://github.com/StarKnightt/world-taste（204★，MIT）
- 技能：https://github.com/StarKnightt/world-taste/blob/main/skills/world-taste/SKILL.md
- 安装：`npx skills add StarKnightt/world-taste`
- 浏览器检查需要项目里的 Playwright / Chromium（或已安装的 Chrome）：`pnpm add -D playwright && pnpm exec playwright install chromium`，然后 `pnpm dev`。

## Why it made the cut
根目录可安装技能路径清楚，使用场景和「先定艺术方向再搭建、再用真浏览器验收」的步骤都写在 SKILL.md 里，204★、MIT，正好补上 agent 做 3D 时最常见的「没审美」问题。本窗为介绍帖，互动很低，按仓库信号收录。
