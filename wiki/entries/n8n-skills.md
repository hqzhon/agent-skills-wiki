# n8n Skills（14 个工作流技能 + 路由）

**Tags:** n8n, automation, mcp, workflow, skill-pack
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128089528543928830) · 2026-12-02 19:30（Asia/Shanghai）
**Engagement:** 出现在技能盘点中（该帖 0 赞 / 3 收藏）· [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) · MIT · 6,749★

## When to use
要用 Claude Code 等 agent 编写、校验或修复 n8n 工作流（表达式、节点配置、报错循环、子工作流、自托管）的时候。需要先装好 [n8n-mcp](https://github.com/czlonkowski/n8n-mcp)。

## What it does
14 个互补技能，外加常驻路由技能和 hooks 约束层，教 agent 正确使用 n8n-mcp、写 `{{ }}` 表达式、套用实战工作流模式、解读校验错误、按操作配置节点，并覆盖 JS/Python Code 节点、二进制数据、子工作流、AI Agent 节点、多实例和自托管部署。作者是 n8n-mcp 维护者；README 里同时有作者咨询服务入口，技能包本身是 MIT 开源。

## Recipe / links
- 仓库：https://github.com/czlonkowski/n8n-skills （MIT，6,749★；2026-11-18 仍有推送）
- 前置：[n8n-mcp](https://github.com/czlonkowski/n8n-mcp)（建议 2.97.0+）并配置 `.mcp.json`
- Claude Code（推荐）：`/plugin install czlonkowski/n8n-skills`，或 `/plugin marketplace add czlonkowski/n8n-skills` 后再安装 `n8n-mcp-skills`
- 也可以把 `skills/` 拷到 `~/.claude/skills/`，或从 [Releases](https://github.com/czlonkowski/n8n-skills/releases/latest) 下载 `.skill` 文件上传到 Claude.ai / ChatGPT

## Why it made the cut
可加载技能包完整、安装路径清楚、星数高，和配套 MCP 的关系写得很明白。本窗来自盘点帖，不是第一方发布，但仓库可独立复核；写工作流仍应人工确认会改动生产环境的步骤。
