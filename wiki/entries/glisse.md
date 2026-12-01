# Glisse（把 Apple Liquid Glass 带进 React）

**Tags:** ui, react, design, liquid-glass, frontend, skill
**Source:** [@isoftsorg](https://x.com/isoftsorg/status/2127579781793550758) · 2026-12-01 09:45（Asia/Shanghai）
**Engagement:** 本窗介绍帖无互动；仓库 [0kzh/glisse](https://github.com/0kzh/glisse) 现 877★ / 45 forks，MIT。2026-10-23 建仓，本窗仍在推送。

## When to use
要在 React / Next.js 里做 iOS 26 / macOS Tahoe 那种液态玻璃界面，或项目已经依赖 `glisse`、需要 agent 会选对组件、主题和避坑时用。不要在纯白底上堆玻璃：它靠折射后面的内容才成立。

## What it does
npm 组件库加上可加载技能 `skills/glisse`：教 agent 先用现成控件（Toolbar、SegmentedControl、Sheet 等），用 props / `items` 配置，用 `--lg-*` CSS 变量做主题和暗色，并处理 backdrop、无障碍和 SSR 首屏样式。组件自带样式，不必再引 Tailwind 插件。需要 React 18+。

## Recipe / links
- Repo: https://github.com/0kzh/glisse（877★，MIT）
- 文档（含实况示例）：https://glisse.kelvinzhang.ca
- 组件：`npm install glisse`
- 技能：`npx skills add 0kzh/glisse`

## Why it made the cut
组件库和技能都可安装，使用场景清楚，文档和 SKILL.md 写了原则与避坑。本窗介绍帖无热度，按 877★ 和仍在维护的仓库收录。
