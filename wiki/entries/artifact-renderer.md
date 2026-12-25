# artifact-renderer（声明式 JSON 规格转单文件静态/交互 HTML）

**Tags:** html, artifact, json-render, react, cli, frontend, claude-code, cursor, codex, skill
**Source:** [@nightaidad](https://x.com/nightaidad/status/2135823531829256484) · 2026-12-24 03:43（Asia/Shanghai）
**Engagement:** ❤️0。仓库 [deokgoo/artifact-renderer](https://github.com/deokgoo/artifact-renderer)。

## When to use
需要让 AI Agent 稳定生成可分享、可版本对比（diff）、可反复重建的单文件 HTML 报告、仪表板或交互式表单页面，避免每次手写大段散装 React/HTML 代码时使用。

## What it does
- **声明式 19 组件目录**：基于 `json-render` 将声明式 JSON 规格渲染为 React UI，并打包成单文件静态 HTML（示例产物约 25KB）。
- **静态与交互双模式**：默认输出纯静态 HTML；传 `--bundle`（约 1MB）时启用交互式表单能力。
- **内嵌 Spec 支持 Diff 与重建**：原始 JSON 规格嵌入生成的 HTML 文件中，后续可随时对比改动或通过 `artifact-build --spec` 重新构建。
- **多端内置 Skills**：npm 包内置面向 Claude Code、Cursor、OpenCode、Codex 的 Agent Skills，支持零运行时依赖执行 CLI。

## Recipe / links
- Repo: https://github.com/deokgoo/artifact-renderer
- 背景文章（韩文）：https://duckblog.dev/blog/ai/why-i-built-artifact-renderer
- 安装命令：
  ```bash
  npm install -g artifact-renderer
  ```
- 安装后将包内 skills 目录复制到对应 Agent 的 skills 路径（如 `~/.claude/skills/` 或 `~/.config/opencode/skill/`），即可让 Agent 端到端编写 JSON spec 并用 `artifact-build` 输出单文件 HTML。

## Why it made the cut
把「Spec 是源文件、HTML 是可预览缓存」的思路落成了零依赖 CLI + 跨端 Agent Skill，解决了 AI 生成 HTML 难以维护和 diff 的常见问题。
