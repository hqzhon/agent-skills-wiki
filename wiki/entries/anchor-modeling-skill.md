# Anchor Modeling Skill（数据库 Anchor Modeling 全生命周期建模与时态 DDL 生成）

**Tags:** database, data-modeling, sql, anchor-modeling, temporal, ddl, postgresql, snowflake, mit, skill
**Source:** [@Ldataengineer](https://x.com/Ldataengineer/status/2136282871060910231) · 2026-12-25 10:08（Asia/Shanghai）
**Engagement:** ❤️1。仓库 [roenbaeck/anchor-modeling-skill](https://github.com/roenbaeck/anchor-modeling-skill)（MIT）。

## When to use
需要用 Anchor Modeling 方法论做高扩展性、可追溯时态（uni-/bi-/concurrent-reliance-temporal）数据库建模、从旧库逆向建模型或生成多数据库 DDL 与增量加载脚本时使用。

## What it does
- **全生命周期覆盖**：支持从现有数据库或文件逆向工程出 Anchor 模型，或通过自然语言句子与业务实例（而非晦涩图表）与用户共同设计模型。
- **多方言时态 DDL 生成**：生成 knots、anchors、nexuses、attributes、ties、perspectives 与 triggers，内置生成器覆盖 SQL Server、Snowflake、PostgreSQL、Vertica、BigQuery、Oracle、StarRocks，也可手工生成其他数据库的单时态模型。
- **演进与运维支持**：覆盖幂等增量加载、批次优雅回滚、通过 perspectives 查询、无改表扩展与模型解释。

## Recipe / links
- Repo: https://github.com/roenbaeck/anchor-modeling-skill
- Methodology: https://www.anchormodeling.com/
- Install: 按仓库 README 将 `SKILL.md` 安装到任意兼容 Agent Skills 标准的客户端

## Why it made the cut
由 Anchor Modeling 社区核心维护者发布的垂直领域硬核技能，覆盖逆向、领域对话设计、多数据库时态 DDL 与幂等加载回滚全链路。
