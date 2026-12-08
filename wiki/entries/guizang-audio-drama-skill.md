# 歸藏 Audio Drama Skill（小说/广播剧做成带插画字幕的视频）

**Tags:** video, audio-drama, hyperframes, chinese, skill
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128814216928706654) · 2026-12-04 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖 3 赞，不是作者第一方发帖；仓库 [op7418/guizang-audio-drama-skill](https://github.com/op7418/guizang-audio-drama-skill) 现 54★，AGPL-3.0。根目录有完整 `SKILL.md`。

## When to use
要把小说或故事做成多人广播剧，并配上插画、完整字幕和提示词展示的 1080p 视频时用；手里已有广播剧音频和提示词、只需配画面时也可以从视频那一步开始。作者强调画面运动由代码完成，不调用视频模型。和已收录的 [歸藏社交卡片技能](guizang-social-card-skill.md) 不是同一仓。

## What it does
技能先写 SeedAudio 1.5 的多人广播剧提示词（角色、演绎、音效、配乐；原文由脚本填入）。你用即梦生成音频后发回去，它再用即梦图像模型出静态图，交给 HyperFrames 做运动和特效，并在画面上展示「谁在读、怎么演、此刻音效」。内置 7 种画风，默认「铜版画纸偶剧场」。作者 README 称 5 分钟成片出图加音频约 324 积分，同长度用 Seedance 2.5 直接生成约 6,000–19,200 积分，本页未复测。首次使用会检查 Node.js、FFmpeg、Python（Pillow）、whisper、HyperFrames 和即梦 CLI；缺即梦 CLI 时需你同意再装，登录走官方授权页。

## Recipe / links
- 仓库：https://github.com/op7418/guizang-audio-drama-skill（54★，AGPL-3.0）
- 技能：https://github.com/op7418/guizang-audio-drama-skill/blob/main/SKILL.md
- 安装：
  ```bash
  npx skills add https://github.com/op7418/guizang-audio-drama-skill --skill guizang-audio-drama-skill
  ```
- 依赖已收录的 [HyperFrames](hyperframes.md) 做代码驱动的运动和特效。

## Why it made the cut
有完整 `SKILL.md`、明确的小说/广播剧成片场景和可复核的安装命令。许可证是 AGPL-3.0，网络分发或服务化使用前要看清条款。本窗不是第一方发帖，按仓库配方收录。
