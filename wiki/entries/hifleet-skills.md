# HiFleet Skills（海事与航运综合 Agent Skill）

**Tags:** maritime, shipping, ais, logistics, api, zh, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2134906716928278601) · 2026-12-21 15:00（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖0。仓库 [charleiWang/hifleet-skills](https://github.com/charleiWang/hifleet-skills)（依赖 `HIFLEET_API_KEY`，对应 `skills.hifleet.com`）。

## When to use
做海事航运查询、国际物流追踪、船舶合规/制裁排查、港口拥堵与班轮船期分析时加载。

## What it does
一份 23KB 的结构化海事领域 `SKILL.md`（v0.3.21），配合 `references/skills_index.md`、`FIRST_SETUP.md` 与 `SECURITY.md`，覆盖 15+ 海事数据场景：
- 船位与 AIS 实时追踪、船舶档案、轨迹/航程/航次查询
- 事故事件、国际制裁核查、海事处罚与 PSC（港口国监督）记录
- 区域通航、港口信息、公开船货盘、港距排序、班轮船期、航线、海事气象与船队管理

## Recipe / links
- 仓库：https://github.com/charleiWang/hifleet-skills
- 官网：https://skills.hifleet.com
- 配置前置：需设置环境变量 `HIFLEET_API_KEY`，首次接入按 `SKILL.md`、`FIRST_SETUP.md` 与 `SECURITY.md` 检查依赖与鉴权。

## Why included
少见的垂直行业生产级海事数据技能，字段与安全审核元信息（`requiredEnv` / `homepage` / `source` / `SECURITY.md`）规范完整，适合供应链与航运合规 Agent 场景。
