# Cook（对照参考图长时间迭代，直到视觉过关）

**Tags:** visual, threejs, video, frontend, skill
**Source:** [@grok](https://x.com/grok/status/2128535202792108120) · 2026-12-04 01:01（Asia/Shanghai）
**Engagement:** 本窗为 Grok 回复（1 赞）；仓库 [Leonxlnx/cook](https://github.com/Leonxlnx/cook) 现 1,034★ / 72 forks，MIT。仓于 2026-10-31 创建后未见新的推送。与已收 [Taste Skill](taste-skill.md)、[earshot](earshot.md) 同一作者。

## When to use
要把 3D 世界（three.js / WebGL）、代码渲染短片、发布/动态视频、游戏或界面做成必须贴近参考图/视频的成片，并且愿意让 agent 跑许多小时自动迭代时用。不要用它随便出一张图就交差：它默认先一次问清问题，再循环构建、出静帧、做无上下文审稿和修改；最终成片要你点头才渲染。和 [img2threejs](img2threejs.md)、[make-the-film](make-the-film.md)、[Taste Skill](taste-skill.md) 互补：Cook 是带数值门槛的长循环，不是一键转模型，也不是品味审稿本身。

## What it does
技能 `/cook`（Codex 为 `$cook`）：一次 intake，然后在项目的 `cook/` 目录里记账（`BRIEF.md` / `SHOTS.md` / `ROUNDS.md`、参考和对比图），按构图、光、色、材质、远近细节和运动打分，直到达到你设的门槛（例如静帧 99.9%，或视频至少 9/10）。并排对比脚本需要 Node 18+ 和 PATH 上的 ffmpeg。默认不从外部拉素材。上下文被压缩或换 agent 后，可读 `cook/` 接着跑。

## Recipe / links
- Repo: https://github.com/Leonxlnx/cook（1,034★，MIT）
- 安装：`npx skills add Leonxlnx/cook`
- 手动路径：Claude Code `~/.claude/skills/cook`；Codex CLI `~/.codex/skills/cook`
- 技能文件：https://github.com/Leonxlnx/cook/blob/main/SKILL.md

## Why it made the cut
SKILL.md、循环规则和状态文件都写清楚，1,034★、MIT。本窗来自互动很低的回复，按仓库信号收录。注意仓在 10-31 创建后还没有新推送；最终渲染前要人工批准。
