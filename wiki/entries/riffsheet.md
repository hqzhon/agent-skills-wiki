# riffsheet（逐帧拆解短视频，写出可复刻的镜头表）

**Tags:** video, short-form, ffmpeg, analysis, skill
**Source:** [@jllkm11197](https://x.com/jllkm11197/status/2126914874563277184) · 2026-11-29 13:43（Asia/Shanghai）
**Engagement:** 本窗介绍帖 11 赞 / 11 回复 / 1 书签，作者附了自制演示视频。仓库 [riffkit/riffsheet](https://github.com/riffkit/riffsheet) 现 7★，MIT；2026-11-27 开源，本地离线跑，不需要账号。

## When to use
手里有一条大约一分钟内的短视频文件（TikTok / Reels / Shorts / 广告），想让编码 agent **按镜头拆开：剪切点、字幕时间、响度、词级时间由工具实测，画面内容由 agent 看图来写**，最后得到一份「这条为什么能留住人、复刻时必须保留什么」的 riffsheet。它不负责下载视频链接，也不自己判断音乐或语气。和已收的 [AutoClip](autoclip.md)（把长视频切成成片）或 [Moodreel](moodreel.md)（量风格再写成新片）不同：这边是分析别人的成片，给你一份可执行的拆解。

## What it does
技能目录是 `skills/riffsheet`。本地工具先测量剪切、静止、字幕、图形、响度和词级时间，再按规定把该看的静帧铺给 agent；agent 写判断，工具把两边合成：

- `riffsheet.md`：给人读的逐镜说明
- `riffsheet.json`：完整数据（见仓库 `schema/`）

依赖 ffmpeg 7+ 和 Python 3.9+。语音识别走可选的 `faster-whisper`：技能写明，若判断旁白重要且尚未安装，会先告诉你下载、磁盘、时间和网络成本，得到你同意才装。作者提醒：主要针对约一分钟的短视频；超过三分钟会警告会变慢；一条大约要跑 4–8 分钟，用的是你自己 agent 的额度；结果以英文版为准。

## Recipe / links
- Repo: https://github.com/riffkit/riffsheet（7★，MIT）
- 技能正文：[skills/riffsheet/SKILL.md](https://github.com/riffkit/riffsheet/blob/main/skills/riffsheet/SKILL.md)
- 安装：
  ```bash
  npx skills add riffkit/riffsheet
  ```
  Claude Code 插件：`claude plugin marketplace add riffkit/riffsheet`，再 `claude plugin install riffsheet@riffsheet`。
- 示例：仓库 `examples/red-carpet/`；准确度说明见 `EVAL.md`。

## Why it made the cut
场景具体，测量和看图分工写得很清楚，有 schema、示例和限制说明，本地 MIT、不用注册。仓很新、星不多，互动也不算高，质量看这份 riffsheet 在你自己的素材上是否站得住。
