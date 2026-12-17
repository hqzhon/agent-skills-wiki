# Paper-replication（让 AI 独立复现科研论文的计算实验）

**Tags:** research, reproducibility, scientific-computing, scientific-ml, papers, codex, claude-code, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132354903997550959) · 2026-12-14 14:00（Asia/Shanghai）
**Engagement:** 介绍帖 7 赞 / 7 收藏；仓库 [PredictiveScienceLab/paper-replication-paper](https://github.com/PredictiveScienceLab/paper-replication-paper) 22★，Apache-2.0。

## When to use
想让 Codex / Claude Code 根据论文里的公式、方法和实验描述，自己重建计算实验并核对原论文结论时用。适合科学机器学习等以计算实验为主的论文，不是总结论文，也不是重跑作者代码。

## What it does
- 提取论文中的科学论断，重建数学模型与数值方法。
- 编写并运行实验代码，复现图表和定量结果。
- 记录来源、参数和结果偏差，跨会话保存进度，结束前审查验证证据。
- 介绍帖转述的测试：4 篇论文各独立复现 3 次，158 项研究目标满足工作区验收规则；39 项定量对比中 37 项达到论文要求的精度，另 2 项虽通过验收但未达更严格的数值精度。

## Recipe / links
- Repo: https://github.com/PredictiveScienceLab/paper-replication-paper
- 技能目录：[`skill/codex/paper-replication/`](https://github.com/PredictiveScienceLab/paper-replication-paper/tree/main/skill/codex/paper-replication) 与 [`skill/claude-code/paper-replication/`](https://github.com/PredictiveScienceLab/paper-replication-paper/tree/main/skill/claude-code/paper-replication)，按所用 agent 选一个，保留 SKILL.md、scripts、references。
- 仓库还附 12 个 agent 生成的案例工作区和分析脚本。

## Why it made the cut
流程、验收规则和证据链都写进了技能，并随论文发布了案例与分析代码，可核对。Apache-2.0。
