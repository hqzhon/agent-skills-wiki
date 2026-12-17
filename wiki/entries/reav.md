# reav（Reverse Engineer Any Video：带时间码证据地拆解任意视频，并写出复刻配方）

**Tags:** video, reverse-engineering, pacing, editing, recipe, skill
**Source:** [@JarvissRadar](https://x.com/JarvissRadar/status/2133162679413920077) · 2026-12-16 19:29（Asia/Shanghai）
**Engagement:** 合集帖互动低。仓库 [kunchenguid/reav](https://github.com/kunchenguid/reav)，298★，MIT，`skills/reav/SKILL.md`。

## When to use
看到一条效果好的发布片、MV 或广告，想知道它为什么成立（镜头数、停留时长、卡点、光线、声音），并据此做一条类似的片子时。

## What it does
- 拆解视频的 hook、节奏、剪辑、运镜、画面风格、文字和声音，给出带时间码的证据
- 输出一份可执行的「复刻配方」，供后续制作使用
- 以 `npx skills` 包形式发布，没有单独的 reav 包或 MCP server

## Recipe / links
- `npx skills add kunchenguid/reav -g`；指定 agent 可加 `-s reav -a claude-code`（或 codex、cursor、gemini-cli、github-copilot）
- 示例：「/reav look at the apple iphone 18 pro launch video on youtube and make a similar one to announce yourself」

## Why it made the cut
满足 ①②③④：安装和调用方式明确，拆片场景清楚，仓库可验证，有一定星数。
