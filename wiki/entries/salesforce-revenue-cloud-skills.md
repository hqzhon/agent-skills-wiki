# Revenue Cloud Skills Library（Salesforce Labs：产品 / 定价 / 计费技能）

**Tags:** official, salesforce, revenue-cloud, crm, skill-pack
**Source:** [@deepak_k_rana](https://x.com/deepak_k_rana/status/2129146341817291083) · 2026-12-05 17:30（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞；仓库 [SalesforceLabs/revenue-cloud-foundations](https://github.com/SalesforceLabs/revenue-cloud-foundations) 现 41★ / 13 forks，Apache-2.0（`LICENSE.txt`，Copyright 2026 Salesforce, Inc.）。2026-09 建仓，2026-12-01 仍有推送。Salesforce 官方博客亦有介绍。

## When to use
要让 Cursor、Claude Code、Codex 或 GitHub Copilot 按 Salesforce Revenue Cloud 的对象模型、产品目录、定价、报价、计费、用量和资产生命周期来**配置或排查**时用。可以先只读仓库里的指南和参考，不必连组织；要跑脚本或改 org，需要带 Revenue Cloud 许可和相应权限的环境（scratch org 还需要 Dev Hub）。

不要单独拷走某一个技能文件夹：技能会引用仓库其他位置的文档、脚本和数据集。

## What it does
技能正文在 [`.cursor/skills/`](https://github.com/SalesforceLabs/revenue-cloud-foundations/blob/main/.cursor/skills/README.md)（历史路径，并不绑死 Cursor），并通过 `.agents/skills`、`.claude/skills` 做符号链接。官方文档与发现指南写明仓库内有 32 个技能，覆盖数据模型、Business APIs、产品目录与约束、定价配方/过程/决策表、报价与审批、计费与催收、用量、资产变更、合同 CLM、Apex/LWC 等。共享规则在 `AGENTS.md`。

## Recipe / links
- Repo: https://github.com/SalesforceLabs/revenue-cloud-foundations（41★，Apache-2.0）
- 技能目录：https://github.com/SalesforceLabs/revenue-cloud-foundations/blob/main/.cursor/skills/README.md
- 官方介绍：https://www.salesforce.com/blog/introducing-the-revenue-cloud-skills-library/
- 安装：克隆**整个**仓库并在仓库根目录打开 agent，先读 `AGENTS.md` 和 `.cursor/skills/README.md`，再按任务选技能。克隆时保留符号链接。
  ```text
  Read AGENTS.md and the skill catalog in .cursor/skills/README.md.
  Choose the relevant skill, then use the repository's references to explain
  how products, pricing, and usage grants relate. Cite the files you use.
  ```

## Why it made the cut
Salesforce Labs 官方技能库，有技能目录、安全说明和配套文档；本窗介绍帖互动很少，但仓库与官方博客都可以核对。改生产组织前必须自备许可，并人工审查 agent 的改动。
