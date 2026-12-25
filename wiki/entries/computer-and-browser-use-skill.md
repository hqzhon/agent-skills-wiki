# computer-and-browser-use-skill

**Tags:** browser-automation, computer-use, mcp, macos, chrome, token-efficiency, skill
**Source:** [@eatliftcodenap](https://x.com/eatliftcodenap/status/2134914114040582305) · 2026-12-21 15:29（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [SiluPanda/computer-and-browser-use-skill](https://github.com/SiluPanda/computer-and-browser-use-skill)（MIT）。

## When to use
使用 `cua-driver` MCP Server 做浏览器或 macOS 原生桌面 UI 自动化时加载——避免每轮加载冗长的工具 schema，减少上下文 Token 消耗并绕开常见点击/焦点坑。

## What it does
- **紧凑工具 Schema**：用一份精简 `SKILL.md` 替代全量 MCP 描述，在 UI 自动化任务开始时一次性读入。
- **快路径 Playbooks**：覆盖常见网页与桌面操作的最短路径步骤。
- **macOS / Chrome 护栏**：内置窗口焦点、权限与 Chrome 交互的防踩坑约束。

## Recipe / links
- 仓库：https://github.com/SiluPanda/computer-and-browser-use-skill
- 安装：
```bash
npx skills add SiluPanda/computer-and-browser-use-skill
```
或手动复制 `skills/computer-and-browser-use/SKILL.md` 至 `.agents/skills/computer-and-browser-use/` 或 `~/.gemini/config/skills/computer-and-browser-use/`。

## Why included
MIT 开源、支持 `npx skills add` 一键安装，展示了「用紧凑 `SKILL.md` 压缩重型 MCP 工具描述并固化平台护栏」的典型高性价比写法。
