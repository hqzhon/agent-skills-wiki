# Research Scholar Agent Skills（全周期 59 个科研 Agent Skills 套件）

**Tags:** academic, research, statistics, citations, thesis, python, evals, skill-pack, claude-code, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135910835302084818) · 2026-12-24 09:30（Asia/Shanghai）
**Engagement:** ❤️3 🔖0。仓库 [Yash-Kavaiya/research-scholar-agent-skills](https://github.com/Yash-Kavaiya/research-scholar-agent-skills)。

## When to use
研究生、博士生或科研团队需要从选题立项、文献检索、创新性评估、样本量与统计检验、图表与论文写作一直到学位论文答辩的全流程标准化 Agent 辅助时使用。

## What it does
- **59 个完整打包的科研技能**：每个技能均采用统一结构——`SKILL.md`（触发条件、必问信息、步骤、交付物与避坑）、`references/`（决策表、核对清单、规范与完整范例）、`assets/`（可填写输出模板）以及 `evals/` 评测数据集。
- **16 个内置计算型 Python 脚本**：把不应靠模型记忆编造的环节交给脚本实算，覆盖文献检索、引文核验、统计计算、功效/样本量分析、表格/图表生成与 PDF 检查。
- **按需安装**：支持交互式挑选或按单个技能名安装（如 `--skill paper-search`）。

## Recipe / links
- Repo: https://github.com/Yash-Kavaiya/research-scholar-agent-skills
- Install (npx): `npx skills add Yash-Kavaiya/research-scholar-agent-skills`（`--list` 预览，`--skill <name>` 单装）
- Install (Claude Code plugin):
  - `/plugin marketplace add Yash-Kavaiya/research-scholar-agent-skills`
  - `/plugin install research-scholar@research-scholar-agent-skills`

## Why it made the cut
目录规范度极高的科研技能大包：59 个技能全部配有 `references/`、`assets/` 与 `evals/`，且关键统计与引文核验强制走 Python 脚本而非模型凭空生成。
