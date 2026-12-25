# Reverse API Engineer（录制浏览器 HAR 流量自动逆向生成强类型 API 客户端的 Agent Skill）

**Tags:** api, reverse-engineering, har, scraping, playwright, chrome-mcp, cli, python, typescript, claude-code, codex, cursor, mit, skill
**Source:** [@ArthurLiu0725](https://x.com/ArthurLiu0725/status/2136525909125464527) · 2026-12-26 02:14（Asia/Shanghai）；同期传播 [@SICTWen](https://x.com/SICTWen/status/2136472761401036950)
**Engagement:** 仓库 [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)（11k★，MIT）。

## When to use
需要把没有公开 API 的网站数据接入自动化脚本或服务，不想手工在 Chrome DevTools Network 面板逐条翻请求、复制 cURL 和拼接鉴权/分页代码时使用。

## What it does
- **浏览器流量录制 + 自动逆向**：支持手动操作浏览器或由 Agent 通过 Chrome MCP / Playwright MCP / `agent-browser` 自动浏览目标网站，捕获真实网络请求为 HAR 文件。
- **多语言强类型客户端直出**：根据捕获的真实接口、请求头与分页逻辑，自动生成 Python、JavaScript、TypeScript、Go、Java、C#、PHP、Ruby、C 或 PowerShell 的可用 API 客户端、`README.md` 与示例脚本。
- **CLI + Agent Skill 双形态**：既可作为命令行工具（`uv tool install reverse-api-engineer`）独立运行，也可一键安装为 Claude Code / Codex / Cursor / OpenCode 技能直接对话调用。
- **安全边界提醒**：录制的 HAR 文件可能包含登录态 Cookie 与 Token，切勿随手上传或提交到公开仓库；依赖暂不支持 Intel macOS 与 32 位 Windows。

## Recipe / links
- Repo: https://github.com/kalil0321/reverse-api-engineer
- Install Skill:
  ```bash
  npx skills add kalil0321/reverse-api-engineer
  ```
- Install CLI: `uv tool install reverse-api-engineer`

## Why it made the cut
11k★ MIT 开源高信号项目，直接把繁琐的 F12 抓包逆向工程封装成标准化 `npx skills add` 技能，工程实用性与可验证度极高。
