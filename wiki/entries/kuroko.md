# kuroko（本地优先零明文凭证库与隔离浏览器运行时 CLI + SKILL.md）

**Tags:** browser-automation, security, secrets, cli, multi-agent, claude-code, codex, deepseek, mit, skill
**Source:** [@9U58nYrVzG38231](https://x.com/9U58nYrVzG38231/status/2136006403626029162) · 2026-12-24 15:49（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [sh2001sh/kuroko](https://github.com/sh2001sh/kuroko)（v1.0，MIT，npm `kuroko-cli`）。

## When to use
想让 Claude Code、OpenAI Codex、DeepSeek Harness 等 Coding Agent 操作已登录网页，但绝不想把账号密码或 TOTP 明文暴露给模型上下文、也不想多个 Agent 并行操作浏览器时互相打架时使用。

## What it does
- **零明文盲填与权限隔离**：密码与 TOTP 仅保存在本机凭证库并由本地运行时盲填，Agent 只拿到隔离后的已登录会话句柄，拿不到明文密钥。
- **6 个 AI 原生 CLI 原语 + `SKILL.md`（Zero MCP）**：
  - `kuroko read <url>`：一次性 Readability Markdown 抓取并自动脱敏（未登录公开页可路由至轻量 Lightpanda 或 Chromium AI Lite）。
  - `kuroko session <open|list|snap|read|close>`：按标签页租约隔离（`sess_<id>` + 增量 `--diff` / `--compact` 快照），支持多 Agent 并发共用配置而不互相覆盖状态。
  - `kuroko exec <sess_id> --plan '[...]'`：批量执行多步计划，减少单步点击往返。
- **官方多端技能同步与本地控制塔**：`kuroko connect --sync` 一键同步 `SKILL.md` 到 Claude Code、Codex、DeepSeek Harness 及 `~/.agents`；`kuroko ui` 提供本机 `127.0.0.1` 可视化控制面。

## Recipe / links
- Repo: https://github.com/sh2001sh/kuroko
- npm: `npm install -g kuroko-cli && kuroko init && kuroko connect --sync`

## Why it made the cut
直击个人 Agent 浏览器自动化的核心安全边界（给已登录会话、不给密码），用「极简 CLI 原语 + 自动同步 `SKILL.md`」替代重型 MCP，工程完成度高（Node 22+、CI、MIT）。
