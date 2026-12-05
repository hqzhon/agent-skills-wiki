# SciPlot Figure Skill（可验证的科研作图与审计包）

**Tags:** science, plotting, matplotlib, figures, skill
**Source:** [@bobzyyk](https://x.com/bobzyyk/status/2129160359332430226) · 2026-12-05 18:26（Asia/Shanghai）
**Engagement:** 本窗为安装说明回复（0 赞）；仓库 [peterbruce716-art/sciplot-figure-skill](https://github.com/peterbruce716-art/sciplot-figure-skill) 现 26★ / 1 fork，MIT。2026-07 建仓，仓最近推送停在 2026-09-08。

## When to use
要从表格或实验数据生成、重绘、审计或矢量化科研图，并导出可检查的 PNG / SVG / PDF 包时用。默认入口是 `scripts/sciplot.py`，需要 **Python 3.14**。按交付强度选 `quick`（预览）、`standard`（普通稿件，默认）或 `audit`（归档/可复用数据包）。

不要把它和已收录的 [figures4papers](figures4papers.md)（投稿级 Matplotlib 配方，CC BY-NC）或 [prism-plot](prism-plot.md)（调用本机 GraphPad Prism）当成同一个包。可读性警告不会自动改样式，也不等于宣称「已达发表标准」。

## What it does
根目录 [`SKILL.md`](https://github.com/peterbruce716-art/sciplot-figure-skill/blob/main/SKILL.md) 要求先给每个面板分类，再写 `scientificfigure.visualspec.v2`，用最小够用的 profile 渲染并查看 `readability.warnings`。支持从可信表格直接作图，也可追踪光栅图或 PDF 裁剪；audit 包可带校验和、环境和 attestation。仓库还提供五图基准和 workflow profile 计时脚本。

## Recipe / links
- Repo: https://github.com/peterbruce716-art/sciplot-figure-skill（26★，MIT）
- 技能：https://github.com/peterbruce716-art/sciplot-figure-skill/blob/main/SKILL.md
- 安装：把仓库拷到 agent 的 skills 目录后，用 Python 3.14 运行：
  ```bash
  py -3.14 scripts/sciplot.py run --input examples/data/trend_comparison.csv --profile standard --out-dir out/figure
  py -3.14 scripts/sciplot.py validate --project out/figure --profile standard
  ```

## Why it made the cut
有完整 `SKILL.md`、CLI、VisualSpec 和分档质检，和 figures4papers / prism-plot 互补。本窗只有安装回复，主要依据仓库本身；星标一般，且自 2026-09-08 后再无推送，需要 Python 3.14。
