# Unsplat（3DGS 扫描 → Blender 逐物体重建 → Isaac Sim 可用场景）

**Tags:** 3d-gaussian-splatting, blender, robotics, simulation, isaac-sim, usd, physics, skill
**Source:** [@Arcane_Aii](https://x.com/Arcane_Aii/status/2132401792419770524) · 2026-12-14 17:06（Asia/Shanghai）
**Engagement:** 介绍帖 23 赞 / 2 收藏；仓库 [bhqanhuit/unsplat](https://github.com/bhqanhuit/unsplat) 29★，MIT。

## When to use
有一份 3D Gaussian Splatting 的 .ply 扫描，想把它变成机器人仿真里能碰撞、能改物理属性的场景时用。

## What it does
- agent 按观察 → 搭建 → 修正的循环，在 Blender 里把扫描逐个物体重建，墙、椅子、车、树各自独立。
- 每个实体物体配一个简单碰撞体，可固定或可移动，带命名材质。
- 在小型网页编辑器里按物体改摩擦、弹性、密度和外观；导出单个 USD（Z 轴向上、米制），可载入 Isaac Sim。

## Recipe / links
- Repo: https://github.com/bhqanhuit/unsplat
- 技能文件：[`SKILL.md`](https://github.com/bhqanhuit/unsplat/blob/main/SKILL.md)
- 需要 Blender 4.5。

## Why it made the cut
针对 3DGS 画面与碰撞网格不一致的具体问题，流程和产物清楚，有演示，MIT。
