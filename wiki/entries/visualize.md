# Visualize（一句话做成可验证的互动讲解）

**Tags:** visualization, explainer, threejs, education, skill
**Source:** [@aaryangajulaa](https://x.com/aaryangajulaa/status/2128340897297527000) · 2026-12-03
**Engagement:** 作者第一方介绍帖互动很低（0 赞）；仓库 [Aaryan1524/Visualize](https://github.com/Aaryan1524/Visualize) 现 208★，MIT。2026-12-03 仍有推送。需要 Node.js 24+。

## When to use
想把一个概念做成「能点、能听、能对照模型」的互动讲解时用：物理对象、机器、流体/热/光学装置走三维剖视；算法、协议、数据结构、金融或电路走二维触觉仪器风界面。不要拿它当普通幻灯片或装饰性 3D。

## What it does
仓库本身就是技能目录。请求会被路由到两个引擎之一：Engine A 用 Three.js 正交哑光黏土风做物理对象的 3D CAD 剖视；Engine C 用 Braun/Rams 风格的开关、滑轨和圆弧讲解抽象系统。播放器带 Kokoro 旁白、以 `simModel` 为唯一数据源的遥测，以及两次独立全新上下文的终审。README 强调用无头 Chrome 对照正在运行的模型做验证，而不是让模型空写动画。

## Recipe / links
- Repo: https://github.com/Aaryan1524/Visualize（208★，MIT）
- 技能：https://github.com/Aaryan1524/Visualize/blob/main/SKILL.md（仓库根目录即为技能文件夹）
- 安装（先克隆到对应 skills 目录，再 `npm install`）：
  - Claude Code：`git clone https://github.com/Aaryan1524/Visualize.git ~/.claude/skills/visualize && cd ~/.claude/skills/visualize && npm install`，然后 `/visualize`
  - Codex：`git clone https://github.com/Aaryan1524/Visualize.git ~/.agents/skills/visualize && cd ~/.agents/skills/visualize && npm install`
  - Antigravity CLI：`git clone https://github.com/Aaryan1524/Visualize.git ~/.gemini/config/skills/visualize && cd ~/.gemini/config/skills/visualize && npm install`
- 需要 Node.js 24+。

## Why it made the cut
第一方可安装技能，SKILL.md、评测和示例齐全，208★、MIT，场景从「做一张讲解图」推进到「有模型、有旁白、有独立验收」。本窗介绍帖几乎无互动，按仓库质量收录。
