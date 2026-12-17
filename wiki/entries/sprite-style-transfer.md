# Sprite Style Transfer（零训练把立绘迁移到现有游戏角色表画风，并拆出 Spine/Live2D 部件）

**Tags:** game-assets, sprites, pixel-art, style-transfer, spine, live2d, chinese, skill
**Source:** [@BeyondTheBoxCN](https://x.com/BeyondTheBoxCN/status/2132694643636662743) · 2026-12-15 12:30（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞 / 2 收藏（上轮观察项，本轮有仓库与演示）。仓库 [hunmer/sprite-style-transfer](https://github.com/hunmer/sprite-style-transfer) 56★；README 有 License 段，GitHub 页面未识别出许可证类型。

## When to use
做游戏美术，想把一张 7 头身立绘或概念图套进已有 NPC 精灵表的统一画风（像素、Q 版、水彩等），并导出透明底精灵图或 2D 骨骼动画部件时用。

## What it does
- 两阶段头身解耦：先用 Seedream 5.5 把 7 头身压成 2.5 头身中间图，再用 gpt image 2.6 填进多样本风格表的红框空位，只做画风转译。
- 多样本大表 + 红框槽位：在 7–19 个同画风角色的图集里擦掉一格作为上下文，避免被单个参考角色同化。
- 自动抠出原生透明底 RGBA 精灵图，可拆成 17 个透明部件给 Spine / Live2D。
- README 称 11 种跨画风实测通过；介绍帖提醒大角度关节、衣褶遮挡处仍需美术精修。

## Recipe / links
- 依赖 `libtv` CLI，以及 `pip install pillow numpy`
- Skill：仓库根目录 [SKILL.md](https://github.com/hunmer/sprite-style-transfer/blob/main/SKILL.md)
- Repo：https://github.com/hunmer/sprite-style-transfer

## Why it made the cut
方法论写得具体（为什么跨画风会失败、怎样解决），有 SKILL.md 与实测对比，56★。许可证未明确，商用前先看仓库。
