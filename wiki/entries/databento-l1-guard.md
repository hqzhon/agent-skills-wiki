# Databento L1 Guard（金融行情请求费用预检与 L1 排障 Skill）

**Tags:** finance, market-data, databento, cost-guard, support, python, preflight, skill
**Source:** [@ClaireV700](https://x.com/ClaireV700/status/2136054693910749259) · 2026-12-24 19:01（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [datureezy/DatabentoSkills](https://github.com/datureezy/DatabentoSkills)。

## When to use
用 Coding Agent 编写或排查 Databento 金融行情拉取脚本前，需要预估历史数据费用、避免误拉价差合约（spreads）或因数据集字段差异误判“丢成交”，以及需要对比本地 Live 与 Historical DBN 抓包并起草脱敏工单时使用。

## What it does
- **严格只读安全护栏**：`SKILL.md` 明确禁止在技能流程内自动拉取付费行情、提交任务、开通订阅或外发支持包；任何可能计费的 Historical 请求或循环请求必须先跑 `scripts/preflight.py` 报价。
- **高频坑点自查矩阵**（`references/dataset_gotchas.md`）：覆盖 `ES.FUT` 父符号同时包含 outright（`F`）与 spread（`S`）、`OPRA.PILLAR` 上报 `side=N` 导致按 `B` 过滤丢数据、`EQUS.MINI` 拒绝 `status` schema 等典型 L1 问题。
- **脱敏 L2 升级简报**：仅当健康的 Live 抓包在重叠区间内确实缺少已定稿 Historical 事件时，才输出去敏感信息的 L2 排障简报。

## Recipe / links
- Repo: https://github.com/datureezy/DatabentoSkills
- SKILL.md: https://github.com/datureezy/DatabentoSkills/blob/main/SKILL.md

## Why it made the cut
很好的「高成本 API 预检 + 支持工单前置分流」垂直 Skill 范式：把计费护栏、数据集踩坑文档与 Python 预检脚本打包在一起，直接防住 Agent 乱花钱和误报故障。
