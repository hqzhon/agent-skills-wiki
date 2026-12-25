# JJ Koubo（本地优先口播视频剪辑与动态字幕封面包装 Skill 集合 kbcut）

**Tags:** video, talking-head, editing, whisper, ffmpeg, hyperframes, subtitles, zh, codex, skill
**Source:** [@yuanyao001](https://x.com/yuanyao001/status/2135213234638708881) · 2026-12-22 11:18（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [darrenli6/JJKoubo](https://github.com/darrenli6/JJKoubo)（42★ / 11 forks）。

## When to use
需要批量剪辑口播、访谈、知识分享类以人声为核心的视频，希望在本地项目目录内一站式完成语音转写、去静默与口头禅、钩子前移、动态字幕包装和独立封面生成时加载。

## What it does
- **双技能模块化架构（`kbcut` + `kbcut-style`）**：主 Skill `kbcut` 负责端到端剪辑流程，启动时自动解析同级样式 Skill `kbcut-style`（并预留 `kbcut-*` 兄弟扩展结构）。
- **先确认规格再渲染**：正式转写和渲染前先与用户确认画幅比例（9:16、3:4、1:1 等）、视觉风格（含 `founder-interview` 预设）、创作者档案、字体、裁切方案与钩子策略。
- **全本地产物交付**：串联 Whisper 转写、FFmpeg 重剪与 HyperFrames 合成，输出去冗余后的 `*_optimized.mp4`、带动态字幕与进度条的 `*_packaged.mp4`、独立构图的 `*_cover.png`，以及保留可迭代记录的 `kbcut工作文件/`。

## Recipe / links
- Repo: https://github.com/darrenli6/JJKoubo（42★ / 11 forks，含中英文 README）
- 安装：将 `skills/kbcut` 与 `skills/kbcut-style`（连同各自 `SKILL.md`、`agents/`、`assets/`、`references/`、`scripts/`）复制或软链到 `~/.codex/skills/` 或兼容 Agent 的 skills 目录，调用示例：`Use $kbcut to edit /absolute/path/to/video.mp4`。

## Why it made the cut
42★ / 11 forks，面向中文口播与访谈创作者的真实本地工作流，产物结构与扩展设计（`kbcut-*` 家族）非常清晰，全程本地优先无云端锁定。
