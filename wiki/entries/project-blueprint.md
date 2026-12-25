# Project Blueprint（单 SKILL.md 跨 5 编辑器生成 14 份项目文档与门禁流水线）

**Tags:** documentation, planning, architecture, spec, multi-editor, claude-code, cursor, codex, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2134832792928395359) · 2026-12-21 10:06（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [ZeeMaicee/project-blueprint](https://github.com/ZeeMaicee/project-blueprint)（MIT，推文时约 94★ / 14 forks）。

## When to use
新开项目或接手存量项目，需要按规范阶段从商业范围、需求架构一路产齐 BRD/PRD/SRS/SAD/API/UIUX 等文档、`AGENTS.md` 与分阶段任务清单，并在上线前后走安全与回滚门禁时使用。

## What it does
一份可移植的 `SKILL.md` 驱动 6 阶段工程交付流水线，兼容 OpenCode、Claude Code、Codex、Cursor、GitHub Copilot 五家工具：
- 支持 Full blueprint（14 份项目文档 + 索引、21 份 Agent 包文档、3 份检查清单）、Lean mode（核心精简文档）与 Custom subset 三种模式
- 内置分阶段澄清与一致性校验（`validate-docs.sh --stage <N>`）、可追踪编号任务（`T-001 [P] [FR-xx]`）、范围变更门禁（`CR-xx`）
- 覆盖上线前安全收敛（Pre-deploy gate）与上线后恢复演练/监控复检（Post-deploy gate），同样适用于已有设计稿和代码的存量项目

## Recipe / links
- 仓库：https://github.com/ZeeMaicee/project-blueprint
- 文档站：https://zeemaicee.github.io/project-blueprint/
- 安装：`git clone https://github.com/ZeeMaicee/project-blueprint.git` 后将 `SKILL.md` 放入对应编辑器的 skills 目录。

## Why included
文档体系与校验门禁非常完整，且原生提供 Full / Lean / Custom 三档轻量切换与跨 5 编辑器移植支持，适合中大型项目立项与规范化交付。
