# Iris（17 合 1 科研可视化与期刊排版核验 Agent Skills）

**Tags:** research, academic, visualization, matplotlib, ggplot2, accessibility, claude-code, codex, skill-pack
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2134846419299422409) · 2026-12-21 11:00（Asia/Shanghai）
**Engagement:** ❤️4 🔁0 🔖0。仓库 [JLSteenwyk/iris](https://github.com/JLSteenwyk/iris)（MIT，推文时约 191★）。

## When to use
撰写学术论文、准备投稿级科研图表或 Graphical Abstract，希望编程 Agent 按真实印刷栏宽、字号、色盲友好配色与个体数据展示规范出图并逐项复核时使用。

## What it does
由 1 个主技能（`iris`）加 16 个专项科研可视化技能组成，支持 Python 3.12+（Matplotlib）与 R（ggplot2）：
- 数据表出图（`iris`）、个体数据点与重复值呈现（`show-individuals`）
- 色盲友好配色与对比度检查（`colorblind-friendly`），附不上传图片的本地浏览器字号/分辨率/色盲模拟核查工具
- 原创解剖/仪器/机制示意图绘制（`illustrate-science`）、机制与实验证据关联（`integrate-evidence`）
- 按目标期刊实际栏宽拼图排版（`compose-figure`）及投稿前图表审校（`review-figure`），附 22 个带原始数据与提示词的可编辑案例项目

## Recipe / links
- 仓库：https://github.com/JLSteenwyk/iris
- 案例图谱与文档：https://jlsteenwyk.com/iris/
- 通用安装（Claude Code / Codex）：
```bash
npx skills@latest add JLSteenwyk/iris
# 仅装主技能可追加 --skill iris
```
- Claude Code 插件安装：`/plugin install iris@iris`

## Why included
把「审稿人常挑的字号、栏宽、色盲配色、机制图表达」拆成 17 个正交技能并配齐 22 份可复现案例，是近期学术绘图方向工程完成度极高的 MIT 开源技能库。
