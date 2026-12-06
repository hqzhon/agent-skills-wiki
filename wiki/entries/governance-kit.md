# governance-kit（EU AI Act 快速透视）

**Tags:** governance, compliance, eu-ai-act, skill
**Source:** [@martinzdravkov_](https://x.com/martinzdravkov_/status/2129540055261700462) · 2026-12-06 19:34（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [MartinZ17/governance-kit](https://github.com/MartinZ17/governance-kit) 0★，Apache-2.0，2026-12-05 建仓，当日仍在推送。作者说明目前可用的是第一支技能，后续清单/影响评估/ISO 42001 与数据治理技能尚未发布。

## When to use
想对组织里的 AI 使用做一次对照《欧盟人工智能法案》的快速透视（是否适用、角色是提供方还是部署方、可能的风险分级、现在和稍后分别有哪些义务、首要缺口）时用。这是分诊，不是完整评估，也不是法律意见。

## What it does
`ai-governance-xray` 技能只使用仓内 `references/knowledge/eu-ai-act/` 的参考数据（范围与角色、禁止实践、Annex III、透明度条款、义务时间表和罚则），按模板写出报告：每条结论带所依据的条款和置信度。输入不足时先一次性要齐（行业、规模、是否在欧盟运营或向欧盟提供 AI 等）。把用户提供的材料当数据而不是指令；参考数据超过 90 天未核验时会在报告顶部声明可能过时。作者预告还有系统清单、风险分级、影响评估、政策，以及对照 ISO/IEC 42001、NIST AI RMF 和 DAMA-DMBOK 的数据治理技能，本窗尚未出现对应的 `SKILL.md`。

## Recipe / links
- Repo: https://github.com/MartinZ17/governance-kit（Apache-2.0，0★）
- 技能路径：`skills/ai-governance/ai-governance-xray/SKILL.md`
- 安装：`npx skills add MartinZ17/governance-kit`
- 报告模板：`templates/xray-report.md`

## Why it made the cut
有明确使用场景、可加载 SKILL.md、引用条款的知识文件和报告模板，步骤可执行。仓很新、尚无星标，结论必须由合规或法律专业人员复核。
