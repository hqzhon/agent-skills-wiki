# 人话解码器（把通稿和话术讲成人话）

**Tags:** chinese, writing, media-literacy, fact-check, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2129145095643619555) · 2026-12-05 17:25（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞；仓库 [duyunzhoudyz/dyz-plain-talk-decoder](https://github.com/duyunzhoudyz/dyz-plain-talk-decoder) 现 180★，MIT。2026-11-24 建仓，2026-11-25 推送 v0.1.0。

## When to use
要把中文通稿、公众号、产品/保险宣传、招聘 JD、热搜帖或视频，剥掉套话和包装、用白话讲清事实、潜台词和可信度时用。直接粘贴正文即可，不需要 API key；链接抓取、字幕和转写是可选增强。

不要用它做翻译、润色或代写，也不要把它当成医疗、投资、法律的最终意见——技能只标风险和该追问的问题。没读到原文时禁止假装看过。

## What it does
[`dyz-plain-talk-decoder/SKILL.md`](https://github.com/duyunzhoudyz/dyz-plain-talk-decoder/blob/main/dyz-plain-talk-decoder/SKILL.md) 按 M1–M5 五本手册路由：官方通稿、利益方话术、AI 洗稿排雷、深度脱水、社媒热点降噪。默认先确认材料完整性，再分类解码；能联网才把已读到来源正文的说法标成已核实，离线必须标明未核查。用户画像只留在本地，且不得传入抓取或分享卡脚本。作者把当前版本明确写成「中文文本主路径就绪」，不是全平台验收版。

## Recipe / links
- Repo: https://github.com/duyunzhoudyz/dyz-plain-talk-decoder（180★，MIT）
- 技能：https://github.com/duyunzhoudyz/dyz-plain-talk-decoder/blob/main/dyz-plain-talk-decoder/SKILL.md
- 安装：把仓库里的 `dyz-plain-talk-decoder/` 目录拷到 Claude Code 的 `~/.claude/skills/`，或 Codex / Cursor 的 `~/.agents/skills/`。只贴文字即可使用；要抓链接再在该目录安装 `requirements.txt`（Python 3.10+）。装好后对助手说「讲人话，帮我看看这篇……」。

## Why it made the cut
有清晰使用场景、分模式手册、证据边界和本地画像护栏，仓库已有 180★ 可核对。v0.1.0 仍是中文文本主路径，作者也写明了未完成的实装缺口；高风险领域不能代替专业意见。
