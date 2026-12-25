# ClawBio（本地优先的生物信息学原生 Agent Skill 库）

**Tags:** bioinformatics, science, microscopy, cell-detection, local-first, openclaw, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135525800380129417)（安装帖 [2135525801260937530](https://x.com/IntimacyLabX/status/2135525801260937530)）· 2026-12-23 08:00（Asia/Shanghai）
**Engagement:** ❤️18 🔁4 🔖4。仓库 [ClawBio/ClawBio](https://github.com/ClawBio/ClawBio)。

## When to use
生物信息学或细胞实验研究人员希望用 Claude Code、Codex 或 OpenClaw 在本地自动化处理免疫荧光显微图像（批量细胞分割、计数、面积统计）及生信分析，避免手工在 ImageJ 里逐张圈选且确保数据不出本地时加载。

## What it does
- **本地优先、隐私保护、可复现**：基于 OpenClaw 生态构建的生信原生 Agent Skill 库，开源免费。
- **典型技能 `cell-detection`**：自动检查系统 Python / Node.js / GPU / CUDA 环境，安装并调用专业细胞分割模型，批量完成显微图像细胞检测与统计。
- **支持按技能单装**：通过 `npx skills add` 只安装需要的专项生信技能。

## Recipe / links
- Repo: https://github.com/ClawBio/ClawBio
- 安装单个技能示例：
  ```bash
  npx skills add ClawBio/ClawBio --skill cell-detection
  ```

## Why it made the cut
针对科研湿实验与生信高频手工痛点（如批量免疫荧光细胞计数），提供本地优先、一条命令可装且可复现的生物信息学 Agent Skills 库。
