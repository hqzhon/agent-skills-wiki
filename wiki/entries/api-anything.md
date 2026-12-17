# API Anything（给没有 API 的网站生成可供 agent 调用的 API）

**Tags:** api, web, mcp, cli, scraping, agents, skill
**Source:** [@KittGao](https://x.com/KittGao/status/2132385892409229445) · 2026-12-14 16:03（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [goodnight000/api-anything](https://github.com/goodnight000/api-anything) 4,457★，MIT。

## When to use
agent 需要从没有公开 API 的网站读取结构化数据，又不想每次都驱动浏览器时用。

## What it does
- 从网站自身前端流量里学一次读取方式，之后通过 MCP、CLI 或代码以 JSON 调用。
- 网站改版后可自行修复；需要点击或输入的页面由配套 agent skill 处理。
- 介绍帖称自带 122 个站点。需要 Node ≥ 22.13。

## Recipe / links
- Repo: https://github.com/goodnight000/api-anything
- 技能文件：[`skills/api-anything/SKILL.md`](https://github.com/goodnight000/api-anything/blob/main/skills/api-anything/SKILL.md)
- 只装技能：`npx skills add goodnight000/api-anything`；Claude Code 插件可同时装技能和 MCP，见 README。

## Why it made the cut
解决的问题具体，有技能文件、MCP 和文档，MIT，社区信号强。使用时注意目标网站条款。
