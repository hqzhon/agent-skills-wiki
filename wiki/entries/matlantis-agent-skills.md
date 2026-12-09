# Matlantis Agent Skills（Matlantis 官方：原子尺度材料模拟 16 技能）

**Tags:** official, matlantis, materials-science, atomistic-simulation, ase, pfp, molecular-dynamics, dft-alternative, science, skill-pack, claude-code-plugin, codex-plugin
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2130467354211692660) · 2026-12-09 08:59（Asia/Shanghai）（英文介绍帖；同作者另有日文帖与中 / 英 / 日安装回复）
**Engagement:** 英文介绍帖 7 赞 / 2 收藏；仓库 [matlantis/matlantis-agent-skills](https://github.com/matlantis/matlantis-agent-skills) 22★ / 1 fork，Apache-2.0，12-07 有推送。

## When to use
用 Matlantis 平台和 PFP（Preferred Potential）神经网络势做原子尺度模拟时：搭建表面 / 掺杂 / 非晶结构，做结构优化、分子动力学、NEB 反应路径、吸附能计算，算弹性常数、声子、扩散系数等物性，或搭高通量筛选流程。适合催化、电池、合金、半导体方向的科研人员，让 Claude Code / Codex 按最佳实践生成基于 ASE 的模拟代码。

## What it does
- 插件市场形式，`plugins/matlantis/skills/` 下 16 个技能模块，系统整理 PFP + ASE 的实现模式、最佳实践和常见报错及解法：
  - 基础：`matlantis`、`setup`、`ase-basics`
  - 结构搭建：`modeling`（表面 slab、SMILES→3D、掺杂、液体 / 非晶）、`external-data`（PubChem、Materials Project）
  - 计算：`optimization`、`dynamics`（NVE/NVT/NPT、metadynamics）、`reaction`（NEB、过渡态）、`adsorption`、`property-analysis`（弹性常数、声子、QHA、扩散 / 黏度 / 热导）
  - 工作流：`integrated-workflows`、`background-job`（长任务后台执行与 checkpoint）
  - 势函数与工具：`pfp`（PFP 计算模式 calc_mode 选择、支持元素、适用范围；README 目录表中的「light-pfp」对应训练定制 MTP 模型、推理比 PFP 快 15–40 倍）、`pfcc-extras`、`visualization`（nglview、POV-Ray）
  - 基础设施：`storage`、`ssh`
- 需要 Matlantis 平台账号 / 环境才能实际跑 PFP 计算。

## Recipe / links
- Repo: https://github.com/matlantis/matlantis-agent-skills（另有 README.ja.md）
- Claude Code：REPL 中 `/plugin marketplace add https://github.com/matlantis/matlantis-agent-skills`，再 `/plugin` 在 Marketplaces 里启用 matlantis 插件
- Codex：`codex plugin marketplace add matlantis/matlantis-agent-skills`，再 `codex plugin add matlantis@matlantis-agent-skills`
- GitHub Copilot 无官方插件支持，README 给出手动替代办法

## Why it made the cut
Matlantis 官方出品、Apache-2.0，16 个模块覆盖从建模、计算到物性分析和高通量流程，每个技能写了实现模式和常见错误处理；同时提供 Claude Code 与 Codex 插件清单。星数不多（22★），但官方来源、配方完整、场景清楚。
