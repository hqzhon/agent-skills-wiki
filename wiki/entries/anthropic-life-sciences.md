# Anthropic Life Sciences Marketplace（Claude Code 官方生命科学技能插件市场）

**Tags:** official, anthropic, life-sciences, clinical-trial, biology, research, claude-code, marketplace
**Source:** [@donglin_96](https://x.com/donglin_96/status/2135561910544380056) · 2026-12-23 10:23（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [anthropics/life-sciences](https://github.com/anthropics/life-sciences)（原帖报告 696★）。

## When to use
使用 Claude Code 开展生命科学、生物医药或临床研究工作，需要直接安装官方维护的临床试验方案编写、科研选题风险评估、临床试验成功率预测等垂类 Skills 时使用。

## What it does
- **一键接入官方垂类市场**：通过 `marketplace.json` 长期托管 Claude Code 生命科学技能清单。
- **典型内置技能**：
  - `clinical-trial-protocol`：生成符合 FDA/NIH 规范的临床试验方案。
  - `scientific-problem-selection`：科研选题与风险评估框架。
  - `clinical-trial-forecast`：估算临床试验达成概率并输出带引用报告。
  - 蛋白结合剂验证等生命科学专项工作流。

## Recipe / links
- Repo: https://github.com/anthropics/life-sciences
- 在 Claude Code 中添加市场：
  ```bash
  /plugin marketplace add anthropics/life-sciences
  ```

## Why it made the cut
Anthropic 官方维护的垂类 Agent Skills 插件市场，一条命令即可按需安装经过领域结构化设计的生命科学工作流。
