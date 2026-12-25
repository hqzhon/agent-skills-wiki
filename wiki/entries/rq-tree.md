# RQ Tree（Mermaid 活体研究问题树 + Measured/Inferred/Open 实验记录技能）

**Tags:** research, experiments, mermaid, knowledge-management, scientific-method, claude-code, skill
**Source:** [@rizvi_rahil786](https://x.com/rizvi_rahil786/status/2134817660764672114) · 2026-12-21 09:06（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [RahilOp/rq-tree](https://github.com/RahilOp/rq-tree)（MIT）。

## When to use
做长期算法实验、消融研究或探索性工程调研，跑了一堆实验后经常忘记「第 14 号实验当初是为了回答什么问题、哪些结论是实测的、哪些只是推断」时使用。

## What it does
- 将研究问题维护为一棵持续生长的 Mermaid 树（`docs/rq_tree.md`），节点按状态着色（`open → partly → answered`）
- 每次实验结果按同一问题 ID 写入 `findings.md`，并强制把每条结论标注为 `Measured`（实测）/ `Inferred`（推断）/ `Open`（待证）
- 新实验催生的子问题自动挂到父节点下，形成可回溯的实验因果树

## Recipe / links
- 仓库：https://github.com/RahilOp/rq-tree
- 示例树：https://github.com/RahilOp/rq-tree/blob/main/examples/docs/rq_tree.md
- 安装：克隆仓库并将 `SKILL.md` 放入 Claude Code / Agent 的 skills 目录。

## Why included
设计极简但直击科研与 ML 实验管理痛点，强制区分 `Measured / Inferred / Open` 有效防止 Agent 和人把推断当实测数据写进总结。
