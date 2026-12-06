# ICM Architect（用文件夹结构当 agent 架构）

**Tags:** architecture, workflow, context, documentation, skill
**Source:** [@Call_sLy31](https://x.com/Call_sLy31/status/2129406004114960795) · 2026-12-06 10:42（Asia/Shanghai）
**Engagement:** 介绍帖 12 赞 / 5 收藏；仓库 [RinDig/icm-architect](https://github.com/RinDig/icm-architect) 约 6.3k★ / 552 forks，MIT。shields 显示最近提交约 2026-10。

## When to use
要把一套流程、想法或资料设计成 agent 能跟着走的工作区，或把已有文件夹 / 仓库 / 笔记库改成这种结构时用。适合「给 agent 搭工作区」「把这个目录整理成可交接的上下文」，而不想再写一套多智能体编排代码。

## What it does
按 Interpretable Context Methodology（Van Clief & McDermott，[arXiv:2603.16021](https://arxiv.org/abs/2603.16021)）把编排变成可见的文件夹：编号目录表示顺序，层级限制上下文，Markdown 保存状态。两种模式：Build（从你对工作的描述搭最小工作区）和 Restructure（审计现有目录，分类文件并给出需批准的迁移图）。原语是 sequence / shelf / catalog，可嵌套成 Pipeline、资料库、知识包、上下文图或系统图。每步以检查结束，并用「无记忆 agent 只靠文件能否走通」做验收。入口文件是 `AGENTS.md`，不绑单一厂商。

## Recipe / links
- Repo: https://github.com/RinDig/icm-architect（MIT，约 6.3k★）
- 论文：https://arxiv.org/abs/2603.16021
- 安装：保持文件夹名为 `icm-architect`，复制到对应技能目录，例如 Codex `~/.agents/skills/`、Claude Code `~/.claude/skills/`、Gemini CLI `~/.gemini/skills/`（也可用 `gemini skills install` 加本仓 Git URL）。
- 示例请求：「ICM this repo. Build a workspace I can hand to an agent, with numbered stages and a check at each step.」

## Why it made the cut
配方具体，有 SKILL.md、论文和很高的仓库信号。源帖互动一般，按可验证方法与星标收录；最近提交停留在约 10 月，使用前看一眼是否仍符合当前 agent 宿主。
