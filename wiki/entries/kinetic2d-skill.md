# Kinetic2D Skill（一张角色图 → 绑定好的 Live2D 风格 2.5D 模型）

**Tags:** live2d, 2.5d, rigging, character, animation, psd, cubism, skill
**Source:** [@dextune](https://x.com/dextune/status/2132437957315338287) · 2026-12-14 19:30（Asia/Shanghai）
**Engagement:** 介绍帖 5 赞 / 7 收藏；仓库 [leozanee/kinetic2d-skill](https://github.com/leozanee/kinetic2d-skill) 8★，MIT。

## When to use
想把一张角色插画或设定（人形、Q 版、吉祥物、宠物、机甲等）做成可动的 Live2D 风格 2.5D 模型，或导出 Cubism 可用的分层 PSD 时用。

## What it does
- 产出像素对齐的分层 RGBA PNG、完整 `rig.json`（骨骼、网格绑定、弹簧物理、表情、AEIOU 口型、循环动作）。
- 导出经审计的 Live2D Cubism 兼容分组 PSD。
- 交互式流程带人工检查点和自动对齐、绑定、视觉检查；可在配套的 Kinetic2D Studio 里 60fps 预览并导出透明动画。

## Recipe / links
- Repo: https://github.com/leozanee/kinetic2d-skill
- 技能文件：[`skills/kinetic2d-creator/SKILL.md`](https://github.com/leozanee/kinetic2d-skill/blob/main/skills/kinetic2d-creator/SKILL.md)
- 安装：`npx skills add leozanee/kinetic2d-skill`
- 依赖：Python 3.10+（pillow、opencv、numpy、psd-tools、scipy）；图像编辑用 Nano Banana 3 或自行提供分层图。
- 配套工作台：[leozanee/kinetic2d-studio](https://github.com/leozanee/kinetic2d-studio)

## Why it made the cut
输入、产物和检查点都明确，有中英文 README 和演示视频，MIT。星数不高，按配方收录。
