# unslop-godot（Godot 4 断链巡检与副本试跑验证 CLI + MCP + Agent Skill）

**Tags:** gamedev, godot, gdscript, testing, verification, mcp, cli, claude-code, codex, cursor, skill
**Source:** [@QingQ77](https://x.com/QingQ77/status/2134986607132622964) · 2026-12-21 20:17（Asia/Shanghai）
**Engagement:** ❤️7 🔁0 🔖0。仓库 [DeadInternetStudios/unslop-godot](https://github.com/DeadInternetStudios/unslop-godot)（1,349★ / 22 forks，MIT）。

## When to use
用 Claude Code、Codex、Cursor 或 GitHub Actions 开发 Godot 4 游戏，频繁遇到 AI 改完 GDScript 或场景节点后「口头说修好了，实际一运行就断链/报错」时加载。

## What it does
- **静态断链与场景一致性检查**：自动扫描 Godot 4 项目中损坏的 GDScript 引用与场景信号/节点连接，在玩家碰到前提前拦截。
- **在隔离副本中真实试跑修复**：将 CLI、MCP Server 与 Agent Skill 打包在一起，要求 Agent 在游戏副本里实际按 Play 跑通验证，避免“靠猜交差”。
- **多宿主与 CI 接入**：支持 Codex、Claude Code、Cursor 以及 GitHub Actions 自动化门禁（需 Node ≥ 20）。

## Recipe / links
- Repo: https://github.com/DeadInternetStudios/unslop-godot（1,349★ / 22 forks，MIT）

## Why it made the cut
1,349★ 高热开源项目，与同作者的 `100x-engineer-skill` 思路一脉相承，针对 Godot 4 场景与脚本断链问题提供可运行的 CLI + MCP + Skill 闭环验收。
