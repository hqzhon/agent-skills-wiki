# unit-economics（Anthropic 官方：SaaS / 订阅业务的单位经济）

**Tags:** finance, private-equity, saas, unit-economics, official, skill
**Source:** [@huangcheng943](https://x.com/huangcheng943/status/2126988162585305219) · 2026-11-29 18:34（Asia/Shanghai）
**Engagement:** 发现帖热度一般（0 赞）；仓库 [anthropics/financial-services](https://github.com/anthropics/financial-services) 现 41,578★，Apache-2.0。按官方可加载技能收录。

## When to use
PE 尽调或看 SaaS / 订阅 / 经常性收入生意时，要拆 ARR 桥、客户 cohort、LTV/CAC、回收期、净收入留存和毛利瀑布，判断「ARR 增长是不是收入质量」。介绍帖写明：它面向 PE 尽调，不会自动抓行情，也不能替你验证数据口径。不是组合公司预算对照（见 [portfolio-monitoring](anthropic-portfolio-monitoring.md)），也不是公开公司估值倍数（见 [comps-analysis](anthropic-comps-analysis.md)）。

## What it does
官方 `unit-economics` skill。先识别商业模式（SaaS/订阅、经常性服务、按量/交易、混合），再算：ARR 桥与 cohort、收入集中度与合同结构、CAC / LTV / LTV:CAC（文中健康阈值 >3x）与回收期、毛/净留存、logo 与美元流失、扩张率，以及毛利瀑布。输出按尽调场景组织；数据要你自己提供，仓库不自带实时行情。

## Recipe / links
- SKILL.md: https://github.com/anthropics/financial-services/blob/main/plugins/vertical-plugins/private-equity/skills/unit-economics/SKILL.md
- 安装到 Codex（需 Node.js 22.20+）：
  ```bash
  npx skills add anthropics/financial-services --skill unit-economics -g -a codex
  ```
  用 `npx skills ls -g -a codex` 确认列出后再重开 Codex。先读完整 SKILL.md 和引用文件，审阅脚本与权限。
- 仓库 Apache-2.0、Skills CLI MIT，代码可免费获取；Excel、模型调用和数据终端可能另收费。

## Why it made the cut
官方可加载技能，单位经济指标和「不管行情、要自己核口径」写得很具体，补上已收 Anthropic 金融包里「收入质量 / cohort」这一块。
