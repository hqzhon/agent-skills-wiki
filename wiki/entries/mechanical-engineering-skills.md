# Mechanical Engineering Skills（CMU Barati Lab：机械工程设计 / 分析 / 制造 33 技能）

**Tags:** engineering, mechanical, cad, cfd, fem, 3d-printing, additive-manufacturing, lattice, gdt, research, cmu, skill-pack
**Source:** [@Dicknpxl](https://x.com/Dicknpxl/status/2130277630029291712) · 2026-12-08 20:25（Asia/Shanghai）（介绍帖；安装命令在同作者[回复](https://x.com/Dicknpxl/status/2130277745322242188)）
**Engagement:** 介绍帖 2 赞 / 1 收藏；仓库 [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills) 321★ / 32 forks，MIT，最近推送 2026-11-03。

## When to use
机械设计、仿真和制造相关任务：一句话或草图 / 照片生成 CAD 零件，审查图纸尺寸与 GD&T，搭 OpenFOAM CFD 算例，按目标刚度反求可打印晶格，机械零件（螺栓、轴、轴承、弹簧、齿轮、焊缝）选型与尺寸计算，3D 打印逐层监控等。

## What it does
- 33 个技能，其中 19 个来自卡内基梅隆大学 Barati Farimani Lab 的同行评审或预印本论文，每个附复现论文关键结果的分步教程。
- 每个技能是「说明 + 经过测试的脚本」：agent 负责调度，数值由脚本算，结果附带校验（手算、精确解或重新仿真）。
- 例子：`cadsmith-text-to-cad`、`sketch-to-cad`、`query2cad-freecad`、`drawing-gdt-review`、`cfd-simulation-setup`、`quick-fea`、`lattice-inverse-design`、`machine-element-sizing`、`tolerance-stackup`、`llm-3d-print-monitor`、`image2gcode`、`dfm-review` 等。

## Recipe / links
- Repo: https://github.com/BaratiLab/mechanical-engineering-skills
- 全部安装：`npx skills add BaratiLab/mechanical-engineering-skills --all`
- 单个安装：`npx skills add BaratiLab/mechanical-engineering-skills --skill cadsmith-text-to-cad`；先看清单：`npx skills add BaratiLab/mechanical-engineering-skills --list`
- 教程与用例：https://baratilab.github.io/mechanical-engineering-skills/ （含「我该用哪个技能」）
- 支持 Claude Code、Claude.ai、Cursor、Codex、Gemini CLI 等读取 Agent Skills 格式的宿主。

## Why it made the cut
大学实验室出品、MIT、三百多星；19 个技能有论文和复现教程支撑，脚本负责计算并附校验。覆盖 CAD、图纸审查、CFD/FEA、增材制造的完整链条，是机械工程方向少见的成体系技能包。
