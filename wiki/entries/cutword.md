# CutWord 剪字（macOS 离线按文字剪口播视频 + CLI + Agent Skill）

**Tags:** video, editing, talking-head, macos, transcription, cli, chinese, skill
**Source:** [@GitHub_Daily](https://x.com/GitHub_Daily/status/2132377571363090888) · 2026-12-14 15:30（Asia/Shanghai）
**Engagement:** 介绍帖 7 赞 / 9 收藏；仓库 [wang-builds/cutword](https://github.com/wang-builds/cutword) 13★，MIT。

## When to use
在 Apple Silicon Mac 上剪口播或教程视频，想删掉停顿、口头禅和说错重录的片段，又不想装大型 Python / Whisper 环境时用。

## What it does
- 2.2 MB 的原生 Swift 应用，调用苹果芯片自带语音引擎，离线把视频转成文字，像改文档一样删字剪片。
- 自动切掉 0.45 秒以上的静音，保留 120 毫秒呼吸并加 8 毫秒过渡；标出重录废句和中英口头禅。
- 可导出纯净视频和字幕或时间轴。自带命令行工具和 Agent Skill，便于让 agent 调用。

## Recipe / links
- Repo: https://github.com/wang-builds/cutword
- 技能文件：[`skills/cutword/SKILL.md`](https://github.com/wang-builds/cutword/blob/main/skills/cutword/SKILL.md)
- 安装：`brew install --cask wang-builds/tap/cutword`；需要 macOS 14+ 和 Apple Silicon。

## Why it made the cut
本地离线、参数具体，附 CLI 和技能文件，MIT。
