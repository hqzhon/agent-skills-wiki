# code-proof（Meta 开源：用 Lean 4 找代码 Bug，并在 C 上证明其不存在）

**Tags:** formal-verification, lean4, bug-finding, correctness, meta, official, skill
**Source:** [@vansinhu](https://x.com/vansinhu/status/2132595295917891707) · 2026-12-15 05:55（Asia/Shanghai）；另见 [@itsamineazizi](https://x.com/itsamineazizi/status/2132609592718725512)
**Engagement:** 中文介绍帖 3 赞 / 2 收藏。仓库 [facebookresearch/code-proof](https://github.com/facebookresearch/code-proof) 8★，许可证为 Apache-2.0，另附“不得用于训练 / 蒸馏 / 评估机器学习模型”的说明。

## When to use
测试只覆盖想到的输入，而你希望 agent 借助形式化证明去找真实代码里的 bug，或证明某类 bug 不存在时用。

## What it does
- 用 Lean 4 在真实代码中找 bug；介绍帖称可在 C 上证明 bug 不存在。
- 中文介绍帖称配套 ProofCert，可装进 Claude Code / Codex / Cursor，覆盖 15 门语言找 bug 并做证明；这些数字为介绍帖说法，未逐项复核。

## Recipe / links
- Skill：[skills/code-proof/SKILL.md](https://github.com/facebookresearch/code-proof/tree/main/skills/code-proof)
- 仓库：[facebookresearch/code-proof](https://github.com/facebookresearch/code-proof)

## Why it made the cut
Meta 研究团队开源，有 SKILL.md，形式化验证场景清楚，仓库可验证。星数低，仅作参考。
