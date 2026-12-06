# ACE-RTL（NVIDIA：用真实 EDA 工具迭代修 RTL）

**Tags:** official, nvidia, rtl, eda, hardware, verification, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129609089055703394) · 2026-12-07 00:09（Asia/Shanghai）
**Engagement:** 介绍帖 119 赞 / 107 收藏 / 17 转；仓库 [NVlabs/ACE-RTL](https://github.com/NVlabs/ACE-RTL) 66★ / 14 forks。代码为 Apache-2.0，技能与文档 Markdown 为 CC-BY-4.0 AND Apache-2.0。2026-07-18 建仓，最近推送停在 2026-09-20。同串[回复给出仓库地址](https://x.com/CommunismHaruh1/status/2129609114712232009)。论文：[arXiv:2602.10218](https://arxiv.org/abs/2602.10218)。

## When to use
要用编码 agent 写、验证并迭代修补 RTL（Verilog 等），并且希望用 Icarus Verilog / Verilator / Yosys 或站点提供的商业仿真器当裁判、而不是让模型自己判对错时用。仓库把 CVDP 基准当作代表性演示，也可以接自定义 LLM 适配器。不要把它当成 NVIDIA/skills（CUDA / Physical AI）或已收 OpenROAD r2g 技能的替代品。

## What it does
两支可加载技能：

- `ace-rtl`：按 Generator → Reflector → Coordinator 循环跑 RTL 生成与修复；最终通过/失败只以真实 CVDP 评估器为准，并把缺工具、缺依赖等标成 `INFRA_SETUP`，避免和候选 RTL 失败混在一起。
- `eda_tool_setup`：在把失败判成环境问题之前，先检查并配置仿真 / 综合 / 覆盖率 / 许可证工具。

默认外部模型走 NVIDIA Inference API 的 `nvidia/nemotron-3-ultra-550b-a55b`（密钥只从环境变量读取）；也可以设 `ACE_RTL_LLM_SCRIPT` 换自己的适配器。需要 Python 3.11+，以及任务所需的 EDA 工具。商业 Cadence 行（如 `xrun` / `irun` / `imc`）取决于你本机是否已授权安装。

## Recipe / links
- Repo: https://github.com/NVlabs/ACE-RTL（66★；代码 Apache-2.0，技能/文档 CC-BY-4.0 AND Apache-2.0）
- 安装：`npx skills add https://github.com/NVlabs/ACE-RTL --skill ace-rtl`；需要配工具时再加 `--skill eda_tool_setup`
- 技能路径：`skills/ace-rtl/SKILL.md`、`skills/eda_tool_setup/SKILL.md`
- CVDP 基准应克隆到当前工作区：https://github.com/NVlabs/cvdp_benchmark
- 论文：https://arxiv.org/abs/2602.10218

## Why it made the cut
NVlabs 官方仓，有可加载 SKILL.md、真实 EDA 工具闭环和清楚的环境/结果分类规则。本窗介绍帖信号强。仓最近推送停在 2026-09-20，且默认路径依赖 NVIDIA API 或自备适配器，条目里写明。
