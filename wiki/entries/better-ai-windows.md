# Better AI Windows（更强的 AI Windows）

**Tags:** windows, dev-env, rust, cli, workstation, claude-code, codex, cursor, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2134952565645492703) · 2026-12-21 18:02（Asia/Shanghai）
**Engagement:** ❤️4 🔁0 🔖1。仓库 [ziqingziqing/better-ai-windows](https://github.com/ziqingziqing/better-ai-windows)（34★ / 2 forks，MIT）。

## When to use
在 Windows 10/11 上使用 Claude Code、Codex、Cursor、Antigravity、Windsurf、Cline 等编程 Agent 时，频繁遇到 GBK/UTF-8 乱码、长路径报错、终端工具缺失或文件搜索慢时加载。

## What it does
- **Agent-First 驱动 `SKILL.md` + 模块化配置**：引导编程 Agent 按「检测 → dry-run 预览 → 备份 → 分步升级 → 校验 → 同步/回滚」的安全流程改造 Windows 开发环境。
- **Rust 核心 `baw.exe`**：单文件执行环境巡检与改造，解决字符编码、路径长度与基础 CLI 工具链痛点。
- **可回滚设计**：每步变更前置 dry-run 与备份，降低改坏系统环境的风险。

## Recipe / links
- 仓库：https://github.com/ziqingziqing/better-ai-windows
- 根技能文件：`SKILL.md`（支持 Claude Code / Antigravity / Codex / Cursor / Windsurf / Cline）
- 安装：clone 仓库或将 `SKILL.md` 放入 Agent 技能目录，在 Windows 终端对话中让 Agent 按 `SKILL.md` 先跑巡检与 dry-run。

## Why included
针对 Windows 下跑 AI Coding Agent 的高频真实痛点，结合声明式 `SKILL.md` 护栏与 Rust 单文件核心，MIT 协议且自带备份回滚。
