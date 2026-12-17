# TotalSegmentator Skill（官方：CT / MR 解剖与病灶分割、测量及身体指标估计）

**Tags:** medical-imaging, ct, mri, segmentation, mcp, official, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2133452928405164095) · 2026-12-17 14:43（Asia/Shanghai）
**Engagement:** 介绍帖 ♥4、🔖7。仓库 [wasserth/TotalSegmentator](https://github.com/wasserth/TotalSegmentator)，3,251★，Apache-2.0。

## When to use
处理医学影像文件，尤其是 CT 或 MR：解剖或病灶检测、分割、生成掩膜、判断模态、估计增强期相、定量测量、估计身体指标时。

## What it does
- 能力优先：先检查 TotalSegmentator 是否已有对应任务，再考虑自定义代码或通用影像库
- 选最小够用的操作：`get_modality`、`detect_contrast_phase`、`estimate_body_statistics`、`run_segmentation` 等，通过 TotalSegmentator MCP 工具执行
- 可分割 100 多个 CT / MR 解剖结构

## Recipe / links
- 安装技能：`npx skills add wasserth/TotalSegmentator@totalsegmentator --global`
- MCP 服务：`uv tool install "TotalSegmentator[mcp]"`（需先装 uv；以仓库说明为准）

## Why it made the cut
满足 ①②③④：官方 SKILL.md 有明确的能力优先规则，场景清楚，仓库 3,251★。医学用途需由专业人员复核结果。
