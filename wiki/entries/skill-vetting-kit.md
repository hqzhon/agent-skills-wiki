# Skill Vetting Kit（安装第三方 agent 技能前的人工审查方法与清单）

**Tags:** security, supply-chain, skill-vetting, checklist, meta, skill
**Source:** [@deegi1688](https://x.com/deegi1688/status/2133165468160839805) · 2026-12-16 19:40（Asia/Shanghai）
**Engagement:** 作者帖 ♥1。仓库 [dcgu2004/skill-vetting-kit](https://github.com/dcgu2004/skill-vetting-kit)，0★，MIT，1 个 SKILL.md。

## When to use
准备安装陌生的 agent 技能（SKILL.md 加脚本）前，想人工判断它有没有后门、隐藏指令或可疑脚本时。

## What it does
- 把人工审查流程做成可安装技能：下载到隔离目录、逐项检查，给出装 / 不装的判断
- 附完整清单 `checklist.md`，以及「看似危险但其实正常」的模式目录 `docs/legitimate-patterns.md`
- 建议用 tarball 而不是 `git clone`，因为 clone 可能通过仓库 hooks 执行代码；可用 `npx repomix --remote` 汇总文件
- 仓库免费 MIT；Agensi 上另有 1 美元的便捷安装版

## Recipe / links
- 把仓库里的 `SKILL.md` 放进技能目录，每次收到新技能时调用
- 仓库：https://github.com/dcgu2004/skill-vetting-kit

## Why it made the cut
满足 ①②③：审查步骤和清单具体，安全场景明确，仓库可验证。社区信号弱。
