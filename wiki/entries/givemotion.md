# givemotion（HTML + CSS + JS 写动效视频：agent 自己看帧、改错、渲染 MP4）

**Tags:** video, motion-graphics, html, animation, launch-video, explainer, render, skill
**Source:** [@samsom32450](https://x.com/samsom32450/status/2130900182116212905) · 2026-12-10 13:39（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞；仓库 [givemotion/givemotion](https://github.com/givemotion/givemotion) 424★ / 53 forks，MIT；作者 Leonardo Grigorio。

## When to use
让编码 agent（Claude Code、Codex、Cursor 等）做发布片、讲解片、动态图表、竖屏短片、UI / 产品演示、字幕条、片头片尾等动效视频，并导出 MP4 / WebM / ProRes / GIF。它做的是代码驱动的动效，不生成实拍画面；重 3D 场景没有 GPU 会渲染慢。

## What it does
- 一个视频就是一个 HTML 文件，每帧是这个页面在某一时刻的状态；CSS 动画、Web Animations、canvas、WebGL 都跑在虚拟时钟上，同样输入得到同样视频。
- 循环：定调（look、字体系统、运动语言、镜头表）→ 先做 2–3 张静态关键帧当海报判断 → 写动效并用 `npx givemotion check` 查错 → `npx givemotion review` 按 brief 逐拍核对、给 critic 子代理挑问题 → `npx givemotion render` 出片。
- 核心 SKILL.md 之外按需读 1–3 份技法配方；改稿时只改你点名的部分。
- 官网 givemotion.org 有 12 种风格示例和研究论文。

## Recipe / links
- Repo: https://github.com/givemotion/givemotion
- 技能：`skills/givemotion/SKILL.md`
- 安装（介绍帖）：
  ```bash
  npm install givemotion
  npx givemotion skill --global
  npx givemotion init my-video
  npx givemotion doctor
  ```
- 依赖：Node.js 20+、FFmpeg、Chrome。

## Why it made the cut
确定性渲染的动效引擎 + 自检 / 审片闭环，配方按技法拆分、渐进加载；424★、MIT、零 npm 依赖。与 HyperFrames、Remotion 类技能互补：这条强调「静态关键帧先当海报判断」和按 brief 逐拍审片。
