# portfolio-monitoring（Anthropic 官方组合公司财务监测）

**Tags:** finance, private-equity, portfolio, variance-analysis, official, skill
**Source:** [@huangcheng943](https://x.com/huangcheng943/status/2126851692495090170) · 2026-11-29 09:32（Asia/Shanghai）
**Engagement:** 发现帖热度一般（0 赞）；仓库 [anthropics/financial-services](https://github.com/anthropics/financial-services) 现 41,577★，Apache-2.0。按官方可加载技能收录。

## When to use
PE / 组合运营要看被投公司的月报或季报包（Excel / PDF / CSV），对照预算和上期、标出差异和契约（covenant）风险，并准备董事会摘要时用。介绍帖写明：分析对象和行业指标需先界定。它不是选股或给出目标价；公开公司估值倍数见已收的 [comps-analysis](anthropic-comps-analysis.md)，投资论点跟踪见 [thesis-tracker](anthropic-thesis-tracker.md)。

## What it does
官方 `portfolio-monitoring` skill，主要路径在 `plugins/vertical-plugins/private-equity/skills/portfolio-monitoring/`（valuation-reviewer 插件下也有一份）。流程是：摄入财务包并抽出收入、EBITDA、现金、债务、资本开支、营运资金；按行业调整 KPI，对照预算和上期；再按偏离幅度标绿（计划 ±5%）、黄（落后 5–15%）、红（落后超过 15% 或有违约风险）。输出包括一段执行摘要、实际/预算/上期对照表、红黄旗、契约合规（若适用），以及要问管理层的问题。

## Recipe / links
- SKILL.md: https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/private-equity/skills/portfolio-monitoring/SKILL.md
- 安装到 Codex（需 Node.js 22.20+）：
  ```bash
  npx skills add anthropics/financial-services --skill portfolio-monitoring -g -a codex
  ```
  用 `npx skills ls -g -a codex` 确认列出后再重开 Codex。先读完整 SKILL.md 和引用文件，审阅脚本与权限。
- 仓库 Apache-2.0、Skills CLI MIT，代码可免费获取；Excel、模型调用和数据终端可能另收费。仓库不自带实时行情。

## Why it made the cut
官方可加载技能，使用场景和红黄绿阈值写得很具体，补上已收 Anthropic 金融包里「组合公司监测」这一块，而不是再写一份估值或三张表模板技能。
