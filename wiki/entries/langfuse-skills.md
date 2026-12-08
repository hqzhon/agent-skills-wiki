# Langfuse Skills（官方：追踪 / 提示管理 / 评测）

**Tags:** llm-observability, tracing, evaluation, prompt-management, langfuse, official, cursor-plugin, skill
**Source:** [@shao__meng](https://x.com/shao__meng/status/2130122509261644188) · 2026-12-08 10:09（Asia/Shanghai）（Langfuse 团队 evals 入门建议的转述，附技能仓库）
**Engagement:** 源帖 9 赞 / 8 收藏；仓库 [langfuse/skills](https://github.com/langfuse/skills) 353★ / 47 forks，MIT，12-07 仍有推送。

## When to use
给项目接 Langfuse 追踪、审计现有埋点、管理 / 迁移提示词、建数据集与跑实验、配评测器和 CI 实验门禁，或从 LangSmith / Arize / Braintrust 等迁到 Langfuse 时用。需要 Langfuse 账号（云或自托管）和 API key。

## What it does
- `langfuse` 技能：先查最新文档再动手（不凭记忆写代码），数据读写默认走 `@langfuse/cli`，按用例读对应参考（埋点、提示迁移、trace 排查、v4 迁移准备等）；allowed-tools 限定为 langfuse.com 文档和 CLI 只读类命令。
- `migrate-to-langfuse` 技能：先访谈范围，再处理实时追踪切换和历史 trace、数据集、提示、评测器的迁移。

## Recipe / links
- Repo: https://github.com/langfuse/skills（MIT）
- Cursor：`/add-plugin langfuse`
- skills CLI：`npx skills add langfuse/skills --skill "langfuse"`
- 环境变量：`LANGFUSE_PUBLIC_KEY`、`LANGFUSE_SECRET_KEY`、`LANGFUSE_BASE_URL`

## Why it made the cut
厂商官方维护，两个技能场景明确、步骤具体（文档优先 + CLI + 分用例参考），多种安装方式。此前只见过转述帖未收；本窗源帖直接附仓库，补收。
