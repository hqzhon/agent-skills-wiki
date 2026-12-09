# FastAPI Skill（FastAPI 官方：随版本同步的 FastAPI 最佳实践技能）

**Tags:** official, fastapi, python, web-api, pydantic, sse, dependencies, backend, skill, library-skills
**Source:** [@bmegan_](https://x.com/bmegan_/status/2130453119771484457) · 2026-12-09 08:03（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；技能位于 [fastapi/fastapi](https://github.com/fastapi/fastapi) 仓库 `fastapi/.agents/skills/fastapi/`（仓库 105,376★，MIT）；安装工具 [tiangolo/library-skills](https://github.com/tiangolo/library-skills) 861★，MIT。

## When to use
用 AI 编码助手写或改 FastAPI 项目时：路径操作与路由、Pydantic 模型、依赖注入、流式响应（JSON Lines、SSE、字节流）、参数模型、请求体大小限制、OpenTelemetry、托管前端静态资源、从 OpenAPI 生成客户端 SDK 等。希望 agent 用的是与当前安装版本一致的官方写法，而不是过时的网上示例。

## What it does
- FastAPI 官方技能，随 FastAPI 包一起发布（`fastapi/.agents/skills/fastapi/SKILL.md` + `references/`），版本与安装的 FastAPI 一致。
- SKILL.md 的快速参考列出推荐写法，例如：依赖注入用 `Annotated[..., Depends(...)]`；SSE 用 `response_class=EventSourceResponse` 配合 `yield`；优先用返回类型声明响应模型；用 `app.frontend()` / `router.frontend()` 托管前端构建产物；OpenTelemetry 用 FastAPI 原生追踪 / 指标 / 日志。
- `references/` 下按主题拆分：dependencies、responses、streaming、parameter-models、path-operations、pydantic、fastapi-cloud、other-tools。

## Recipe / links
- 技能源码：https://github.com/fastapi/fastapi/tree/master/fastapi/.agents/skills/fastapi
- 安装（介绍帖）：在项目目录运行 `uvx library-skills install --skill fastapi --yes --claude`，装进 `.claude/skills` 和 `.agents/skills`
- `uvx library-skills`（不带参数）会扫描项目依赖，列出各库自带技能的安装状态，并以相对符号链接安装，库升级时技能随之更新（文档：https://library-skills.io）

## Why it made the cut
FastAPI 官方维护、MIT，技能随库版本同步，参考文档按主题拆分，符合「具体配方 + 清晰场景 + 可验证材料」。介绍帖本身无互动，收录依据是官方仓库与文档。
