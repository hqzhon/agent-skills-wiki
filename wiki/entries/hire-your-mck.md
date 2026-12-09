# hire-your-mck（前麦肯锡顾问：咨询风幻灯片 + 逐页来源工作簿）

**Tags:** slides, pptx, consulting, storyline, excel, sources, skill
**Source:** [@_vmlops](https://x.com/_vmlops/status/2130603614351888812) · 2026-12-09 18:01（Asia/Shanghai）
**Engagement:** 介绍帖 4 赞 / 4 收藏；同窗 [@milhouscc](https://x.com/milhouscc/status/2130546558991233392) 讨论其来源工作簿，2 赞。仓库 [brianlee0113/hire-your-mck](https://github.com/brianlee0113/hire-your-mck) 516★，MIT。README 写明与麦肯锡无关联。

## When to use
要把调研、笔记或一个待决策问题做成咨询风演示：董事会 / 指导委员会材料、高管摘要、故事线或 ghost deck、围绕一个决策展开的 30–60 页深稿，或单页咨询风幻灯片。希望每页有行动标题，并且每个数字都能追溯到来源。

## What it does
- 先问几个选择题，给出故事线供确认，再逐页调研数据。
- 产出两个文件：可编辑的 `<spec>.pptx`（原生图表，7 套主题）和 `<spec>-sources.xlsx`（每个内容页一张表，数字含数值、来源、URL、摘录和算法；另有计算页）。
- 不编数字：没有来源的数字写成占位符，并贴 `ILLUSTRATIVE — DATA NEEDED`。
- 全程围绕一份 storyline spec（JSON），用 `scripts/check.py` 做 QA；会标出过长标题和没有来源的数字。

## Recipe / links
- Repo: https://github.com/brianlee0113/hire-your-mck
- SKILL.md：`plugin/skills/hire-your-mck/SKILL.md`
- Claude Code：`/plugin marketplace add brianlee0113/hire-your-mck`，再 `/plugin install hire-your-mck@hire-your-mck`
- 其他支持 Agent Skills 的宿主：`npx skills add brianlee0113/hire-your-mck`
- Claude.ai：下载 release 的 `hire-your-mck.zip`，Customize → Skills → Upload a skill；需打开代码执行
- 依赖：`python-pptx`、`openpyxl`、`jsonschema`、`pillow`（首次运行可自动安装）

## Why it made the cut
具体配方：故事线先确认、行动标题、可编辑图表、逐数字来源工作簿和检查脚本。MIT，516★。与已收录的 jinba-consulting-pptx-skill 互补：后者偏咨询规约与排版零件，这条强调来源可追溯的工作簿。
