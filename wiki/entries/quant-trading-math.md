# Quant Trading Math（量化交易数学：10 个层级、50 个公式与经测试的 Python 函数，Agent Skill + MCP）

**Tags:** quant, trading, math, statistics, risk, backtesting, mcp, education, chinese, skill
**Source:** [@wangdada769](https://x.com/wangdada769/status/2131394573553594685) · 2026-12-11 22:24（Asia/Shanghai）
**Engagement:** 介绍帖 124 赞 / 184 收藏；仓库 [51bodila/quant-trading-math](https://github.com/51bodila/quant-trading-math) 3,775★，MIT。2026-12-09 建仓。

## When to use
让 agent 搭建、检查或解释交易系统时用：仓位、风险、回测统计、期权定价、执行成本、市场状态识别等，避免模型心算公式或误判夏普是否显著。也可用于量化面试辅导。

## What it does
- 规则是不心算：接入 `quant-math` MCP 时调用同名工具，否则从 Python 包 `qtmath`（只依赖 numpy + scipy）导入函数计算。
- 10 个层级：概率、统计、线性代数、微积分与优化、时间序列、随机微积分、衍生品、组合与风险、微观结构与执行、研究与机器学习。
- 每个数字都要注明产生它的函数；每层有说明页。
- 辅导模式用 `data/tutor-prompt.txt`：逐层教学、提问、按步骤批改。
- 技能注明仅供教育，不构成投资建议。

## Recipe / links
- Repo: https://github.com/51bodila/quant-trading-math
- 技能文件：[`skills/quant-trading-math/SKILL.md`](https://github.com/51bodila/quant-trading-math/blob/main/skills/quant-trading-math/SKILL.md)

## Why it made the cut
SKILL.md 有明确规则和分层路由，函数与测试在仓库可核对，3,775★、MIT。仓库描述写 148 个函数，介绍帖写 152 个，以仓库为准。
