# AWS Labs AI-DLC Workflows（官方跨 Harness 自适应软件交付工作流规则引擎）

**Tags:** official, aws, sdlc, workflows, claude-code, cursor, codex, kiro, mit-0, skill
**Source:** [@ShippedDesk](https://x.com/ShippedDesk/status/2136084923509256268) · 2026-12-24 21:01（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)（MIT-0）。

## When to use
团队或个人使用多种 AI 编程工具（Claude Code、Kiro CLI/IDE、Codex CLI、Cursor、opencode、GitHub Copilot），希望用同一套官方维护的结构化、可验证软件交付生命周期（AI-DLC）规则与 hooks 统一规范开发流程时使用。

## What it does
- **一核多端（One Core, Many Harnesses）**：一套 Harness 无关的 AI-DLC 自适应引导规则内核，原生接入 7 大主流编程 Agent，无需为每个工具重复维护工作流。
- **原生二进制安装、零运行时依赖**：通过官方安装脚本部署原生 `aidlc` 命令与各 Harness 运行时 hooks，不依赖额外安装 Node.js 或 Bun。

## Recipe / links
- Repo: https://github.com/awslabs/aidlc-workflows
- Install (macOS / Linux / WSL): `curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh | sh`
- Install (Windows PowerShell): `irm https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1 | iex`

## Why it made the cut
AWS Labs 官方出品、MIT-0 许可、版本迭代活跃（v2.12.0）的跨 Agent 软件交付工作流框架，适合作为多工具协作的标准化交付底座。
