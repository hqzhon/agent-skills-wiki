# Anyone3D（一张人像照片 → Blender 里可做表情的 3D 头）

**Tags:** 3d, blender, portrait, digital-human, shape-keys, gpt-image, skill
**Source:** [@Xzhoushuren](https://x.com/Xzhoushuren/status/2133166196061278687) · 2026-12-16 19:43（Asia/Shanghai）
**Engagement:** 推荐帖互动低。仓库 [CharlieDreemur/Anyone3D](https://github.com/CharlieDreemur/Anyone3D)，213★，MIT，1 个 SKILL.md。

## When to use
想用一张人像照片做虚拟主播、游戏 NPC 或数字人头部，并在 Blender 里继续调表情、摆姿势、渲染时。

## What it does
- 流程：agent 把人像和表情提示词交给 GPT Image，生成 3:1 表情设定图供确认；确认后的中性图可选用 Tripo 生成网格；Blender 拟合面部、绑定嘴部并渲染多视角
- 产出真实几何和可编辑 shape keys，表情滑杆包括 Smile、Open、Blink、Frown、Sad
- 提供 Sam V2 示例场景（Blender 4.5 / 5.2 LTS），不装技能也能打开查看

## Recipe / links
- `git clone https://github.com/CharlieDreemur/Anyone3D.git "$HOME/.codex/skills/anyone3d"`
- `python -m pip install -r requirements.txt`

## Why it made the cut
满足 ①②③：流水线步骤和依赖写得清楚，场景明确，仓库和示例场景可验证。
