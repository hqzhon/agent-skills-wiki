# ANSYS PyMAPDL pymapdl-cli（官方有限元求解器 CLI 技能：APDL 转 Python 与批量仿真编排）

**Tags:** official, ansys, fea, simulation, cae, python, cli, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2133570512790102222) · 2026-12-17 22:30（Asia/Shanghai）（安装与仓库链接在[同帖回复](https://x.com/CommunismHaruh1/status/2133570563629080752)）
**Engagement:** ❤️85 🔁14 🔖47。上游官方仓库 [ansys/pymapdl](https://github.com/ansys/pymapdl)（PR #4523 引入 `pymapdl-cli` skill 文档与评测框架）。

## When to use
机械、土木、航空航天等工程/科研人员使用 ANSYS MAPDL 做有限元分析，想让 AI Agent 通过 CLI 操控真实求解器、把历史 APDL 命令流转换成 Python，或编排参数化批量仿真时。

## What it does
- 通过 `pymapdl-cli` 技能让 Agent 规范调用 ANSYS MAPDL 命令行接口（实际计算仍由 ANSYS 求解器完成）
- 覆盖启动与管理求解器实例、查询运行中实例、执行 APDL 命令流、批量运行仿真脚本，以及 `pymapdl convert` 将传统 APDL 脚本转换为 Python

## Recipe / links
- 官方仓库：https://github.com/ansys/pymapdl
- 安装 Python 接口：`pip install ansys-mapdl-core`
- 安装技能：`npx skills add ansys/pymapdl --skill pymapdl-cli`

## Why it made the cut
满足 ①②③④：工业 CAE 头部厂商官方仓库出品，解决真实有限元自动化与历史脚本迁移痛点，源帖互动高（❤️85 🔖47）。
