# nb3-pixel-scene-craft（3D 正交灰模 / 2D 布局转 2:1 等距像素游戏场景与局部修补技能）

**Tags:** gamedev, pixel-art, isometric, 3d, art, design, skill
**Source:** [@dextune](https://x.com/dextune/status/2133744064155779575) · 2026-12-18 10:00（Asia/Shanghai）
**Engagement:** ❤️58 🔁7 🔖48。仓库 [cayden970207/nb3-pixel-scene-craft](https://github.com/cayden970207/nb3-pixel-scene-craft)（MIT）。

## When to use
做 2:1 等距视角像素 RPG / 策略游戏地图时，把 3D 正交灰模或 2D 布局图稳定转成可拼接、可局部打补丁的像素场景，避免整图重绘导致像素偏移、色温漂移或接缝穿帮。

## What it does
- 属于 Pixel Barista 像素游戏工艺套件，`SKILL.md` 封装 V6.2 三模式运行手册与护栏
- 绘制前先审计结构、碰撞与可行走导航；每次构建或局部改动后全图扫描接缝、色漂、缺失物件与残影
- 支持从 `640×360` 九宫格小图验证起步，再扩展至多街区大地图，并可只修补单个道具而不动母版对齐

## Recipe / links
- 仓库：https://github.com/cayden970207/nb3-pixel-scene-craft
- 安装：`npx skills add cayden970207/nb3-pixel-scene-craft`（支持 Claude Code / Cursor / Codex / Antigravity）

## Why it made the cut
满足 ①②③④：高社区互动（❤️58 🔖48）、极具体的游戏美术工程护栏与验收流程、标准 `npx skills add` 可安装 MIT 仓库。
