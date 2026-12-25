# AI 短片导演（ai-short-film-director）

**Tags:** video, filmmaking, storyboard, direction, review, zh, claude-code, codex, skill
**Source:** [@harold_luo_ai](https://x.com/harold_luo_ai/status/2134906143684387258) · 2026-12-21 14:57（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [1248499257/ai-short-film-director](https://github.com/1248499257/ai-short-film-director)（MIT）。

## When to use
用 Claude Code、Codex 等编程助手配合视频生成模型制作 AI 叙事短片时加载——适合写分镜与生成提示词、设计试拍、接手续剪、按时间码诊断「后半段很怪 / 打得不够紧」等节奏问题、做配乐验收或发布复盘。仅做格式转换或批量字幕无需启用。

## What it does
- **总管 `SKILL.md` + 5 份制作手册**：把导演判断拆解成可执行的剧本、试拍、续剪与节奏诊断流程，明确「先核对实际成片、声轨版本与交接记录，不凭文件名或自评猜进度」。
- **本地审片脚本（171 行 `reel.py`）**：辅助按时间码定位转折与动作问题，把主观观感转成可拍、可复检的修改清单。
- **反例示范**：附 `examples/paper-wall.md` 等短例，演示如何定位穿帮与空间跳切。

## Recipe / links
- 仓库：https://github.com/1248499257/ai-short-film-director
- 安装（Claude Code / Codex）：
  - Claude Code：将含 `SKILL.md` 的 `ai-short-film-director` 目录放到 `.claude/skills/ai-short-film-director/`（项目级）或 `~/.claude/skills/ai-short-film-director/`（个人级），会话中调用 `/ai-short-film-director`。
  - Codex：放到 `.agents/skills/ai-short-film-director/` 或 `~/.agents/skills/ai-short-film-director/`，会话中调用 `$ai-short-film-director`。

## Why included
MIT 开源、边界清晰（不绑定特定视频模型或付费平台），把「导演审片」这种高度依赖经验的工作沉淀成总管技能 + 手册 + 本地审片脚本，中文 AI 叙事短片创作者可直接复用。
