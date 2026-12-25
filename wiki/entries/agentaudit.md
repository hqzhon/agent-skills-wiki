# agentaudit（打开陌生代码仓前的安全预检：自动任务、git hooks、MCP 与 Agent 权限审计）

**Tags:** security, audit, repo-scan, vscode, cursor, mcp, git-hooks, cli, mit, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2136269412269433304) · 2026-12-25 09:14（Asia/Shanghai）
**Engagement:** ❤️1 🔖1。仓库 [abdelrahmanwesamgad/agentaudit](https://github.com/abdelrahmanwesamgad/agentaudit)（MIT）。

## When to use
把未知 GitHub 仓库 clone 到本地、准备在 VS Code / Cursor 或 AI 编程 Agent 中打开前，先不执行任何代码就静态排查隐藏自动任务与高危配置时使用。

## What it does
- **不执行即预检**：静态读取仓库内的隐藏自动运行任务（如打开目录即触发的 VS Code task、伪装成字体文件的脚本）、git hooks、MCP Server 配置与 Agent 权限文件，列出它们实际会做什么。
- **本地环境自查**：除扫描外部仓库外，还可审计本机环境里暴露的密钥、全放行权限规则与未锁定版本的 MCP Server。
- **跨平台 CLI 交付**：支持 Homebrew 一键安装及带校验和验证的独立二进制安装。

## Recipe / links
- Repo: https://github.com/abdelrahmanwesamgad/agentaudit
- Install: `brew install abdelrahmanwesamgad/tap/agentaudit`

## Why it made the cut
有真实公开样本研究背书（287 个带 folder-open 任务的公开仓中检出 51 个伪装字体脚本），直击 AI 编程时代「clone 后一打开就中招」的高频风险。
