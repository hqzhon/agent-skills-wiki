# pstack（Claude Code 等移植版：Plan、Delegate、Verify 工程技能栈）

**Tags:** engineering, planning, delegation, verification, workflow, formal-verification, claude-code, codex, skill-pack
**Source:** [@hgg1668](https://x.com/hgg1668/status/2132599512837267833) · 2026-12-15 06:12（Asia/Shanghai）
**Engagement:** 介绍帖 4 赞 / 3 收藏。仓库 [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) 5,601★，MIT。

## When to use
在 Claude Code、Codex、Pi、Copilot、Muse 等非 Cursor 环境里，想用 pstack 的“先规划、再分派、后验证”工作流，避免 agent 东一榔头西一棒子时用。

## What it does
- 把 Lauren Tan 的 Cursor 技能栈 pstack 移植到其他 agent 环境，安装前就把 Cursor 专用名称翻译好，省去运行时映射。
- 入口 `poteto-mode` 按目标选择对应工作流，要求代码简洁并经过验证。
- `/create-formal-verification-skill` 挑出测试覆盖不到的并发 / 不变量风险，用合适工具验证，并留下可重跑的项目技能。
- 仓库含 architect、arena、babysit、blast-radius 等 70 个左右的 SKILL.md，并跟踪上游。

## Recipe / links
- 任意环境：`npx open-pstack`（Node 20+），或 `brew install michael-denyer/tap/open-pstack`
- 上游：[cursor/plugins 中的 pstack](https://github.com/cursor/plugins/tree/main/pstack)

## Why it made the cut
5,601★、MIT，技能文件齐全，安装方式明确。wiki 此前只收录了 pstack 的 `/statechart` 单个技能（pstack-statechart），这条补上整套移植版。
