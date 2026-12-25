# 3D Stickman Animation（基于 Blender 的竖屏火柴人科普/故事短片制作）

**Tags:** blender, animation, video, storyboard, stickman, vertical-video, mp4, skill
**Source:** [@wendy7756](https://x.com/wendy7756/status/2135740503476023364) · 2026-12-23 22:13（Asia/Shanghai）
**Engagement:** ❤️1 🔖1。仓库 [Clara-Vale-Studio/3d-stickman-animation](https://github.com/Clara-Vale-Studio/3d-stickman-animation)。

## When to use
需要把一段短故事、历史或科普脚本制作成竖屏火柴人动画短视频（含分镜规划、角色卡片、3D 场景、运镜、旁白配乐与逐词字幕输出 MP4），或只需在无渲染环境下先出文字分镜与镜头清单时使用。

## What it does
- **环境自检与依赖确认**：通过 `SKILL.md` 引导 Agent 先检测本地 Blender 及音频/字幕渲染依赖，缺项时先询问用户再安装。
- **角色卡 + 3D 场景编排**：将手绘代码化的火柴人角色卡片置入 Blender 3D 场景，结合镜头运动、合成配乐与逐词时间轴字幕产出竖屏成片。
- **双模式工作流**：支持完整 MP4 渲染，也支持纯文本分镜规划与离线预演。

## Recipe / links
- Repo: https://github.com/Clara-Vale-Studio/3d-stickman-animation
- SKILL.md: https://raw.githubusercontent.com/Clara-Vale-Studio/3d-stickman-animation/main/SKILL.md
- 典型触发提示词（适用于 Claude Code / Codex / Antigravity）：
  > Help me install https://github.com/Clara-Vale-Studio/3d-stickman-animation for the assistant I'm using. Read SKILL.md, run the setup check and tell me what's missing for a storyboard and a finished MP4. Ask before installing dependencies.

## Why it made the cut
面向竖屏科普/故事短视频的端到端开源 Agent Skill，`SKILL.md` 规范清晰，兼顾纯分镜规划与 Blender 3D 成片生产。
