# FPGA-Agent（10 个 AMD Vivado/Vitis FPGA 工程技能 + Agentic-DSE 多智能体设计空间探索）

**Tags:** fpga, hardware, vivado, vitis, rtl, hls, timing-closure, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2133574638949322830) · 2026-12-17 22:46（Asia/Shanghai）
**Engagement:** ❤️1 🔖1。仓库 [Shinei-Nouzen-Arch/FPGA-Agent](https://github.com/Shinei-Nouzen-Arch/FPGA-Agent)。

## When to use
用 coding agent 辅助 AMD Vivado / Vitis 2025.2 工程：做 HLS 综合、RTL 形式验证、XDC 约束检查、时序报告诊断与时序收敛，或在限定预算内做架构/pragma/时钟设计空间探索时。

## What it does
- 10 个独立 `SKILL.md` 覆盖全链路：`vitis-hls-synthesis`（UG1399）、`vivado-synth`（UG901）、`vivado-constraints`（UG903）、`vivado-impl`（UG904）、`vivado-analysis`（UG906）、`vivado-timing-closure`（UG949/UG1292/XTP301）、`lean-rtl-flow`、仿真、TCL 自动化与硬件调试
- 附带 Agentic-DSE：由 Main Agent 协调 Explorer / Exploiter / Innovator 三个 worker 角色做有界设计空间搜索
- 强调在不改变功能、不放宽约束的前提下保留最优候选并输出可验收证据

## Recipe / links
- 仓库：https://github.com/Shinei-Nouzen-Arch/FPGA-Agent
- 安装示例：`npx skills add Shinei-Nouzen-Arch/FPGA-Agent --skill vivado-timing-closure`

## Why it made the cut
满足 ①②③：罕见的硬核硬件/EDA 领域技能包，按官方文档基线拆分为 10 个可执行 `SKILL.md`，仓库文档翔实可验证。
