# Forma（给 agent 用的轻量无头 3D 引擎）

**Tags:** 3d, cad, rust, mcp, skill
**Source:** [@WrongNebula](https://x.com/WrongNebula/status/2128203228391395390) · 2026-12-03 03:02（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 2,370 赞 / 3,072 收藏；仓库 [wrong-nebula/forma](https://github.com/wrong-nebula/forma) 现 628★，MIT。2026-12-02 建仓，当天仍有推送。

## When to use
需要 agent 快速生成或修改水密 3D 实体（机械件、外壳、布尔、螺纹、放样等），并导出 glb / 面片 STEP / 3MF / STL / OBJ / blend，或出四视图 PNG、带尺寸的 SVG 工程图时用。它是为 agent 写的轻量无头建模引擎，不是把完整 Blender 当 GUI 来开。

## What it does
纯 Rust 无头建模引擎（README 写约 1.7 MB 原生 / 0.8 MB WASM），用声明式管线语言 `Forma-Pipe` 在约数毫秒到十几毫秒内求出水密多面体，不需要 GPU。提供：

- 根目录 [`SKILL.md`](https://github.com/wrong-nebula/forma/blob/main/SKILL.md)：何时用、怎么选 MCP/CLI/WASM 接口
- MCP（`forma-mcp` 或 `npx -p forma-3d forma-3d-mcp`）做迭代建模
- CLI 与 npm WASM 零安装路径

作者帖写「把 Blender 用 Rust 重写成约 1.1 MB」，README 的体积与接口描述以仓库当前文档为准。

## Recipe / links
- Repo: https://github.com/wrong-nebula/forma（628★，MIT）
- 技能：https://github.com/wrong-nebula/forma/blob/main/SKILL.md
- 可把该仓当作技能源安装（`npx skills add wrong-nebula/forma`），或按 README 接 MCP/CLI。

## Why it made the cut
第一方发布、互动很高，公开 MIT 仓库里有完整 `SKILL.md` 和 MCP/CLI。这是可加载的 3D 建模技能，不是只演示的引擎截图。

## 更新记录
- 2026-12-10 19:53 扫描：GitHub 上 `wrong-nebula/forma` 已重定向到 [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)（项目改名为 Sculta），许可证由 MIT 改为 **GPL-3.0**，仓库现 16,633★，最新 release v0.4.6（2026-12-07）。根目录 `SKILL.md` 的 name 为 `sculta`，声明式语言改称 `Sculta-Pipe`；MCP 为 `sculta-mcp` 或 `npx -y -p sculta-3d sculta-mcp`，CLI 为 `sculta` 或 `npx -y sculta-3d`。商用或闭源分发前先看 GPL-3.0 条款。本窗来源：[@Coralaaaaa](https://x.com/Coralaaaaa/status/2130960608518717710)（17:39）。
