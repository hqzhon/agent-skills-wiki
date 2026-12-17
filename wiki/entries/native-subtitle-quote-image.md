# native-subtitle-quote-image（视频字幕长图：台词定位、精确取帧、拼图与逐张质检）

**Tags:** video, subtitles, quote-image, long-image, chinese, content, skill
**Source:** [@zhongxin1083416](https://x.com/zhongxin1083416/status/2133386801440284858) · 2026-12-17 10:20（Asia/Shanghai）
**Engagement:** 推荐帖互动低。仓库 [chengyi-ai/native-subtitle-quote-image](https://github.com/chengyi-ai/native-subtitle-quote-image)，3,052★，MIT，`skills/native-subtitle-quote-image/SKILL.md`。

## When to use
想把本地视频或自己有权处理的在线视频（如 YouTube）做成 3:4 或保留原比例的字幕金句长图，用于图文发布时。

## What it does
- 流程：获取来源 → 文字稿定位 → 选句 → 精确取帧 → 紧凑裁切 → 拼图 → 逐张质检
- 两种模式严格分开：原生字幕模式只裁切画面里已烧录的字幕，不 OCR 重绘；脚本字幕模式把审核过的台词画到真实帧上，并标明是后期字幕
- 用户没指定模式时先询问；不悄悄从原生模式切到绘制模式
- 技能可在 Codex、Claude Code 里一句话调用，Python 脚本也可单独运行

## Recipe / links
- `git clone https://github.com/chengyi-ai/native-subtitle-quote-image.git`
- `cp -R native-subtitle-quote-image/skills/native-subtitle-quote-image ~/.codex/skills/`（Claude Code 换成 `~/.claude/skills/`）

## Why it made the cut
满足 ①②③④：步骤完整、两种字幕模式边界清楚，场景明确，仓库 3,052★、MIT，可验证。
