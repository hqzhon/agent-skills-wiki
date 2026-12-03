# dbt Agent Skills（官方）

**Tags:** official, dbt, analytics-engineering, data, skill-pack
**Source:** [@EdgeFillAI](https://x.com/EdgeFillAI/status/2128185033982615672) · 2026-12-03 01:50（Asia/Shanghai）
**Engagement:** 来自盘点帖 32 赞 / 24 收藏；仓库 [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills) 现 777★，Apache-2.0。2026-01-08 建仓，2026-11-06 仍有推送。

## When to use
用编码 agent 写或改 dbt 模型、测试、语义层（MetricFlow）、多项目 Mesh，或把 dbt Core 迁到 dbt v2、排查作业失败时用。技能会按提示自动加载，不是斜杠命令目录。

## What it does
官方 Agent Skills 集合，覆盖：

- Analytics engineering：建/改模型、写测试、探数据源
- Semantic layer：指标、维度、语义模型
- dbt Mesh：跨项目引用与模型治理（contracts / versions / access）
- Platform operations：排障作业失败、配置 dbt MCP
- Migration：从 dbt Core 迁到 dbt v2（通常一次性安装）

## Recipe / links
- Repo: https://github.com/dbt-labs/dbt-agent-skills（777★，Apache-2.0）
- Claude Code：
  ```bash
  /plugin marketplace add dbt-labs/dbt-agent-skills
  /plugin install dbt@dbt-agent-marketplace
  /plugin install dbt-migration@dbt-agent-marketplace
  ```
- 其他客户端可 `npx skills add dbt-labs/dbt-agent-skills --list` 后按需安装。

## Why it made the cut
dbt Labs 官方包，场景清楚，marketplace 与 `npx skills add` 都写在 README。本窗由盘点帖带出，按漏收的官方技能包补上。
