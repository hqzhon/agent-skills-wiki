# Claude Code & Cursor Guardrails Starter Kit（权限矩阵、分支防误推钩子与 PR 审查 Skill 套件）

**Tags:** security, guardrails, hooks, pretooluse, permissions, pr-review, claude-code, cursor, agents-md, mit, skill
**Source:** [@wei1212wei](https://x.com/wei1212wei/status/2136387624449560882) · 2026-12-25 17:04（Asia/Shanghai）
**Engagement:** ❤️4 · 🔁2。仓库 [wei1212wei/claude-code-guardrails-kit](https://github.com/wei1212wei/claude-code-guardrails-kit)（MIT）。

## When to use
给新项目或团队仓库快速落地 Claude Code 与 Cursor 安全基线——既让 Agent 保持高效率，又用确定性 Hook 硬防 `rm -rf`、强推、读 `.env` 密钥和直推 `main` 分支时使用。

## What it does
- **三级权限矩阵**：提供即插即用的 `.claude/settings.json`（`allow` / `ask` / `deny`）并接好 `PreToolUse` 钩子。
- **Exit-2 硬拦截安全钩子**：`guard-bash.sh` 拦截 `rm -rf`、`git push --force`、`git reset --hard`、`curl | sh` 与 shell 读 `.env`；`guard-main-push.sh` 感知当前分支，放行特性分支推送但拦截直推 `main`/`master`/`production`（含裸 `git push`）。
- **配套规范与 Skill**：附带 PR 审查 `SKILL.md`、Cursor `.mdc` 规则与精简 `AGENTS.md`（<35 行），并提供零后端纯浏览器可视化定制工具。

## Recipe / links
- Repo: https://github.com/wei1212wei/claude-code-guardrails-kit
- Hooks & Permissions Studio: https://wei1212wei.github.io/claude-hooks-builder/

## Why it made the cut
麻雀虽小五脏俱全的 MIT 安全起手套件：用确定性 `exit 2` Hook 兜底高危操作，并把权限配置、分支护栏、`AGENTS.md` 与 PR Review `SKILL.md` 打包成可直接抄作业的仓库模板。
