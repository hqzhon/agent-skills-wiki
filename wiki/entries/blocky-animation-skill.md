# Blocky Animation Skill（菜单式选角配音、纯代码生成 30 秒方块 3D 短视频的 Claude Skill）

**Tags:** video, 3d, animation, roblox, shorts, reels, tiktok, ffmpeg, claude, skill
**Source:** [@wtfdivyanshh](https://x.com/wtfdivyanshh/status/2136420176551989544) · 2026-12-25 19:13（Asia/Shanghai）
**Engagement:** 仓库 [wtfdivyanshh/blocky-animation-skill](https://github.com/wtfdivyanshh/blocky-animation-skill)。

## When to use
想零视频生成额度制作 30 秒竖屏方块 3D（Roblox 风格）故事短视频（配字幕、配乐与音效），适配 Reels / YouTube Shorts / TikTok 时使用。

## What it does
- **菜单式交互免写长 Prompt**：`SKILL.md` 规范 Claude 一次性用选项菜单让用户选定「角色、故事、场景、配音」（每次给 3 个选项并支持换一批或自定义，也可上传照片把自己变成方块角色）。
- **纯代码渲染成片**：基于本机 Node.js、Python 3 与 ffmpeg 全自动写代码渲染 3D 画面并合成配乐、音效与字幕，最终交付成品 MP4，不依赖付费视频生成模型额度。
- **灵活配音路线**：默认免费卡通拟声配音，也支持手机自录音频、外接音频文件或自备 ElevenLabs 账号。

## Recipe / links
- Repo: https://github.com/wtfdivyanshh/blocky-animation-skill
- SKILL.md: https://github.com/wtfdivyanshh/blocky-animation-skill/blob/main/SKILL.md

## Why it made the cut
把「菜单引导选题 + 代码驱动 3D 短视频合成」做成极低门槛的单仓库 `SKILL.md`，零付费视频 API 即可跑通完整短视频出片链路。
