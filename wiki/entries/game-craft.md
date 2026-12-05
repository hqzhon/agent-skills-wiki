# Game Craft（65 种游戏画面打磨技法 + 验证技能）

**Tags:** game-dev, unity, threejs, animation, verification, skill
**Source:** [@max7dev](https://x.com/max7dev/status/2129244795705172467) · 2026-12-06 00:01（Asia/Shanghai）
**Engagement:** 帖子 3 赞；仓库 [atakankarsli/game-craft](https://github.com/atakankarsli/game-craft) 本窗 0★，MIT，2026-12-05 当日建仓。

## When to use
游戏手感或画面「差一口气」时（脚在台阶上打滑、挥剑发飘、打击感弱等），让 Claude Code / Codex / Cursor 等按症状找到对应技法，给出 Unity URP 6 或 Three.js r187 的实现，再用测量做前后对比验证。

## What it does
两个技能：`game-craft`（65 种视觉打磨技法，如 IK 与脚部锁定、拖影帧与运动弧线等，每种配 12 帧给 agent 看的联系表和 Unity / Three.js 配方）和 `game-craft-verify`（改动前后的测量验证）。每种技法另有零依赖的交互 canvas 演示，可开关对比、调参数、按症状搜索。

## Recipe / links
- Repo: https://github.com/atakankarsli/game-craft（MIT）
- 在线演示：https://game-craft-lab.vercel.app/
- 安装：
  ```bash
  npx skills add atakankarsli/game-craft
  ```
  或 Claude Code 插件：`/plugin marketplace add atakankarsli/game-craft` → `/plugin install game-craft@game-craft`
- 示例请求：「My character's feet slide on stairs and sword swings feel floaty. Use Game Craft to inspect the matching 12-frame sheets, implement the Unity URP / Three.js fixes, and verify before/after with measurements.」

## Why it made the cut
配方具体、自带验证技能和可点开的演示，使用场景清楚。仓库当日新建、尚无星标，按可验证配方收录，后续需观察维护情况。与已收的 [reference-to-game](reference-to-game.md) 互补。
