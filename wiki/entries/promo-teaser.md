# promo-teaser（用自己的素材剪 60fps 宣传片）

**Tags:** video, motion-design, ffmpeg, promo, skill
**Source:** [@blurrhaus](https://x.com/blurrhaus/status/2129638216928251997) · 2026-12-07 02:04（Asia/Shanghai）
**Engagement:** 介绍帖 43 赞 / 68 收藏 / 2 转；仓库 [designeraashish/skills](https://github.com/designeraashish/skills) 0★ / 0 forks，MIT。2026-12-06 建仓并推送。捆绑的 Geist 字体为 SIL Open Font License。

## When to use
已经有 1 到 10 段自己的视频、录屏或图片，外加几句文案，想快速剪成宣传片 / 预告 / 发布 hype reel，又不想要「一段接一段加交叉淡化」的幻灯片效果时用。支持 16:9 到 9:16 等常见画幅，时长约 8–90 秒、60 fps。它**只出画面**，不配乐、不加音效；需要声音时用旁边生成的 `.cues.json` 对点。这不是 Remotion 代码绘制讲解片，也不是给录屏做自动变焦的后期引擎。

## What it does
一支可加载技能，把素材编成五幕固定剪辑：分条并排、点阵数字倒数/正数、镜头里的镜头、抽卡片转场，以及带 logo / URL / 口号的结尾卡。agent 会先写简短规格和分镜，再渲染到本机（README 示例为 `~/Downloads`）。依赖 `ffmpeg`，以及带 Pillow、numpy 的 Python 3。

## Recipe / links
- Repo: https://github.com/designeraashish/skills（MIT，0★）
- 安装：`npx skills add designeraashish/skills --skill promo-teaser`
- Claude Code 插件：`/plugin marketplace add designeraashish/skills`，再 `/plugin install aashish@designeraashish`（调用名为 `/aashish:promo-teaser`）
- 技能路径：`skills/promo-teaser/SKILL.md`
- 依赖：`ffmpeg` 必须在 `PATH` 上；`python3 -m pip install pillow numpy`

## Why it made the cut
有可加载 SKILL.md、五幕剪辑配方、分镜和给后期对点的 cue sheet，使用场景和已收的 velvet-cast / Remotion 讲解片不同。仓是当天新建、尚无星标，但介绍帖有明确安装命令和可观收藏数，按可验证配方收录。
