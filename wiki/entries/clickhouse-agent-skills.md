# ClickHouse Agent Skills（官方）

**Tags:** official, clickhouse, database, analytics, skill-pack
**Source:** [@EdgeFillAI](https://x.com/EdgeFillAI/status/2128185033982615672) · 2026-12-03 01:50（Asia/Shanghai）
**Engagement:** 来自盘点帖 32 赞 / 24 收藏；仓库 [ClickHouse/agent-skills](https://github.com/ClickHouse/agent-skills) 现 581★，Apache-2.0。2026-01-15 建仓，2026-11-24 仍有推送。

## When to use
设计 ClickHouse 表和查询、排障 Node.js 客户端、用 chdb 查文件/DataFrame，或通过 `clickhousectl` 管本地/Cloud 上的 ClickHouse 与 Postgres、把 OpenTelemetry 送进 ClickStack 时用。

## What it does
官方技能包，README 列出的技能包括：

- `clickhouse-best-practices`、`clickhouse-architecture-advisor`
- `clickhouse-js-node-troubleshooting`
- `chdb-datastore`、`chdb-sql`
- `infra-clickhouse`、`infra-postgres`（走 `clickhousectl`）
- `clickstack-otel-collector`

技能按任务自动加载；部分目录另有编译好的 `AGENTS.md` 长指南。

## Recipe / links
- Repo: https://github.com/ClickHouse/agent-skills（581★，Apache-2.0）
- 安装：
  ```bash
  npx skills add clickhouse/agent-skills
  ```
  或 `clickhousectl skills`。

## Why it made the cut
ClickHouse 官方包，8 个可加载技能目录和安装命令都在公开 README 里。本窗由盘点帖带出，按漏收的官方技能包补上。
