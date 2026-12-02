# DFT Skills（第一性原理 / VASP 工作流）

**Tags:** dft, vasp, materials-science, research, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128002026227556849) · 2026-12-02 13:43（Asia/Shanghai）
**Engagement:** 第三方介绍 1 赞 / 0 转 / 3 回复 / 0 收藏；安装说明在[跟帖](https://x.com/CommunismHaruh1/status/2128002070850785643) · [FonaTech/DFT_Skills](https://github.com/FonaTech/DFT_Skills) · MIT · 17★

## When to use
要做文献锚定的材料计算（DFT、AIMD、机器学习原子间势，必要时再到有限元），并让 agent 帮你选尺度、配任务、盯收敛和整理结果的时候。VASP 等商业求解器需自行安装和授权。

## What it does
主技能是 `dft-workflow-orchestrator`：先选「够用的最小物理尺度」，把文献里的材料问题收成可复现项目，按需从 DFT 升级到 AIMD、经验证的 MLIP 分子动力学，再做统计约化和 FEM。工作流包含预检、方法选择、作业提交、实时轮询和失败分流。仓库为 Clouds_Coder 做了优先适配，同时提供 Claude Code / Codex / OpenCode 的安装说明和平台中性的案例、预设与脚本。

## Recipe / links
- Repo: https://github.com/FonaTech/DFT_Skills （MIT，17★；2026-04 建仓，最近推送到 2026-08-16）
- 安装：按 [INSTALL.md](https://github.com/FonaTech/DFT_Skills/blob/main/INSTALL.md) 以及 [claude-plugin/INSTALL.md](https://github.com/FonaTech/DFT_Skills/blob/main/claude-plugin/INSTALL.md)、[codex/INSTALL.md](https://github.com/FonaTech/DFT_Skills/blob/main/codex/INSTALL.md)、[opencode/INSTALL.md](https://github.com/FonaTech/DFT_Skills/blob/main/opencode/INSTALL.md)
- 源技能：`skills/dft-workflow-orchestrator`
- 注意：VASP 等上游工具要本机已有合法安装；技能只编排工作流，不提供求解器本身

## Why it made the cut
有可加载技能、分平台安装说明和比较完整的科研计算编排，而不是只贴一组 INCAR 模板。本窗介绍帖互动很低，但仓库本身 17★、材料可核对。求解器许可和算力都要自备；仓最近推送停在 2026-08-16，装前确认是否仍符合你的 VASP / 集群环境。
