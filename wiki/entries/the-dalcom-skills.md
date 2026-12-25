# The-Dalcom-Skills（将 321 个技能按工作域打进 20 个跨 CLI 插件的软件工厂技能库）

**Tags:** software-factory, plugins, marketplace, claude-code, codex, multi-agent, skill-pack
**Source:** [@fngly343149](https://x.com/fngly343149/status/2135626320445112335) · 2026-12-23 14:39（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [gosuda/The-Dalcom-Skills](https://github.com/gosuda/The-Dalcom-Skills)（帖文提及约 947★，v3.0.0）。

## When to use
同时使用 Claude Code、Codex 等多个 CLI Coding Agent，希望有一套按工作域分包、有明确不变量/约束与发布前证据核查的“软件工厂”级插件技能库，而不是在各家市场零散拼装同一套技能时使用。

## What it does
- **321 个技能 → 20 个工作域插件**：按研发工作域模块化分组（如 `dstack-core`、`dstack-code`），先选领域再装插件，免去在扁平大目录里逐条翻找。
- **单一事实源、多 CLI 清单复用**：9 份面向不同 Agent CLI 的插件清单共同指向同一棵 `plugins/` 下的 `SKILL.md` 源树，避免多端重复维护与版本漂移。
- **强约束软件工厂理念**：强调先固定不变量与约束、每次聚焦单一改动、发布前先检查验证证据。

## Recipe / links
- Repo: https://github.com/gosuda/The-Dalcom-Skills
- Claude Code 插件市场安装：
  ```bash
  claude plugin marketplace add gosuda/The-Dalcom-Skills
  claude plugin install dstack-core@dstack
  claude plugin install dstack-code@dstack
  claude plugin list
  ```

## Why it made the cut
既有高社区认可度（~947★、迭代至 v3.0.0），又在架构上示范了“一份 `SKILL.md` 源树 + 多 CLI 插件清单”的工程化打包范式，非常适合多 Agent 重度开发者。
