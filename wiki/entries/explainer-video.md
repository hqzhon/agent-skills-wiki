# Explainer Video（kaomei：纯代码绘制的讲解片 / 3D 发布视频技能）

**Tags:** video, explainer, motion-graphics, 3d, three-js, webgl, faceless-youtube, launch-video, skill
**Source:** [@AveryRunsAI](https://x.com/AveryRunsAI/status/2130374535106928899) · 2026-12-09 02:50（Asia/Shanghai）
**Engagement:** 介绍帖 25 赞 / 35 收藏；仓库 [kaomei/explainer-video](https://github.com/kaomei/explainer-video) 122★ / 29 forks，MIT，12-06 建库。

## When to use
要把一个选题、文章、脚本、配音或 GitHub 仓库做成 1080p 讲解片 / 无脸 YouTube 纪录片 / 3D 产品发布视频（16:9 或 9:16），并且不想花图像 / 视频生成 API 费用时用。

## What it does
- 画面全部由确定性代码绘制（HTML5 + Canvas + SVG + Three.js / WebGL / GLSL），本地渲染 1080p H.264，音频按 -14 LUFS 母带处理。
- 100 个模板，分 8 类：调查类纪录片、聚光灯地图、3D 财富大厦、视觉随笔、Three.js 设备展示、液态玻璃、GLSL 黑洞、Shorts 倒计时等。
- 零配置快捷路径：`npx github:kaomei/explainer-video <owner/repo>` 把仓库直接做成 3D 发布视频。
- 自定义制作 5 步：选风格与画幅 → 写留存优先的旁白与分镜 → 写确定性场景 HTML → 强制双画幅回看质检 → 混音（-14 LUFS）并渲染 1080p MP4；含神经 TTS 与程序化音效。

## Recipe / links
- Repo: https://github.com/kaomei/explainer-video
- 技能目录：`skills/explainer-video/SKILL.md`；风格索引 `styles/INDEX.md`
- 安装（README）：`git clone https://github.com/kaomei/explainer-video.git && npm install`，再把 `skills/explainer-video` 接入 agent；或直接让编码 agent 按 README 安装。
- 在线演示：https://kaomei.github.io/explainer-video/

## Why it made the cut
SKILL.md 写清了触发场景、风格索引和分步流程，100 个代码模板可本地渲染、零生成 API 成本；仓库 122★，介绍帖 35 收藏。与同作者已收的 Stickman Video Director 是不同仓库：那条是火柴人动画，这条是代码绘制的讲解 / 发布片。介绍帖偏「爆款」营销口吻，收录依据是仓库本身。
