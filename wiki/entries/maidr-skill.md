# maidr-skill（让 agent 生成的图表对视障读者也可访问：键盘导航、读屏、声音化、盲文）

**Tags:** accessibility, data-visualization, charts, maidr, a11y, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2133135646248333598) · 2026-12-16 17:42（Asia/Shanghai）
**Engagement:** 推荐帖 ♥7、RT3。仓库 [xability/maidr-skill](https://github.com/xability/maidr-skill)，1★，MIT，`skills/maidr/SKILL.md`。源自 UIUC 的 MAIDR 项目。

## When to use
让 agent 画图表、绘图或可视化，并希望盲人和低视力读者也能通过键盘、读屏、声音或盲文读取数据时。

## What it does
- 保留原图表视觉设计，额外提供键盘导航、读屏文本、声音化、盲文和 AI 描述
- 按路由选择实现：已有或指定 R → `maidr` R 包；已有或指定 JS/SVG（D3、Chart.js、React 等）→ `maidr.js`；其他情况（含通用图表或 HTML）→ Python 的 `py-maidr`，导入失败时尝试安装并重试
- 只有确认运行环境受阻后才退回手写方案，并报告失败命令和错误

## Recipe / links
- `npx skills add xability/maidr-skill`
- Claude Code 插件：`/plugin marketplace add xability/maidr-skill` 后 `/plugin install maidr@maidr-skill`
- Codex：`npx skills add xability/maidr-skill --agent codex`，或手动复制 `skills/maidr` 到 `~/.codex/skills/maidr`

## Why it made the cut
满足 ①②③：路由规则和安装方式完整，无障碍场景明确，仓库可验证。
