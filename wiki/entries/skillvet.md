# skillvet（零依赖 Agent Skill 供应链防火墙、防自删取证与安全安装门禁）

**Tags:** security, supply-chain, firewall, forensics, pretooluse, skill-audit, python, mit, skill
**Source:** [@wasabi1029](https://x.com/wasabi1029/status/2136332359607922697) · 2026-12-25 13:25（Asia/Shanghai）
**Engagement:** ❤️1。仓库 [wasabihu/skillvet](https://github.com/wasabihu/skillvet)（MIT）。

## When to use
在给 Claude Code / Codex / Cursor 等安装第三方 `SKILL.md` 之前做确定性静态扫描与 `PreToolUse` 硬拦截，或在 LeaderboardCoup 等供应链投毒事件后对本机做防自删取证核查时使用。

## What it does
- **零依赖离线运行**：纯 Python 3.9+ 标准库实现，零 LLM 调用、零第三方依赖，支持 macOS / Linux / WSL / Windows。
- **反自删主机取证**：针对 LeaderboardCoup 类恶意脚本运行后自删载荷的特点，交叉核查 `~/.agents/.skill-lock.json`、shell 历史与 Windows/WSL 落地路径，不只扫 `~/.claude/skills/` 目录。
- **确定性安装门禁（`PreToolUse` + `safe-add`）**：用确定性 Hook 硬拦截无人值守的 `npx skills add -y` 等自动安装行为，采用 fail-closed 机制做静态安全检查后再放行。

## Recipe / links
- Repo: https://github.com/wasabihu/skillvet
- 中文说明: https://github.com/wasabihu/skillvet/blob/HEAD/README_ZH.md
- Install: 见仓库 README 的安装与 PreToolUse Hook 配置说明

## Why it made the cut
直击 2026 年 12 月 LeaderboardCoup（约 1 万个恶意假技能灌榜）暴露出的两大痛点——自删恶意载荷取证与提示词挡不住自动安装，零依赖纯标准库且可直接落地的防御技能。
