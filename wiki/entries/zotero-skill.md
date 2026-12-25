# Zotero Skill（基于 Zotero 本地 API 的免 MCP 文献库只读 RAG 技能）

**Tags:** research, zotero, academic, rag, pdf, claude-code, codex, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2134861420562874744) · 2026-12-21 12:00（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖2。仓库 [AkaLiu/zotero-skill](https://github.com/AkaLiu/zotero-skill) 现 17★（MIT）。

## When to use
在 Claude Code 或 Codex 中直接检索本地 Zotero Desktop 文献库、读取元数据/研究笔记/PDF 正文并做多篇论文对比综述，且希望默认只读、无需额外部署 MCP 服务器时使用（与需 MCP/CLI 桥接的 `zotero-mcp` 互补）。

## What it does
- 通过 Zotero Desktop 本地 API（`http://localhost:23119/api/`）将本地文献库接入 LLM 工作流，构成免上传的本地 RAG 文献助手
- 支持文献检索、元数据提取、研究笔记读取与本地 PDF 正文解析
- 推荐默认只读模式运行，不改删原有文献与附件，方便安全生成带 DOI/方法/结论对照的文献矩阵

## Recipe / links
- 仓库：https://github.com/AkaLiu/zotero-skill
- 使用：克隆仓库并阅读 `README.md` 与 `SKILL.md`，安装至 Claude Code / Codex 的 skills 目录，同时在 Zotero Desktop 设置中开启本地 API。

## Why included
MIT 开源、开箱即连 Zotero 原生本地 API，不引入额外 MCP 进程，适合偏轻量的科研文献只读检索与 PDF 精读场景。
