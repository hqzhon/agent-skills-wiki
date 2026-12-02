# Muse Video Prompt Skill（Muse 内置视频：提示词到拼长片）

**Tags:** video, muse, prompt, stitching, skill
**Source:** [@paisalrvldo](https://x.com/paisalrvldo/status/2128056910830313726) · 2026-12-02 17:21（Asia/Shanghai）
**Engagement:** 出现在 Muse 工具盘点中（该帖 8 赞 / 4 收藏 / 5 转发）· [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill) · MIT · 441★

## When to use
要用 Muse 内置视频（Muse Video）写结构化提示词、生成多段并拼接成 30 秒以上成片，再抽帧核对是否吃进提示词的时候。它不是 [Muse Video Skill（LuoJiangYong）](muse-video-skill.md) 那种通用「虚拟剧组」策划包；需要锁脸时应走 Seedance 等第三方线。

## What it does
面向 Muse 内置视频的实战工作流：六段式提示词模板（时长比例、人物、场景、节拍、镜头、音频对白与限制），按约 10 秒上限拆段并用 snapshot 续上，再以本地 ffmpeg 无损拼接；每段可用 `bin/extract_frames.py` 抽帧自查（只调本机 ffprobe/ffmpeg，不联网、不读凭据；不跑脚本也可以按参考手工抽帧）。README 写明上游在部分地区仍返回 403 `video_not_available`（截至 2026-12-01），因此当前以案例库代替新 demo；也写明内置视频锁脸弱，不保证参考图像。可选衔接上游 `cinematic-shot-design` 与下游 `ai-director-video-review`。

## Recipe / links
- 仓库：https://github.com/masonmosen/muse-video-prompt-skill （MIT，441★；默认分支 `master`；2026-12-02 仍有推送）
- 安装：
  ```bash
  git clone https://github.com/masonmosen/muse-video-prompt-skill.git
  # 放到 agent 技能目录，例如 ~/.claude/skills/muse-video-prompt-skill/
  ```
- 技能正文：[SKILL.md](https://github.com/masonmosen/muse-video-prompt-skill/blob/master/SKILL.md)

## Why it made the cut
有 SKILL.md、模板、拼接/抽帧流程和案例库，许可证清楚，和已收录的通用 Muse 策划技能不重复。介绍帖把另外两个 masonmosen 仓库（`muse-video-skill`、`awesome-muse-skills`）也写进去了，但这两个地址目前 404，本条只收能打开的提示词技能。使用取决于 Muse 内置视频在你所在地区是否可用。
