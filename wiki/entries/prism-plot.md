# prism-plot（调用本机 GraphPad Prism 做科研绘图）

**Tags:** science, graphpad-prism, statistics, plotting, windows, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2128307429964488791) · 2026-12-03
**Engagement:** 介绍帖 198 赞 / 192 收藏；作者跟帖给出安装命令。仓库 [Achuan-2/prism-plot](https://github.com/Achuan-2/prism-plot) 现 16★；README 声明 MIT，根目录未见 LICENSE 文件。2026-10-13 之后未见推送。仅支持 Windows，且需要本机已安装正版 GraphPad Prism 10+。

## When to use
明确要求用 GraphPad Prism 出图、套用已有 Prism 模板，或需要可编辑的 `.prism` / `.pzfx` 工程和出版级矢量图时用。不要把它当成 Python 仿 Prism 风格的绘图库：脚本不计算 p 值，统计全部交给 Prism 原生引擎。没有 Windows 或没有合法 Prism 授权时不要装。

## What it does
接收 CSV / TSV / Excel / JSON 或粘贴数据，经 `scripts/prism_plot.py` 用 Windows 命令行执行 `.pzc` 脚本，调用本机 Prism 做导入、t 检验 / ANOVA、显著性标注、散点/箱线/柱状图、时间序列与剂量响应，并导出 PDF/PNG（最高 1200 DPI）和可编辑工程。每次运行写独立文件夹，带 `manifest.json`（含 SHA-256）和可选 `results.txt`。修改数据后可重新 `RecalcAll`，不强制关掉用户已打开的 Prism 窗口。

## Recipe / links
- Repo: https://github.com/Achuan-2/prism-plot（16★；README 写 MIT，根目录未见 LICENSE）
- 中文说明：https://github.com/Achuan-2/prism-plot/blob/main/README_zh.md
- 技能：https://github.com/Achuan-2/prism-plot/blob/main/SKILL.md
- 安装：`npx skills add Achuan-2/prism-plot`
- 环境：Windows + GraphPad Prism 10+ + Python 3.10+（推荐 uv）

## Why it made the cut
有可加载 SKILL.md、中英文文档和「统计由 Prism 原算、不让模型编 p 值」的明确边界，介绍帖讨论充分（198 赞 / 192 收藏）。星数仍低、仓已约七周未推送，且强依赖本机商业软件，收录时一并注明。
