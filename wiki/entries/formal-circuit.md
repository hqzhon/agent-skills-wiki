# formal-circuit（Slack Circuit / Kotlin Compose 呈现层有限状态模型检查 + SKILL.md）

**Tags:** kotlin, jetpack-compose, slack-circuit, formal-verification, tla-plus, testing, skill
**Source:** [@wiyarmir](https://x.com/wiyarmir/status/2135321056969646478) · 2026-12-22 18:26（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [wiyarmir/formal-circuit](https://github.com/wiyarmir/formal-circuit)（1★ / 0 forks）。

## When to use
开发基于 Jetpack Compose + Slack Circuit（或 Molecule、Arrow `Raise`/`Either`）的 Kotlin 状态机与 `suspend` 并发逻辑，想让编程 Agent 借助有界模型检查排查竞态与非法交错状态时加载。

## What it does
- **真实 Presenter 有界状态探索**：通过 `CircuitModelChecker` 与 `SuspendModelChecker` 在 Molecule 环境下直接运行真实 `Presenter`，穷举事件与协程交错路径，并附带实验性 TLA+ 模块（`:formal-circuit-tla`）。
- **随库打包 `SKILL.md`**：提供 10 分钟上手指南与面向编程 Agent 的 `SKILL.md`，让 Agent 按规范编写不变式与模型检查用例。

## Recipe / links
- Repo: https://github.com/wiyarmir/formal-circuit（1★ / 0 forks，0.x 实验阶段）

## Why it made the cut
将形式化状态探索引入 Android/Compose Slack Circuit 开发，并直接随仓库打包 `SKILL.md`，填补移动端状态机验证细分空白。
