# Nano Code2Video（NVIDIA Research 官方：用代码驱动 Blender 3D 建景、运镜与音效合成）

**Tags:** nvidia, official, 3d, blender, video, code2video, multi-agent, apache-2.0, skill
**Source:** [@liuliwan888](https://x.com/liuliwan888/status/2136265796536172750) · 2026-12-25 09:00（Asia/Shanghai）
**Engagement:** ❤️2。仓库 [NVlabs/nanolize](https://github.com/NVlabs/nanolize)（Apache-2.0）。

## When to use
希望让单个或多个 AI Agent 通过编写代码构建 Blender 3D 场景、编排镜头运动、比对画面并同步配音/音效生成 3D 短片时使用。

## What it does
- **单 Agent Skill（`nano-code2video/skill/`）**：指导单个 Agent 用代码搭建 3D 场景、控制相机动画并完成音频同步。
- **多 Agent Harness（`nano-code2video/harness/`）**：协调多个 Agent 分工搭建 Blender 场景、逐镜头对比画面，并支持在 Slurm 集群上批量渲染成片。
- **公开可复现成片与成本账单**：仓库公开了 Apollo 11、Rally in the Rain、Space Elevator、Nano Interstellar 等多部成片的源码、时长、Token 消耗与 GPU 小时统计，并附技术报告与视频教程。

## Recipe / links
- Repo: https://github.com/NVlabs/nanolize
- Skill: https://github.com/NVlabs/nanolize/tree/HEAD/nano-code2video/skill
- Harness: https://github.com/NVlabs/nanolize/tree/HEAD/nano-code2video/harness
- Technical Report: https://arxiv.org/abs/2612.10354

## Why it made the cut
NVIDIA Research（NVlabs）官方 Apache-2.0 开源，把代码驱动 3D 影视制作拆成单 Agent Skill + 多 Agent 渲染编排，附完整成片源码、技术报告与真实算力/Token 账单。
