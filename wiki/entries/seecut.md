# SeeCut（会自己看片的口播精剪）

**Tags:** video, short-form, talking-head, hyperframes, chinese, skill
**Source:** [@KinGao476942](https://x.com/KinGao476942/status/2128316511723094049) · 2026-12-03
**Engagement:** 与 gbro-collage-broll 出现在同一篇盘点中（6 赞 / 17 收藏）；仓库 [YeJe-cpu/SeeCut](https://github.com/YeJe-cpu/SeeCut) 现 541★，PolyForm Noncommercial 1.0.0（商用需另获授权）。2026-10-30 之后未见推送。

## When to use
手头有 20–30 秒竖屏半身口播（真人或数字人），想自动精剪成带动效的网感短视频，并可选导出剪映分层草稿再手工微调时用。核心技能依赖 Antigravity CLI（`agy`）做「看自己的成片并返工」，以及 HyperFrames 渲染。不要用于商业项目，除非已取得授权。

## What it does
可加载技能 `skill/seecut`：理解素材、在画面里找证据、编排镜头、用 HyperFrames 渲染，再用视频模型审查自己的成片并迭代，最后交给你看。仓库另外提供数字人前置流程（可换工具）和可选的剪映草稿导出。安装前先跑 `zsh skill/seecut/scripts/preflight.sh`。部分素材引用了 HyperFrames 组件（Apache-2.0）；剪映无头方案正在迁移。

## Recipe / links
- Repo: https://github.com/YeJe-cpu/SeeCut（541★，PolyForm Noncommercial 1.0.0）
- 技能目录：https://github.com/YeJe-cpu/SeeCut/tree/main/skill/seecut
- 安装：把 `skill/seecut` 放到 `~/.claude/skills/`（或你的 agent 的 skills 目录），先跑 `zsh skill/seecut/scripts/preflight.sh`，再 `/seecut 素材：<文件夹>`
- 核心依赖：Antigravity CLI（`agy`，需支持地区的 Google 账号）、HyperFrames CLI、ffmpeg、Node 22+、Python 3、faster-whisper、playwright-core

## Why it made the cut
有可加载技能、预检脚本和「先渲染再自己看片返工」的完整流程，541★，中英文文档清楚。许可以非商业为主，依赖较重，仓最近推送停在 2026-10-30；本窗来自盘点帖漏收。
