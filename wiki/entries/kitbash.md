# kitbash（写代码前先查 GitHub 存活库：复用、改造还是自写）

**Tags:** github, research, code-reuse, architecture, mcp, claude-code, plugin, gpl-2.0, skill
**Source:** [@ravixalgorithm](https://x.com/ravixalgorithm/status/2135840080321458200) · 2026-12-24 04:48（Asia/Shanghai）
**Engagement:** ❤️1 🔖1。仓库 [Open-Dev-Society/kitbash](https://github.com/Open-Dev-Society/kitbash)（GPL-2.0）。

## When to use
准备让 Coding Agent 从零实现新功能或子系统前，希望它先查清楚 GitHub 上是否已有成熟且活跃维护的开源轮子，再决定直接依赖、局部改造还是自己写时使用。

## What it does
- **构想拆解与实库检索**：针对你的产品或模块想法，通过 GitHub API 实时检索现成开源实现，而不是靠模型过期记忆编造包名。
- **存活度校验**：对候选仓库做在线核验，过滤死链、归档或幻觉仓库。
- **三分法决策建议**：输出清晰的「Reuse（直接复用）/ Adapt（改造适配）/ Write（自行编写）」建议，同时以 MCP Server、Claude Code Plugin 与 Agent Skill 三种形态提供接入。

## Recipe / links
- Repo: https://github.com/Open-Dev-Society/kitbash
- skills.sh listing: https://skills.sh/open-dev-society/kitbash/kitbash

## Why it made the cut
直击 AI 编程助手高频“手搓轮子”的工程痛点，把立项前的开源调研与仓库存活核验封装成了可复用的 MCP + Claude Code 插件 + Agent Skill。
