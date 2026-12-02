# Abaqus AI Skills（有限元：建模、求解、验收）

**Tags:** fea, abaqus, engineering, simulation, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2127962548251291866) · 2026-12-02 11:06（Asia/Shanghai）
**Engagement:** 第三方介绍 15 赞 / 2 转 / 3 回复 / 8 收藏；安装说明在[跟帖](https://x.com/CommunismHaruh1/status/2127962617239183828) · [Ohmframe/abaqus-ai-skills](https://github.com/Ohmframe/abaqus-ai-skills) · MIT · 16★

## When to use
本机已安装并授权 Abaqus，想让 Claude Code / Codex / Cursor 等用脚本建模、批量提交、修网格、读日志并提取结果，而不是模拟鼠标点界面的时候。

## What it does
7 个自包含技能，通过 Abaqus Python 接口驱动求解器。包括 `abaqus-model-builder`（JSON 规格生成 `.cae` / `.inp` 并做 datacheck）、`abaqus-odb-extract`（从 `.odb` 抽应力、反力、能量等），以及网格修复、作业排障、碰撞/冲击、传热与成形等。技能要求在引用数字前通过手算、反力平衡或能量平衡等检查。作者声明 7 个案例已在 Abaqus 2023 上跑通，细节在 TEST_REPORT.md。

## Recipe / links
- Repo: https://github.com/Ohmframe/abaqus-ai-skills （MIT，16★）
- 安装：`git clone https://github.com/Ohmframe/abaqus-ai-skills.git`，再按需把 `skills/` 下目录拷到 `~/.claude/skills/` 或项目 `.claude/skills/`
- 给 Codex / Cursor 等读 AGENTS.md 的工具：把仓库放进项目，让根目录索引的相对路径能解析
- 需要本机已安装并授权的 Abaqus（文档写明在 2023 上验证；2024+ 的 Python 3 内核尚未全量宣布）
- 入口：[README](https://github.com/Ohmframe/abaqus-ai-skills) · [skills/](https://github.com/Ohmframe/abaqus-ai-skills/tree/main/skills) · [TEST_REPORT.md](https://github.com/Ohmframe/abaqus-ai-skills/blob/main/TEST_REPORT.md)

## Why it made the cut
有 7 个 SKILL.md、验收门槛和已公开的测试报告，不是「让 AI 会点 Abaqus」。商业求解器要自备许可。与 [OmniSolidWorks Skill](omnisolidworks-skill.md) 类似，都是把专业工程软件交给本机 agent，但这条走的是有限元求解而不是 CAD。
