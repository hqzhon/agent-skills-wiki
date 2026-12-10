# khazix-skills（数字生命卡兹克）

**Tags:** skill-pack, chinese, writing, research, docs-hygiene, goal-setting
**Source:** [@laogeai](https://x.com/laogeai/status/2120839297473679678) · 2026-11-12
**Engagement:** 帖子互动低 · KKKKhazix/khazix-skills ~22.2k★ · MIT

## When to use
用 Claude Code / Codex / Cursor 等 40+ 支持 Agent Skills 的工具，想要一套作者日常跑通过的中文工作流技能：把模糊想法定成目标、做完活整理文档与记忆、研究一个产品/公司、用固定口吻写公众号长文、清理磁盘。

## What it does
7 个技能：
- **leader**：把一句模糊想法定义成清晰目标，让 AI 拿着跑几个小时到完成
- **neat-freak**（`/neat`）：收工后对齐项目文档、CLAUDE.md、Agent 记忆，并审计规则是否被执行
- **hv-analysis**（横纵分析法）：对产品/公司/概念出万字 PDF 研究报告
- **khazix-writer**：按作者口吻和节奏写公众号长文
- **storage-analyzer**：扫描整机磁盘，三色分级给清理建议，网页一键移废纸篓
- **aihot**：免 Key 拉取 aihot.news 每日 AI 资讯
- **agent-cast**（2026-12 新增）：让你正在用的 AI 编程助手在用户点名或同意时调用本机装的其他助手（Claude、GPT/Codex、Gemini/Antigravity 及支持 ACP 的工具）。5 种场景：各出一份方案、帮我看方案、派活、审改动（问题分高 / 中 / 低，默认最多两轮）、随便问。SKILL.md 很短，调度逻辑在零第三方依赖的 `cast.py`；场景是可改的 Markdown 文件。介绍帖 [@EeAkkzdtv](https://x.com/EeAkkzdtv/status/2130892339237593573)、[@TigerTide1024](https://x.com/TigerTide1024/status/2130857522638868528)

## Recipe / links
- 仓库：https://github.com/KKKKhazix/khazix-skills
- 安装：对 agent 说「帮我安装这个 skill：https://github.com/KKKKhazix/khazix-skills/tree/main/<skill-name>」，或把整个技能目录（含 `references/`、`scripts/`、`assets/`）放进 agent 的 skills 目录
- 只粘 SKILL.md 不够，需保留配套脚本；storage-analyzer 会动本机文件，先读脚本

## Why it made the cut
中文圈高信号（~22k★、MIT），每个技能都有明确触发场景和讲解文章；neat-freak 的「收工对齐文档 + 规则审计」是少见的可复用 meta 流程。
