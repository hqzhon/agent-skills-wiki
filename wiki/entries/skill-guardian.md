# Skill Guardian（安装前安全门控与本机投毒排查 Plugin / Agent Skill）

**Tags:** security, audit, supply-chain, malware, mcp, cursor, claude-code, grok-bot, skill
**Source:** [@pankajlagu](https://x.com/pankajlagu/status/2135472729503723812) · 2026-12-23 04:29（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [krixi-tech/skill-guardian](https://github.com/krixi-tech/skill-guardian)（MIT）。

## When to use
在安装第三方 Agent Skill 或 MCP Server 之前做静态安全审查，或怀疑本机已误装恶意技能（如 2026-12 skills.sh LeaderboardCoup 投毒事件）需要做本地失陷排查时加载。

## What it does
- **安装前静态审查（零执行）**：在安装前审查第三方 Skill 与 MCP Server 的指令和脚本，全程绝不执行被审计的技能。
- **本机失陷检查**：协助排查本机已安装的技能目录与环境是否存在可疑投毒痕迹。
- **多端即用**：提供 Cursor、Claude Code、Agent Skills、Grok Bot 与独立 CLI 安装路径。

## Recipe / links
- Repo: https://github.com/krixi-tech/skill-guardian（MIT）

## Why it made the cut
针对 2026 年 12 月爆发的大规模恶意 Skill 刷榜投毒事件，提供“只读不执行”的安装前安全门控与多客户端原生接入方案。
