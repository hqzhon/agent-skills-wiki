# agentdiet（编程 Agent 启动上下文膨胀审计与可逆瘦身工具 + Skill）

**Tags:** context-engineering, token-efficiency, audit, mcp, claude-code, codex, cursor, gemini-cli, opencode, skill
**Source:** [@TolotraRktndrvn](https://x.com/TolotraRktndrvn/status/2135014192696455336) · 2026-12-21 22:07（Asia/Shanghai）
**Engagement:** 作者发布帖 ❤️0 🔁0 🔖0。仓库 [rktdev/agentdiet](https://github.com/rktdev/agentdiet)（0★，MIT，2026-12-20 建库）。

## When to use
当你在 Claude Code、Codex CLI、Cursor、Gemini CLI 或 OpenCode 里装了大量 MCP Server、Skills 与规则文件，每次开新对话还没发 Prompt 就吃掉数万 Token，想本地审计并安全裁剪无用配置时加载。

## What it does
- **100% 本地审计**：直接读取磁盘配置文件，不启动 MCP Server、无网络请求、无遥测。
- **区分实测与估算**：基于本地 tokenizer 精确计量文件类上下文 Token，MCP 工具 Schema 估算值一律标 `~`。
- **识别死配置与重复加载**：对照本地会话日志找出长期未使用的 MCP / Skills 与被重复加载的指令文件。
- **默认 dry-run + 可逆回滚**：不加 `--apply` 不写盘；每次裁剪均附 SHA-256 校验备份，可用 `agentdiet restore --latest` 逐字节恢复。

## Recipe / links
- Repo: https://github.com/rktdev/agentdiet（MIT）
- Install Skill: `npx skills add rktdev/agentdiet`

## Why it made the cut
切中多 Agent 宿主启动上下文膨胀的真实痛点，具备可验证的开源代码、SHA-256 可逆备份机制与标准 `npx skills add` 安装入口。
