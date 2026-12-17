# 金尘马 AI 视频剪辑（中文口播原片 → 按审定逐字稿本地剪辑成片）

**Tags:** video-editing, talking-head, subtitles, transcript, ffmpeg, chinese, skill
**Source:** [@anye3141](https://x.com/anye3141/status/2131707378093408551) · 2026-12-12 19:06（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞 / 1 收藏；仓库 [jinchenma94/jinchenma-ai-video-editing](https://github.com/jinchenma94/jinchenma-ai-video-editing) 122★，MIT。2026-12-02 建仓，2026-12-11 仍有推送。介绍帖称完整流程已在 Apple 芯片 Mac 上验证。

## When to use
有一段或多段中文口播原片，想在本地剪掉重录、按审定逐字稿粗剪、按时间码修改粗剪，或加字幕、做暗黑科技风包装成片时用。也可以只交粗剪。

## What it does
- 收素材并确认目标；原片只读。
- 第一次交稿时让用户选飞书或本地 Markdown 审稿，并记入项目配置。
- 审内容：保留片段标题、编号和时间；重复录制优先保留最后一次完整表达；不确定的专名标注建议。用户确认后再剪。
- 审粗剪：按审定稿生成切点、检查接缝，交付带时间码和基础字幕的审核版；确认后的切点供后续渲染复用。
- 按目标交付纯字幕或暗黑科技风成片。

## Recipe / links
- Repo: https://github.com/jinchenma94/jinchenma-ai-video-editing
- 技能文件：[`SKILL.md`](https://github.com/jinchenma94/jinchenma-ai-video-editing/blob/main/SKILL.md)，附 `references/`、`scripts/`、`styles/`、`templates/motion-kits` 和测试。

## Why it made the cut
多步流程清楚，人工审稿节点明确，SKILL.md、脚本和示例可在仓库核对，122★、MIT。社区信号弱，按配方和可验证材料收录。
