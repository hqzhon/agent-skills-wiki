# Design Hillclimb（多模型评委盲评截图、逐轮改进 UI 的技能）

**Tags:** ui, design, review, llm-as-judge, screenshots, iteration, skill
**Source:** [@xige_ai_opc](https://x.com/xige_ai_opc/status/2132308885901914502) · 2026-12-14 10:57（Asia/Shanghai）
**Engagement:** 仓库 [amElnagdy/design-hillclimb](https://github.com/amElnagdy/design-hillclimb) 49★，MIT。2026-12-12 建仓。

## When to use
想改进一个页面或界面，但不想让干活的模型自己给自己打分时用；也适合请独立评委对当前界面做一次评审。普通的 UI 微调不必用它。

## What it does
- 两种模式：Full climb（先建基线，再做可回退的修改，只保留改进）和 Council review（每位评委给当前界面打一次分并报告问题）。
- 截图交给其他能看图的模型当评委，评委之间看不到彼此的投票、执行者的理由和哪张图更新。
- 执行模型不得给自己打分、不得自己补评委席位或悄悄换模型。
- 配套 `scripts/council.mjs`（`judges` / `score` 等命令）管理评委与轮次。

## Recipe / links
- Repo: https://github.com/amElnagdy/design-hillclimb
- 技能文件：[`skills/design-hillclimb/SKILL.md`](https://github.com/amElnagdy/design-hillclimb/blob/main/skills/design-hillclimb/SKILL.md)
- 安装：`npx skills add amElnagdy/design-hillclimb`

## Why it made the cut
盲评、防自评和回退规则写得明确，有脚本和测试，MIT。限制：评委需要能看图，悬停和键盘操作要另外检查。
