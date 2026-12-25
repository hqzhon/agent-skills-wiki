# nb-cli（Jupyter AI 社区开源 Rust CLI + notebook-cli Agent Skill）

**Tags:** official, jupyter, notebook, ipynb, rust, cli, data-science, claude-code, codex, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2135591095103099325) · 2026-12-23 12:19（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖2。仓库 [jupyter-ai-contrib/nb-cli](https://github.com/jupyter-ai-contrib/nb-cli)。

## When to use
让 Claude Code 或 Codex 读取、编辑和执行 Jupyter Notebook（`.ipynb`）文件，避免 Agent 直接硬改原始 JSON 导致单元格结构损坏或输出上下文爆炸时加载。

## What it does
- **CLI-first Notebook 操控**：高速 Rust CLI（`nb-cli`），专为人类与 AI Agent 设计。
- **AI 优化输出格式**：默认输出 AI 友好的 Markdown 格式，同时提供结构化 JSON 输出便于程序化调用。
- **标准 Skill 接入**：配套 `notebook-cli` Skill，可在项目 `AGENTS.md` 或 `CLAUDE.md` 中指定所有 `.ipynb` 操作统一走该 Skill。

## Recipe / links
- Repo: https://github.com/jupyter-ai-contrib/nb-cli
- 安装步骤：
  ```bash
  cargo install nb-cli
  npx skills add jupyter-ai-contrib/nb-cli --skill notebook-cli
  pip install ipykernel
  ```

## Why it made the cut
出自 Jupyter AI 社区组织 `jupyter-ai-contrib`，用 Rust CLI + 标准化 `notebook-cli` Skill 彻底解决编码 Agent 读写 `.ipynb` 容易破坏 JSON 的高频痛点。
