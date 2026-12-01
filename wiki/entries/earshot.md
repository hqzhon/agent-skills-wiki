# earshot（用代码给 agent 渲音效，还能替你听）

**Tags:** audio, sfx, sound-design, mcp, offline, skill
**Source:** [@shaojiu1212](https://x.com/shaojiu1212/status/2127582961511850379) · 2026-12-01 09:58（Asia/Shanghai）
**Engagement:** 本窗介绍帖无互动；仓库 [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) 现 6,168★ / 447 forks，MIT。与已收 [Taste Skill](taste-skill.md) 同一作者。官网可在浏览器里试听全部 922 条设计。

## When to use
给界面、游戏、动画或片子配音效，但手里没有现成录音、也不想调用云端音频模型时用：用平常话说要什么声音，它在你电脑的 CPU 上用代码渲出来。也适合在 agent 听不见的情况下，让它比较候选、找干净片段、检查成片声轨。和已收录的 [Lumina SFX](lumina-sfx.md)（本地可编辑音效库）、[sfx-skill](sfx-skill.md)（合成 + CC0 采音）互补：这条不在仓库里放音频文件，按设计目录渲染新的 take。

## What it does
两个可加载技能（`earshot` 和 `real-sound`），外加命令行、Python 包、20 个工具的 MCP，以及 Claude Code 插件：

- `earshot make`：922 个设计（384 组），覆盖界面音、日常 Foley、环境底噪、游戏音、芯片音、鼓点和少量短循环；其中 309 个从公有领域录音学来。仓库不存放音频文件，每次都是新的 take
- `earshot build`：目录没有的声音，用口语点名部件拼成食谱，再用聆听模型判断合不合、还差什么；另带 99 条现成食谱
- 聆听、对画配音、按听写搜合成代码（`forge`）等是可选 extras
- 基础安装只走 CPU，不下载模型；写 ogg / mp3 / m4a / webm 需要本机 ffmpeg（wav / flac 不用）

注意：PyPI 上的包名 `earshot` 属于另一个项目，必须从 GitHub 安装。

## Recipe / links
- Repo: https://github.com/Leonxlnx/earshot（6,168★，MIT）
- 试听站：https://leonxlnx.github.io/earshot-site/
- 技能与工具：

```bash
npx skills add Leonxlnx/earshot
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
```

需要 Python 3.10+。聆听 / MCP 等能力按 README 用 extras（例如 `earshot[listen,mcp]`）。

## Why it made the cut
场景清楚，有可加载技能、CLI / MCP 和完整配方；6,168★，MIT，作者也是已收 Taste Skill 的维护者。本窗介绍帖本身没有热度，按仓库信号收录。
