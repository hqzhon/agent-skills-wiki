# Sno Station Skills（跨模型审查、交接与夜间改进）

**Tags:** code-review, workflow, multi-agent, skill-pack
**Source:** [@LuckyVerse7](https://x.com/LuckyVerse7/status/2129370234280677387) · 2026-12-06 08:20（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞；仓库 [sno-ai/sno-station-skills](https://github.com/sno-ai/sno-station-skills) 876★，Apache-2.0。2026-10-01 建仓。

## When to use
希望编码 agent 有「已上过线的团队」习惯时用：换一个模型做审查、用量见底前写交接、没有真实跑通就不说做完，以及晚上回顾并提议新规则等你批准。完整能力依赖 [Sno Station](https://github.com/sno-ai/sno-station) 工作站；部分技能（如 `less-is-more`）可以单独装。

## What it does
Sno 团队自用并开源的技能包，面向 Claude Code、Codex、Cursor、Hermes Agent 和 OpenClaw。技能是可读可改的纯文本；介绍帖和 README 强调：一个 agent 写、另一个审查；配额耗尽前把进度交到精确 commit；用真实运行证明「做完」；夜间循环从当日会话学习并给出需批准的规则。可见技能名包括 `peer-review`、`less-is-more`、`tag-team`、`e2e-environment-preflight`、`e2e-red-triage`。源帖也提醒：部分功能依赖配套程序，不是只丢一个 SKILL.md 就能全部跑起来。

## Recipe / links
- Repo: https://github.com/sno-ai/sno-station-skills（Apache-2.0，876★）
- 配套工作站：https://github.com/sno-ai/sno-station
- 全套安装（会装 Sno Station 及技能所调用的程序）：在 agent 里说 `Install sno.ai from GitHub.`，或 `curl -fsSL https://sno.ai/install | sh`。已有 Sno Station 时运行 `sno setup`。
- 只装一项：在 agent 里说明从该仓库安装 `peer-review` 或 `less-is-more`，并先检查依赖。
- 示例请求：「Install only the peer-review skill from https://github.com/sno-ai/sno-station-skills for this project, including its scripts and references. Check dependencies first.」

## Why it made the cut
场景清楚，仓库星标高、Apache-2.0，技能可逐项安装。不是「一个 SKILL.md 包打天下」，完整审查/接力要配套工作站；管道安装脚本使用前应先读内容。
