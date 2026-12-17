# GPT Code Video Skills（Video Code Studio：视频逆向拆解 + 纯代码动画 + 662 个视频技能路由）

**Tags:** video, code-animation, reverse-engineering, prompts, remotion, hyperframes, manim, chinese, skill-pack
**Source:** [@CreativeAiNinja](https://x.com/CreativeAiNinja/status/2132294899315683348) · 2026-12-14 10:01（Asia/Shanghai）；另见 [@JarvissRadar](https://x.com/JarvissRadar/status/2132272853617922214)
**Engagement:** 仓库 [zhenbai123/GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills) 518★，MIT。2026-12-12 建仓。上一轮列为观察项（当时 434★）。

## When to use
要拆解一条参考视频并反推提示词、用纯代码做动画 / 宣传片 / 讲解片，或从大量开源视频技能里挑合适的一个时用。

## What it does
- 三种模式：(1) 逆向拆解参考视频，判断实拍 / AI / 3D / 2D / 代码渲染，反推文生图、图生视频或纯代码动效规格，输出 VIDEO.md 复刻方案；(2) 用 HTML5 Canvas / Remotion / HyperFrames / Manim / Three.js / FFmpeg 生成动画；(3) 在 662 个视频技能中按分类、星数、技术栈和安全评级检索选型。
- 内置零依赖脚本 `scripts/reverse_video_probe.py`（切镜、抽帧、音轨探测）和 `scripts/query_skills.py`（本地检索）。
- 662 技能库来自 zhuyansen/awesome-claude-video-skills 的 2026-12-11 快照；逆向内核融合 JuneYaooo/rea-video（Apache-2.0）。目录中有 22 项标为 CAUTION。

## Recipe / links
- Repo: https://github.com/zhenbai123/GPT-code-video-skills
- 技能文件：[`SKILL.md`](https://github.com/zhenbai123/GPT-code-video-skills/blob/main/SKILL.md)
- 安装：克隆仓库到所用 agent 的技能目录，或导入 `SKILL.md`

## Why it made the cut
三种模式和脚本都可验证，MIT，星数从 434 涨到 518。它主要是整合与路由他人技能的合集，使用其中单项时仍需看原项目许可。
