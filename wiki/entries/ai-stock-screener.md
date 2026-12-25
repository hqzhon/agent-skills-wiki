# ai-stock-screener（面向 2,500 只美股的 YAML 因子选股 MCP + Agent Skill）

**Tags:** finance, stocks, screener, quant, yaml, mcp, python, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2135694859130573086) · 2026-12-23 19:11（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [yyexee/ai-stock-screener](https://github.com/yyexee/ai-stock-screener)（帖文提及约 416★）。

## When to use
希望在 Claude Code、Codex 等 AI Agent 中直接按基本面因子（PE、PB、行业、综合得分等）筛选美股标的，而不想购买昂贵数据商账号或编写几百行拉数脚本时使用。

## What it does
- **零数据商依赖**：仅 4 个核心 Python 依赖，直接覆盖约 2,500 只美股标的筛选。
- **YAML 因子策略**：用声明式 YAML 定义多因子权重与过滤条件，输出包含 `final_score`、`pe_ratio`、`pb_ratio`、`industry` 等可直接入自选股表的结构化列。
- **MCP + Agent Skill 双形态**：既可作为 MCP Server 挂载，也提供 Agent Skill，让 Agent 按自然语言请求（如“筛选 PE<20 的工业股”）直接执行选股。

## Recipe / links
- Repo: https://github.com/yyexee/ai-stock-screener
- 安装：
  ```bash
  pip install ai-stock-screener
  ```

## Why it made the cut
把繁琐的美股量化初筛收敛到单份 YAML + 轻量 CLI/MCP/Skill，开箱即用且依赖极简，适合作为金融研究型 Agent 的标准选股模块。
