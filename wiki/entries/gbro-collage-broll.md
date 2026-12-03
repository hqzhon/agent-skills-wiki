# gbro-collage-broll（半调纸拼贴 B-roll）

**Tags:** video, collage, gemini, b-roll, skill
**Source:** [@KinGao476942](https://x.com/KinGao476942/status/2128316511723094049) · 2026-12-03
**Engagement:** 出现在一篇 6 赞 / 17 收藏的视频仓库盘点中；仓库 [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) 现 2,091★，MIT。仓最近推送停在 2026-07-15。

## When to use
要把约 5 秒的口播文稿、观点句或抽象概念做成编辑风半调纸拼贴（halftone paper-collage）组装动画 B-roll 时用。默认产出 9:16、5 秒、720×1280、24fps 无声 MP4，用来垫在口播下面。Gate 2 静帧依赖 Codex 环境的内置 `image_gen`；视频生成需要 `GEMINI_API_KEY`（按量计费）。

## What it does
强制三闸门，避免错误隐喻直接烧掉视频额度：Gate 1 只出视觉隐喻（核心意思 / 物件 / 底色 / 组装顺序），确认后才进入 Gate 2 生成彩色拼贴静帧和 contact sheet，再次确认后才用 `gemini-omni-flash-preview` 做首尾帧组装，并做抽帧 QA。效果是纯色纸面 + 黑白半调照片剪贴 + 卡纸点缀，元素从空场逐件滑入，而不是淡入或慢推。首次触发会跑 `scripts/check_setup.sh`。

## Recipe / links
- Repo: https://github.com/pyang5166/gbro-collage-broll（2,091★，MIT）
- 技能：https://github.com/pyang5166/gbro-collage-broll/blob/main/SKILL.md
- 安装：`git clone https://github.com/pyang5166/gbro-collage-broll.git ~/.agents/skills/gbro-collage-broll`（也可放到 `~/.claude/skills/`）
- 依赖：Codex `image_gen`、Python 3.10+、`google-genai >= 2.10.0`、ffmpeg/ffprobe、已配置的 GEMINI_API_KEY

## Why it made the cut
完整可加载技能，三闸门写进 SKILL.md，2,091★、MIT，和普通「一句话出视频」模板不是一类。本窗为盘点帖漏收；仓已约四个半月未推送，默认模型仍是 Gemini Omni Flash，用前先确认接口是否还能用。
