# EdgeOne Makers Skills（腾讯云 EdgeOne Makers 官方全栈开发与秒级部署 Skill）

**Tags:** official, tencent, edgeone, deployment, serverless, edge-functions, fullstack, claude-code, codex, cursor, skill
**Source:** [@bozhou_ai](https://x.com/bozhou_ai/status/2135757922554528234) · 2026-12-23 23:22（Asia/Shanghai）
**Engagement:** ❤️70 🔁5 🔖23。仓库 [TencentEdgeOne/edgeone-makers-tools](https://github.com/TencentEdgeOne/edgeone-makers-tools)（MIT）。

## When to use
在 Codex、Claude Code、Cursor 或 CodeBuddy 中写完静态站、全栈 Web 应用或 AI Agent 项目后，希望在同一对话内直接一键部署到公网预览（静态页支持免登录 1 小时临时公网链接，可认领保存），或需要按 EdgeOne Makers 规范开发云函数/边缘函数/PostgreSQL/KV 及迁移 Vercel 应用时使用。

## What it does
- **单入口路由设计**：安装后仅注册 1 个 `edgeone-makers-tools` skill，由顶层 `SKILL.md` 按任务路由按需加载 `references/` 下的子技能（不占满 skill 列表与上下文）。
- **免登录秒级静态预览**：配合 `@edgeone/makers` CLI，静态页无需先注册即可推至国际站获取公网预览链接（社区实测部署耗时约 25 秒，默认 1 小时有效，可点击认领链接保留至账号）。
- **全栈与 Agent 覆盖**：内置 Web 框架适配（Next.js/Nuxt/Astro/SvelteKit/Vite 等）、AI Agent 开发（DeepAgents/LangGraph/Claude SDK/OpenAI Agents/CrewAI）、边缘函数、Node/Go/Python 云函数、KV、PostgreSQL 与 Vercel 迁移指南。

## Recipe / links
- Repo: https://github.com/TencentEdgeOne/edgeone-makers-tools
- SKILL.md: https://raw.githubusercontent.com/TencentEdgeOne/edgeone-makers-tools/main/SKILL.md
- 接入配置指南：https://edgeone.ai/agent-setup
- 安装命令：
  ```bash
  npx skills add TencentEdgeOne/edgeone-makers-tools
  ```

## Why it made the cut
大厂官方维护的 MIT 协议全栈部署 Skill，采用「单路由 + 按需加载 references」的优秀结构，且在中文开发者实测中反响热烈（❤️70 🔖23），免登录 25 秒发静态预览非常顺手。
