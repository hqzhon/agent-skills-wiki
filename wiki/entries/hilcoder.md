# HiLCoder（电力电子拓扑 → FPGA 实时 HiL 求解器）

**Tags:** hardware, fpga, verilog, power-electronics, research, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129847574551253184) · 2026-12-07 15:56（Asia/Shanghai）
**Engagement:** 源帖 4 赞 / 3 收藏；仓库 [qcsui/HiLCoder](https://github.com/qcsui/HiLCoder) 约 14★，非商业许可证；对应论文已被 ECCE 2026 接收。

## When to use
要把一个电力电子变换器拓扑做成可部署到 FPGA 的实时硬件在环（HiL）仿真器，并用浮点参考模型验证时用。

## What it does
驱动两个 agent：Physics Modeler 推导状态空间 / MNA 方程、离散化、按静态范围分析分配定点 Q 格式并交叉验证；Hardware RTL 生成扁平低延迟 Verilog，用 iverilog 仿真对比黄金参考的 RMSE，再用 Vivado 综合出比特流。作者给的 buck 示例（24V→12V，Zynq-7020）稳态误差 16.77 mV，LUT 占用 4.28%。

## Recipe / links
- Repo: https://github.com/qcsui/HiLCoder
- 演示：https://qcsui.github.io/agentic-hil/
- 安装（Claude Code）：`git clone` 后 `cp -r HiLCoder/skill ~/.claude/skills/hilcoder`；OpenCode 放 `.opencode/skills/hilcoder`。
- 依赖：Python 3 + NumPy、Icarus Verilog、Xilinx Vivado、浮点参考模型（PLECS / Simulink 或自带 Python 脚本）。

## Why it made the cut
有论文、可复现指标和 SKILL.md，场景很窄但配方具体。非商业许可，且需要 Vivado 和实板。
