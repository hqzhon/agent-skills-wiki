# make-the-film（一句话做短片）

**Tags:** video, creative-coding, animation, shaders, skill
**Source:** [@RoundtableSpace](https://x.com/RoundtableSpace/status/2127972272761938002) · 2026-12-02 11:45（Asia/Shanghai）
**Engagement:** 10 赞 / 1 转 / 5 回复 / 14 收藏 · [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) · Apache-2.0 · 247★

## When to use
要用编码 agent 从一两句简报做出带画带声的短片、片头或 showreel，而且不想走视频生成模型、Blender 或 Remotion 的时候。

## What it does
一条 57 行的 SKILL.md，管的是工作方式而不是题材：先找到「发生了一件什么事」，优先试风险最高的那一镜，再出对钟的工作样片，最后验收成片。视觉手段和配乐由 agent 自己写渲染器（Python / NumPy / OpenGL·GLSL 等）并在同一时钟上合成音频。展示片覆盖水墨、像素、体素、黏土定格、体积毛发和光线步进等，全部用代码写成。创意选择留给 agent。

## Recipe / links
- Repo: https://github.com/JamesDimachkie/make-the-film （Apache-2.0，247★）
- 安装：`npx skills add JamesDimachkie/make-the-film`
- 也可把 [skills/make-the-film/](https://github.com/JamesDimachkie/make-the-film/tree/main/skills/make-the-film) 拷进 `~/.claude/skills/` 或 `~/.agents/skills/`
- 入口：[skills/make-the-film/SKILL.md](https://github.com/JamesDimachkie/make-the-film/blob/main/skills/make-the-film/SKILL.md)

## Why it made the cut
可安装 SKILL.md、安装命令和展示成片都在，工作流写得很具体（先试最难的镜头、画和声音对同一时钟），不是模板抽卡。仓 247★，介绍帖收藏多于点赞。与走视频模型的成片技能、以及 [motlab](motlab.md) / [Claude Shorts Skills](claude-shorts-skills.md) 这类代码渲片路线互补。
