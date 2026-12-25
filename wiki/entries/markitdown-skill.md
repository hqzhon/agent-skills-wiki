# markitdown-skill（基于 Microsoft MarkItDown 的本地 Office 文档转 Markdown Skill）

**Tags:** documents, office, markdown, markitdown, cli, local-first, token-efficiency, claude-code, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135238909328302510) · 2026-12-22 13:00（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖0。仓库 [raccioly/markitdown-skill](https://github.com/raccioly/markitdown-skill)（3★ / 2 forks，MIT）。

## When to use
需要让 Claude Code 或其他支持 Agent Skills 的工具读取本地 `.docx`、`.pptx`、`.xlsx`、`.csv`、`.html`、`.epub`、`.msg`、`.zip` 等办公与结构化文档，且不想每次临时写脆弱解析脚本或上传云端时加载。

## What it does
- **确定性本地 CLI 转换**：封装 Microsoft MarkItDown，用统一 CLI 命令将多种 Office 与结构化文档转为干净的 Markdown，保留标题、正文与表格结构。
- **省 Token 且隐私可控**：相比直接把原始 XML/JSON 或冗长脚本输出塞进上下文，转换后的 Markdown 更精简；全程本地执行，不上传敏感文档。

## Recipe / links
- Repo: https://github.com/raccioly/markitdown-skill（3★ / 2 forks，MIT）

## Why it made the cut
小而实用的文档读取基础设施 Skill，MIT 开源，用确定性本地 CLI 替代 Agent 反复手写临时文档解析代码。
