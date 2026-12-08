# Qiaomu 3D（一句话生成水密 3D 模型）

**Tags:** 3d, cad, 3d-printing, modeling, forma, glb, stl, three-js, chinese, skill
**Source:** [@cutetoxicguy](https://x.com/cutetoxicguy/status/2130195679590912458) · 2026-12-08 15:00（Asia/Shanghai）（介绍帖；技能作者为向阳乔木 [@vista8](https://x.com/vista8)）
**Engagement:** 源帖互动很少；仓库 [joeseesun/qiaomu-3d](https://github.com/joeseesun/qiaomu-3d) 44★，GPL-3.0，12-05 建库。

## When to use
用户说「做个 3D 模型 / 建模 / 3D 打印零件 / 画个齿轮、外壳、支架、螺栓、杯子 / 导出 STL、GLB、3MF、STEP / 做个可旋转的 3D 展示网页」时用。不适用于照片转写实角色或有机雕刻、编辑现有 Blender 工程、受力分析或纯 2D 出图。

## What it does
内置 Forma 引擎（纯 Rust 无头建模，原生二进制 + WASM，不需要装 Blender）：agent 把需求写成一段 `.forma` 参数化脚本，毫秒级构建出水密实体，自动做水密校验，先出 4 视图 PNG 预览再交付，可导出 GLB / STL / 3MF / STEP / OBJ / SVG 三视图，并生成单文件可拖动旋转的 3D 网页。

## Recipe / links
- Repo: https://github.com/joeseesun/qiaomu-3d
- 安装：`npx skills add joeseesun/qiaomu-3d`
- 运行：`bash <skill>/scripts/forma3d.sh spec` 先读约 485 token 的语言速查；建模后 `eval --strict --critique --scene`；3D 打印开头写 `units("mm")` 并导出 `.3mf`/`.stl`；`scripts/make_viewer.py` 生成展示网页；`forma3d.sh --mcp` 提供 eval / inspect / tx / export 四个 MCP 工具做多轮迭代。
- 工作流要点：先定用途、单位和关键尺寸，真实物件先查真实尺寸再建模，不要猜。

## Why it made the cut
SKILL.md 触发词、排除范围和任务路由都写得清楚，运行时已打包、步骤具体，仓库附样例脚本、评测和渲染图。作者是中文 AI 创作圈常见的 skill 作者。注意引擎为 GPL-3.0。
