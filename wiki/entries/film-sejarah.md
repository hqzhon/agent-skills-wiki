# film-sejarah（让编程 Agent 全链路自动导演 1–10 分钟历史/传说短片的 Agent Skill）

**Tags:** video, filmmaking, storytelling, tts, whisper, ffmpeg, audio, claude-code, codex, mit, skill
**Source:** [@superfang119](https://x.com/superfang119/status/2136429360488059265) · 2026-12-25 19:50（Asia/Shanghai）
**Engagement:** 原帖 ❤️3 · 🔖5；仓库 [setyamickala/film-sejarah](https://github.com/setyamickala/film-sejarah)（34★，MIT）。

## When to use
想让 Claude Code、Muse Code 或 OpenAI Codex 以代码闭环自动制作 60 秒到 10 分钟的历史、人物或传说类 AI 短片，避免在剪映里手动拼接几十个视频片段、对口型、配字幕和调音量时使用。

## What it does
- **先报预算+测样片再跑全片**：遵循 Agent Skills 规范，接到主题与画幅（如 21:9 宽银幕）后，先做史实核查、拆解分镜与预算评估，并生成样片经用户确认再批量渲染。
- **多模态全链路代码装配**：自动串联 AI 视频片段生成、角色对白口型、旁白切句（`whisper-cli`）与字幕、代码合成配乐、片名卡/转场以及 `-14 LUFS` 响度标准混音，直接输出成片 MP4。
- **附真实完整成片案例**：仓库内置 5 分钟《Malin Kundang》实测案例（48 段 AI 视频、21 句角色对白），流程与脚本完全可复核（注：指令原文为印尼语，可配合英文/中文提示词复用架构）。

## Recipe / links
- Repo: https://github.com/setyamickala/film-sejarah
- Install: 遵循 [agentskills.io](https://agentskills.io/specification) 规范，将仓库按 README 装入 Claude Code / Muse Code / Codex 技能目录

## Why it made the cut
MIT 开源且带完整 5 分钟真实成片工程，展示了「预算前置确认 + 样片门禁 + 多模态代码闭环成片」的完整长视频 Agent 编排范式。
