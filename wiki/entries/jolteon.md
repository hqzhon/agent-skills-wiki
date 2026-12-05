# Jolteon（给 agent 用的轻量无头 3D 渲染器）

**Tags:** 3d, renderer, rust, mcp, blender, skill
**Source:** [@WrongNebula](https://x.com/WrongNebula/status/2128975501264040287) · 2026-12-05 06:11（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 47 赞 / 31 收藏；仓库 [wrong-nebula/jolteon](https://github.com/wrong-nebula/jolteon) 现 3★，GPL-3.0。2026-12-04 建仓，当天仍有推送。

## When to use
需要 agent 在本地快速渲染、打光、检查并数学验证 3D 场景或 `.glb` 等资产，又不想拉起完整 Blender 或无头 Chromium + Three.js 时用。它是为 agent 写的轻量无头渲染器，可与已收录的 [Forma](forma.md)（建模）和 [Hullyeah](hullyeah.md)（网格整理）组合；不要把它当成带 GUI 的 Blender 替代品。许可为 GPL-3.0，商用或闭源分发前先看条款。

## What it does
纯 Rust、零外部 crate 依赖的无头渲染器（README 写约 0.9–1.1 MB 原生 / 479 KB WASM）。提供声明式管线语言 `Jolteon-Pipe`，以及 `realtime` / `fast` / `pt` 三套引擎、OpenPBR v1.1.2、可选 Apple Metal 3，还有 9 项不变量的 `--strict` 渲染校验。接口包括：

- 根目录 [`SKILL.md`](https://github.com/wrong-nebula/jolteon/blob/main/SKILL.md)
- CLI 与 `jolteon-mcp`（`eval` / `inspect` / `tx` / `export` 四个工具）
- 可选 WASM 路径

作者帖中的体积与相对 Blender EEVEE/Cycles 的加速数字以仓库 README 与 `bench/` 实测为准。

## Recipe / links
- Repo: https://github.com/wrong-nebula/jolteon（3★，GPL-3.0）
- 技能：https://github.com/wrong-nebula/jolteon/blob/main/SKILL.md
- 安装示例：
  ```
  git clone https://github.com/wrong-nebula/jolteon.git
  cd jolteon
  cargo build --release --bin jolteon --bin jolteon-mcp
  ```
  把根目录 `SKILL.md` 拷进 agent 的 skills 目录；也可尝试 `npx skills add wrong-nebula/jolteon`。

## Why it made the cut
同一作者继 Forma、Hullyeah 之后的第一方发布，公开仓库里有完整 `SKILL.md`、CLI 和 MCP，使用场景与已收建模技能互补。星标还少，按可验证配方和作者连续交付收录。
