# taper（面向 AI Agent 的 Rust 参数化实体建模引擎与 3D CAD Skill）

**Tags:** cad, 3d, rust, wasm, step, stl, parametric-modeling, cli, gpl, skill
**Source:** [@hsianghui](https://x.com/hsianghui/status/2136227767238996336) · 2026-12-25 06:29（Asia/Shanghai）
**Engagement:** ❤️1 🔖4。仓库 [kaitoi-labs/taper](https://github.com/kaitoi-labs/taper)（GPL-3.0）。

## When to use
想让 AI Agent 根据文字描述或参考图生成可编辑、尺寸可联动修改的 3D 参数化实体模型，并导出工业/打印/渲染通用格式（STEP、GLB、STL、OBJ）时使用。

## What it does
- **脚本驱动参数化实体建模**：通过 `.taper` 脚本描述零件与尺寸约束关系，支持逐步预览装配过程与复用组件（仓库内置 DualShock 3 手柄等完整分步示例）。
- **多格式导出与跨平台运行**：单脚本即可导出 STEP、GLB、STL，原生 CLI 还支持 OBJ；同时提供 WebAssembly 便携构建与 npm CLI。
- **内置官方 Agent Skill**：仓库直接提供面向编程 Agent 的技能说明与操作指南，让 Agent 能按正确语法编写、预览并迭代 3D 模型。

## Recipe / links
- Repo: https://github.com/kaitoi-labs/taper
- Guide: https://github.com/kaitoi-labs/taper/blob/main/docs/guide.md
- Install: 见仓库 README 的 Quick start（Install the CLI and agent skills）

## Why it made the cut
少见的把工业级参数化 CAD 建模（支持 STEP 导出）专门按 Agent 友好脚本 + 官方 Skill + WASM/CLI 重新封装的硬核工具，案例完整、可验证度高。
