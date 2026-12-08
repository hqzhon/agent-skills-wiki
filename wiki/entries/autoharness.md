# AutoHarness（从真实会话自动学出 skill 的 Claude Code 插件）

**Tags:** meta-skill, skill-creation, self-learning, memory, claude-code-plugin, harness, skill
**Source:** [@07008apex](https://x.com/07008apex/status/2130205613162410106) · 2026-12-08 15:39（Asia/Shanghai）（AutoHarness 与 Reflex 对比介绍；同作者 18:12 [另一帖](https://x.com/07008apex/status/2130244209978560924)）
**Engagement:** 源帖 4 赞；仓库 [tigerless-labs/autoharness](https://github.com/tigerless-labs/autoharness) 约 1.05 万★，MIT，12-03 仍有推送。

## When to use
总让 agent 重新摸索同一套流程、想把真实干过的活自动沉淀成可复用 SKILL.md 时用。目前面向 Claude Code（Linux / macOS），需要 Python 3.11+ 作为 PATH 上的 `python3`。

## What it does
- 后台观察会话，做够一定量工作后（默认约每 50 次工具调用）自动复盘，把可复用流程写进 `.claude/skills/`；`/learn` 可随时把当前会话蒸馏成 skill。
- 新建前先和已有 skill、插件 skill、CLAUDE.md、项目记忆等比对；同场景的学到的 skill 会合并而不是堆叠，长期不用的会归档。
- 每个会话开头注入它写过的 skill 分组索引；只改它自己生成的 skill，不碰你手写或安装的。
- 每次新建 / 更新都记入按 skill 的 ledger，便于之后基于真实使用做评测。

## Recipe / links
- Repo: https://github.com/tigerless-labs/autoharness（`skills/learn`、hooks、MCP server，零第三方依赖）
- 在 Claude Code 输入框：
  ```
  /plugin marketplace add tigerless-labs/autoharness
  /plugin install autoharness@autoharness
  ```
  然后 `/reload-plugins` 或重启 Claude Code。
- 注意：Xcode 自带的 `/usr/bin/python3` 是 3.9.6，排在 PATH 前面会让所有 hooks 失效。生成的 skill 建议自己过一眼。
- 想「证据够了再批准」可对照 [sumervaid/reflex-tui](https://github.com/sumervaid/reflex-tui)（同类任务在 ≥3 个会话重复才建议成 skill，9★）。

## Why it made the cut
11-10 起列入观察，当时没有公开仓库；本窗介绍帖附上了公开仓库，安装步骤、合并 / 归档机制和限制都写得清楚，社区信号强（万星）。作为「把经验沉淀成 skill」的元工具补收。
