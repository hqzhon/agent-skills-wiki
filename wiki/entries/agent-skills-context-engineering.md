# Agent Skills for Context Engineering（上下文工程技能集）

**Tags:** context-engineering, agents, multi-agent, memory, evaluation, harness, skill-pack, claude-code-plugin
**Source:** [@huangcheng943](https://x.com/huangcheng943/status/2130158150980710535) · 2026-12-08 12:30（Asia/Shanghai）；同作者 10:00 另有 context-fundamentals 介绍帖
**Engagement:** 介绍帖互动少（3 赞）；仓库 [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) 约 18.5k★ / 1.5k forks，MIT。

## When to use
构建、优化或排查 agent 系统时：上下文窗口怎么分配、长会话退化（lost-in-middle、上下文污染）、会话交接压缩、多 agent 架构、工具设计、记忆层、评测与长程 harness。偏方法论与模式参考，不是给聊天自动加永久记忆的插件。

## What it does
- 约 20+ 个技能按场景激活：context-fundamentals / degradation / compression / optimization、filesystem-context、memory-systems、multi-agent-patterns、tool-design、evaluation / advanced-evaluation、harness-engineering、long-horizon-prompting、self-improvement-loops、instruction-surface-security 等。
- 根 SKILL.md 是技能地图，说明各技能何时激活；示例目录含 book-sft-pipeline、digital-brain 等完整示例。
- 示例脚本用 Python 伪代码表达概念，不绑定特定依赖。

## Recipe / links
- Repo: https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering（MIT）
- Claude Code：`/plugin marketplace add muratcankoylan/Agent-Skills-for-Context-Engineering` 然后 `/plugin install context-engineering@context-engineering-marketplace`
- skills CLI（单个技能，需 Node.js 22.20+）：`npx skills add muratcankoylan/Agent-Skills-for-Context-Engineering --skill context-compression`

## Why it made the cut
高星（约 18.5k）且持续维护的成套上下文工程技能，每个技能有清楚的「何时激活」表；中文帖给出了 Codex 安装命令和边界说明（不是自动扩容记忆）。
