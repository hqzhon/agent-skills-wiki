# text-to-cad（用 AI 设计实体产品：CAD 零件与装配、工程图、FEA、3D 打印、KiCad PCB）

**Tags:** cad, mechanical, pcb, kicad, 3d-printing, fea, engineering, skill-pack
**Source:** [@meishengsimon](https://x.com/meishengsimon/status/2133487381080936835) · 2026-12-17 17:00（Asia/Shanghai）
**Engagement:** 介绍帖 ♥23、🔖21。仓库 [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad)，28,943★，MIT。

## When to use
想让编码 agent 直接设计实体产品时：参数化零件与装配、工程图、有限元分析、3D 打印准备，或用 KiCad 画 / 改 / 审原理图与 PCB（布局布线、ERC / DRC、下单前检查、出 Gerber / BOM / STEP）。

## What it does
- 9 个技能：cad（build123d / OpenCASCADE 写零件与装配，导出 STEP / GLB / STL / 3MF）、engineering-drawing、fea、implicits、pcb、print3d、render、robot-simulation、sendcutsend
- pcb 技能以原生 `.kicad_pcb` / `.kicad_sch` 为源，调用无界面 KiCad 做 ERC、DRC 与导出
- 介绍帖用 4 键 USB-C 机械宏键盘双层板做了对比：用技能后耗时约多 50%、token 约三倍，成本约贵 11%，作者认为效果明显更好（个人实测）

## Recipe / links
- 仓库：https://github.com/earthtojake/text-to-cad
- 安装脚本：`curl -fsSL https://texttocad.dev/install.sh | sh`（Windows 用 install.ps1）；文档 https://www.texttocad.dev/docs

## Why it made the cut
满足 ①②③④：仓库有 9 个 SKILL.md，场景具体，28.9k★，介绍帖收藏 21。
