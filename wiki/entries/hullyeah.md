# Hullyeah（给 agent 的无头 3D 网格整理与碰撞体引擎）

**Tags:** 3d, mesh, rust, mcp, gamedev, skill
**Source:** [@WrongNebula](https://x.com/WrongNebula/status/2128767100340900114) · 2026-12-04 16:23（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 34 赞 / 39 收藏；仓库 [wrong-nebula/hullyeah](https://github.com/wrong-nebula/hullyeah) 现 9★，MIT OR Apache-2.0。根目录有完整 `SKILL.md`。

## When to use
要把扫描件、GenAI（Tripo / Meshy / Rodin 等）或 photogrammetry 的杂乱网格（`.glb` / `.obj` / `.stl`）整理成水密、可进 Unreal / Godot / Unity / Three.js 的资源时用：修补、按三角形预算减面、UV 打包、生成 LOD、计算凸包碰撞体。它是网格后处理，不是建模内核；建模可搭配已收录的 [Forma](forma.md)（同一作者的无头建模引擎）。

## What it does
零依赖的纯 Rust / WASM 无头管线（包名 `hullyeah-3d`），提供 CLI、MCP 和根目录技能，说明何时调用 `eval` / `inspect` / `tx` / `export` 等接口。作者帖写「用 Rust 重写 MeshLab + Blender + CoACD，约 50 倍更快」，具体倍率以仓库基准为准，本页未复测。

## Recipe / links
- 仓库：https://github.com/wrong-nebula/hullyeah（9★，MIT OR Apache-2.0）
- 技能：https://github.com/wrong-nebula/hullyeah/blob/main/SKILL.md
- 零安装 MCP：
  ```json
  {
    "mcpServers": {
      "hullyeah": {
        "command": "npx",
        "args": ["-y", "-p", "hullyeah-3d", "hullyeah-3d-mcp"]
      }
    }
  }
  ```
- 也可把该仓当作技能源安装（`npx skills add wrong-nebula/hullyeah`）。

## Why it made the cut
第一方发布，本窗互动是扫描里最高的之一，仓库有完整 `SKILL.md` 和 MCP/CLI。星不多，但配方可验证，且与已收录的 Forma 互补，不是重复条目。
