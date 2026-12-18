# CozyClay Agent Skills（浏览器 3D 预演与 AI 视频运镜/站位编排技能 + MCP）

**Tags:** video, 3d, previs, camera, mcp, plugin, skill
**Source:** [@sandmrk](https://x.com/sandmrk/status/2133784787001475532) · 2026-12-18 12:41（Asia/Shanghai）
**Engagement:** ❤️4 🔁0 🔖2。仓库 [HaD0Yun/CozyClay](https://github.com/HaD0Yun/CozyClay)（AGPL-3.0-or-later）。

## When to use
做 AI 视频生成时不想靠纯文字提示词反复「抽卡」试运镜与人物站位，希望让编码 Agent 直接操控浏览器里的 3D 预演舞台，先定好机位、走位和切镜再导出参考给视频模型。

## What it does
- 仓库内置跨宿主插件市场（`.agents/plugins/marketplace.json`）与 `plugins/cozyclay` 清单，覆盖浏览器 3D 预演（blocking / posing / cameras / cuts）和通过 MCP 驱动 CozyClay 场景
- 附带 `.mcp.json`，通过 `npx -y cozyclay mcp` 连接 Claude Desktop、Claude Code、Cursor 等 MCP 客户端，Agent 可实时编辑正在打开的 3D 舞台
- 无需独立显卡或下载大模型，浏览器内即可运行并导出空间参考

## Recipe / links
- 仓库：https://github.com/HaD0Yun/CozyClay
- Claude Code / Codex 插件安装：`/plugin install cozyclay --marketplace HaD0Yun/CozyClay`
- MCP 启动：`npx -y cozyclay mcp`（详见仓库 `INSTALL_FOR_AGENTS.md` 与 `mcp/README.md`）

## Why it made the cut
满足 ①②③：有明确视频预演痛点场景、内置可验证的 Agent 插件与 MCP 协议文档，非纯前端玩具。
