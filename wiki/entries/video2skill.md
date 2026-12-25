# video2skill（教程视频字幕 → 带时间戳可核验 SKILL.md）

**Tags:** video, captions, skill-authoring, runbook, mcp, cli, offline, meta-skill
**Source:** [@bbdgtr](https://x.com/bbdgtr/status/2135546050916278610) · 2026-12-23 09:20（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [sldgtr/video2skill](https://github.com/sldgtr/video2skill)。

## When to use
想把技术教程视频的字幕沉淀成可复用的 `SKILL.md` 或运维 runbook，同时要求每一步都能按时间戳回查原视频、且转换过程中绝对不自动执行任何外部命令时使用。

## What it does
- **字幕转带时间戳 Skill**：将教程字幕解析为结构化步骤与 `SKILL.md`，每步保留原视频时间戳方便人工抽检防遗漏。
- **安全零执行**：明确不执行从字幕中提取出来的任何 shell 命令。
- **离线可用 + 多入口**：提供无 API Key 的离线 CLI demo，同时支持 CLI 与 MCP Server 接入。

## Recipe / links
- Repo: https://github.com/sldgtr/video2skill（含简体中文 README）

## Why it made the cut
把“看视频学操作”直接转成“带时间戳可审计的 SKILL.md”，且坚持离线可跑与零自动执行的安全边界，是非常实用的元技能生产工具。
