# tufte-data-viz（让 agent 出的每张图都按 Tufte 原则：去图表垃圾、直接标注、标题说结论）

**Tags:** data-viz, charts, tufte, dashboards, accessibility, design, skill
**Source:** [@unpaidalpha](https://x.com/unpaidalpha/status/2132778174492582154) · 2026-12-15 18:01（Asia/Shanghai）
**Engagement:** 盘点帖 0 赞（刚发）。仓库 [caylent/tufte-data-viz](https://github.com/caylent/tufte-data-viz) 252★，MIT，Caylent 出品。

## When to use
让 agent 画图、做看板、写 sparkline 或审已有图表时用：不想要图表库默认的网格线、方框图例和粗边框，想要干净、诚实、数据墨水比高的图。

## What it does
- SKILL.md 的触发描述覆盖创建、审查或样式化任何图表 / 看板 / 地图，只用 Read、Glob、Grep 工具。
- 22 条规则分三层：14 条来自 Tufte，5 条面向屏幕，3 条关于内容与格式。
- 用直接标注代替图例，不用 3D、不用双 Y 轴，除非坚持否则不用饼图；标题写结论而不是轴名。
- 屏幕规则：悬停看细节、WCAG 对比度、形状加颜色双编码、尊重 prefers-reduced-motion，含暗色模式。
- 适配 Recharts、ECharts、Chart.js、matplotlib、Plotly、seaborn、D3/SVG。
- README 说明它「有意偏执」：会删网格线、删图例、拒绝饼图，不适合想完全自由定制样式的人。

## Recipe / links
- 安装：`npx skills add caylent/tufte-data-viz`
- Skill：[SKILL.md](https://github.com/caylent/tufte-data-viz/blob/main/SKILL.md)
- 在线对比 Demo：[caylent.github.io/tufte-data-viz](https://caylent.github.io/tufte-data-viz/)

## Why it made the cut
有 SKILL.md、安装命令、前后对比图和在线 Demo，规则具体可执行；252★ 的社区信号，与已收的 dashboard-design-skill 互补（后者偏看板布局，这个偏单图的数据墨水）。
