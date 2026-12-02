# hd-gif（给 X 用的高清 GIF）

**Tags:** gif, video, ffmpeg, gifski, skill
**Source:** [@JI](https://x.com/JI/status/2127965055329394828) · 2026-12-02 11:16（Asia/Shanghai）
**Engagement:** 第一方发布，14 赞 / 1 转 / 2 回复 / 6 收藏 · [ide/hd-gif](https://github.com/ide/hd-gif) · MIT · 2★

## When to use
要把屏幕录制、演示或片段转成适合发到 X 的高清循环 GIF（网页 15 MB、App 5 MB），并且希望比普通 256 色整图调色盘更顺的时候。

## What it does
技能说明何时用、怎么跑，真正干活的是 `scripts/make-gif`：按 30 fps 抽帧、缩到不超过 1920×1080（不放大），再用 gifski 做逐帧调色盘和时域抖动，从最高画质往下试，直到文件落进大小上限。脚本也可脱离 agent 单独运行。仓库带能复现 SKILL.md 里测量数据的 `benchmark/`，以及 `claude plugin eval` 格式的 `evals/`。

## Recipe / links
- Repo: https://github.com/ide/hd-gif （MIT，2★；2026-12-02 新建）
- 依赖：`brew install ffmpeg gifski jpeg-xl`（需要 `ssimulacra2`；在 macOS 上测过，HDR 转换依赖 VideoToolbox）
- 安装：`git clone https://github.com/ide/hd-gif.git ~/.claude/skills/hd-gif`（其他 agent 把带 SKILL.md 的目录放到自己的 skills 路径）
- 用法：`scripts/make-gif recording.mov`；`--max-size 5` 对应 X 移动端上限
- 入口：[SKILL.md](https://github.com/ide/hd-gif/blob/main/SKILL.md) · [scripts/make-gif](https://github.com/ide/hd-gif/blob/main/scripts/make-gif)

## Why it made the cut
第一方发布，有可运行脚本、评测和基准，而不是只写「用 gifski」。星数还少，但材料和场景都能核对。和已收录的 [GIF 工厂](gif-factory.md)（画表情包/短片）不是同一件事：这条专做「视频 → 适合发 X 的高清 GIF」。
