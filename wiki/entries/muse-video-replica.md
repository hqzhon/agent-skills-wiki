# muse-video-replica（把参考短视频拆成 Meta Muse Video 可执行的复刻提示词包，跑偏时定向返工）

**Tags:** video, muse, replica, ffmpeg, prompt, chinese, skill
**Source:** [@hodu382759](https://x.com/hodu382759/status/2133443965517213760) · 2026-12-17 14:07（Asia/Shanghai）
**Engagement:** 介绍帖 ♥10、🔖16。仓库 [Jasper1277/muse-video-replica](https://github.com/Jasper1277/muse-video-replica)，9★，MIT。

## When to use
手上有原片，想用 Meta Muse Video 复刻出「看得出是同一条」的短视频时：单人或少人、10 秒左右的近景自拍、全身舞、变装卡点、产品展示。不适合大段口播、20 秒以上多人长镜、复杂镜面与手部近景，或原生 4K 商用交付。

## What it does
- 先量数再写词：用 ffprobe / ffmpeg 量参数，用 10% 网格读构图，把抽象描述翻成相机和物理层面可执行的指令
- 两套提示词模板、5 个常见硬坑与定向返工流程
- 与分析类技能分工：先弄清视频怎么做的，再由本技能把它做出来

## Recipe / links
- 仓库：https://github.com/Jasper1277/muse-video-replica（根目录 `SKILL.md`）

## Why it made the cut
满足 ①②③：配方具体、有适用边界，场景清楚，仓库 MIT 可验证。复刻他人视频需注意版权。
