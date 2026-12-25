# geminify-skill（把 Claude `SKILL.md` 一键转换为可用的 Gemini Web App 技能）

**Tags:** skill-authoring, converter, claude, gemini, portability, cli, python, mit, skill
**Source:** [@AdamSundana](https://x.com/AdamSundana/status/2136317507820826824) · 2026-12-25 12:25（Asia/Shanghai）
**Engagement:** ❤️1。仓库 [adamsundana/geminify-skill](https://github.com/adamsundana/geminify-skill)（MIT）。

## When to use
手里已有给 Claude Code 写的 `SKILL.md` 技能目录，想无痛迁移并清理格式差异、直接导入 Gemini Web App 使用时使用。

## What it does
- **跨平台 `SKILL.md` 格式转换**：针对 Claude 与 Gemini Web App 虽然都采用 `SKILL.md` 但字段与结构约定不同的问题，自动转换并输出干净可用的 Gemini 技能包。
- **零配置 CLI 与网页入口**：支持通过 `uvx` 免安装一行命令转换本地目录，也可通过 `pip` 安装或直接打开 Web 工具转换。

## Recipe / links
- Repo: https://github.com/adamsundana/geminify-skill
- CLI: `uvx --from git+https://github.com/adamsundana/geminify-skill geminify convert path/to/my-skill`

## Why it made the cut
直击多 Agent 用户的真实迁移摩擦——同一套 `SKILL.md` 在 Claude 与 Gemini Web App 间的格式鸿沟，一行 `uvx` 即可转换。
