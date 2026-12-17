# Deterministic Pixel Art（让 agent 画可编辑像素画，并只改指定像素）

**Tags:** pixel-art, sprites, game-assets, ui, aseprite, deterministic, python, skill
**Source:** [@cutetoxicguy](https://x.com/cutetoxicguy/status/2132453055886995549) · 2026-12-14 20:30（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞。仓库 [Chenamel/deterministic-pixel-art](https://github.com/Chenamel/deterministic-pixel-art) 16★，MIT。

## When to use
让 AI agent 制作或局部修改游戏图标、精灵、背包 UI、自动拼接地形、法线图、骨骼动画或 .aseprite 文件，并要求改动精确、其余像素不变时用。

## What it does
- 生成带可编辑源文件的原生尺寸 PNG 和最近邻放大预览。
- 图集中每个物件有名字和已知位置，agent 可以只改目标区域。介绍帖示例：只改灯笼玻璃的 106 个像素，边框和图集中另外五个物件逐像素不变。
- 仅依赖 Python 3.10+ 标准库和 Pillow；README 称有 502 个测试、43 个基线。

## Recipe / links
- 安装见 [INSTALL.md](https://github.com/Chenamel/deterministic-pixel-art/blob/main/INSTALL.md)；另有 DSH 插件
- Skill：[skill/deterministic-pixel-art/SKILL.md](https://github.com/Chenamel/deterministic-pixel-art/tree/main/skill/deterministic-pixel-art)

## Why it made the cut
有 SKILL.md、明确的确定性编辑场景、测试和 MIT 许可。星数低，仅作参考。
