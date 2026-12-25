# lowpoly-world-blender（Blender 低多边形 3D 资产建模、质检与 glTF 打包 Agent Skill）

**Tags:** blender, 3d, lowpoly, gltf, glb, game-assets, qa, claude-code, codex, cursor, mit, skill
**Source:** [@singkid9527](https://x.com/singkid9527/status/2136534339488026686) · 2026-12-26 02:47（Asia/Shanghai）
**Engagement:** 仓库 [daftAI2026/lowpoly-world-blender](https://github.com/daftAI2026/lowpoly-world-blender)（新发布，MIT）。

## When to use
用 Blender（`bpy`）批量生成风格统一、面数干净、可直接进游戏引擎或 WebGL 的低多边形 `.glb`（glTF 2.0）3D 资产，不想被纯网格生成 AI 吐出的杂乱拓扑折磨时使用。

## What it does
- **四步工业化闭环（Build → Review → Audit → Package）**：提炼自作者为 [Lowpoly World](https://github.com/daftAI2026/lowpoly-world) 制作并校验 2,000+ 开源 3D 模型的实战经验。
- **渐进披露式 Skill 架构**：核心 `SKILL.md` 精简控制在 120 行以内，按需加载 6 份专题参考文档 + 2 个独立 QA 校验脚本，兼容 Claude Code、Codex、Antigravity、Amp 与 Cursor。
- **中英双语文档**：仓库提供完整中文说明（`README.zh.md`）与展示网格样例。

## Recipe / links
- Repo: https://github.com/daftAI2026/lowpoly-world-blender
- Install:
  ```bash
  npx skills add daftAI2026/lowpoly-world-blender
  ```

## Why it made the cut
MIT 开源、作者直发，具备「<120 行主 `SKILL.md` + 按需引用 + 独立 QA 脚本」的教科书级 Skill 结构，经 2,000+ 资产实战打磨。
