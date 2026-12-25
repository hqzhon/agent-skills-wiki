# TexAgent-Skills（AAAI/LaTeX 科研论文理解、审稿、编译修复与排版 7 技能套件）

**Tags:** academic, latex, research, paper, writing, build-repair, codex, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2135387361618100632) · 2026-12-22 22:49（Asia/Shanghai）
**Engagement:** ❤️4 🔁3 🔖7。仓库 [xrh917/Texagent-aaai](https://github.com/xrh917/Texagent-aaai)（论文：[arXiv:2612.28517](https://arxiv.org/abs/2612.28517)）。

## When to use
用 Codex 或其他支持 `SKILL.md` 的编程 Agent 维护多文件 LaTeX 科研论文仓库，需要做项目理解、投稿审稿、正文撰写、编译报错修复、版面调整与跨文件信息一致性维护时加载。

## What it does
- **1 套共享工作流 + 6 个专项解题 Skill**：位于 `skills/runtime/` 下的 7 个 Skill 文件夹，分别对应论文仓库理解、审稿、撰写、构建修复、布局调整与跨文件一致性检查。
- **配套 Test-750 基准与可复现样例**：仓库附带 750 条覆盖六大任务族的基准题与 6 个含源码快照的端到端示例（含完整编译修复范例）。

## Recipe / links
- Repo: https://github.com/xrh917/Texagent-aaai
- Paper: https://arxiv.org/abs/2612.28517
- 安装：`git clone https://github.com/xrh917/Texagent-aaai.git`，将 `skills/runtime/` 下的 7 个 Skill 文件夹复制到论文项目的 `.agents/skills/` 目录后启动 Codex。

## Why it made the cut
面向真实多文件 LaTeX 论文仓库的完整 7 技能运行时方案，且有对应学术论文（arXiv:2612.28517）与 750 题评测基准背书。
