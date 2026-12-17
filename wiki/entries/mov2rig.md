# MOV2RIG（1–4 人视频动捕 → 机器人 / 自定义角色动画）

**Tags:** motion-capture, rigging, animation, video, 3d, robots, blender, skill
**Source:** [@8x8x8_x](https://x.com/8x8x8_x/status/2132373775060746329) · 2026-12-14 15:15（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 1 收藏；仓库 [dextune/mov2rig](https://github.com/dextune/mov2rig) 95★，MIT（Blender 适配器 GPL-3.0-or-later）。

## When to use
想从一段表演视频里捕捉一到四个人的动作，把动作套到机器人或自定义角色上，并导出同步的 MP4 或离线 HTML 预览时用。

## What it does
- agent 先看素材，决定用哪些工具、保留哪些修正，并把最终动画和原片对照检查。
- 多人跟踪：估计人数，在第一个清晰帧从左到右分配 ID，每人跟踪 33 个关键点；`--formation` 保留队形和相对位置。
- 也可纯命令行在本地运行。四人演示由 GPT Astra 6.3 完成。

## Recipe / links
- Repo: https://github.com/dextune/mov2rig
- 技能文件：[`SKILL.md`](https://github.com/dextune/mov2rig/blob/main/SKILL.md)
- 依赖：numpy、scipy、opencv、mediapipe 0.10.21、moderngl，网页端 three.js；导出 FBX 需带骨骼角色和 Blender 4.3。

## Why it made the cut
agent 优先的动捕流程，多人防串人和质量检查写得具体，有演示和验证说明。发布成果前需看仓库的素材排除和模型条款。
