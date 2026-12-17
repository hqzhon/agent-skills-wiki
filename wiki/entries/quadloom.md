# QuadLoom（Blender 手工式四边面重拓扑 Agent Skill）

**Tags:** blender, retopology, quad-mesh, 3d, mesh, quality-review, skill
**Source:** [@dextune](https://x.com/dextune/status/2132015163486474460) · 2026-12-13 15:30（Asia/Shanghai）
**Engagement:** 介绍帖 60 赞 / 93 收藏；仓库 [AidenZhao/QuadLoom](https://github.com/AidenZhao/QuadLoom) 38★，MIT。2026-12-06 建仓。

## When to use
要把高模雕刻、扫描或 AI 生成的网格（.obj .fbx .glb .gltf .ply .stl）在 Blender 里重拓扑成干净的四边面网格时用。它规划布线并逐区域建模，不用自动重网格工具。

## What it does
- 三角色循环：规划（PLANNER）→ 每轮由执行者（EXECUTOR）建一个区域 → 独立评审（CRITIC）给出结论，循环到完成再导出。
- `rt` CLI 在命令之间保存循环状态，每一步是一条 shell 命令。
- 指标门槛同时检查与高模的双向形状匹配（Chamfer / Hausdorff95），并指出偏差最大的局部区域。
- 代码、工具和各角色提示词都在技能目录内，只需 Python 和 Blender。

## Recipe / links
- Repo: https://github.com/AidenZhao/QuadLoom
- 技能文件：[`skills/quadloom/SKILL.md`](https://github.com/AidenZhao/QuadLoom/blob/main/skills/quadloom/SKILL.md)，另有 `install.py` 和 `.claude-plugin`。

## Why it made the cut
流程、角色分工和质量门槛写得具体，仓库自包含，MIT。星数不高，按配方和可验证材料收录。
