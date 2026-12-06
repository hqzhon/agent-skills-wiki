# agent-scrub（清理本地 agent 日志里的密钥）

**Tags:** security, secrets, cli, rust, skill
**Source:** [@rm_rf_enjoyer](https://x.com/rm_rf_enjoyer/status/2129475583658840481) · 2026-12-06 15:18（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [rm-rf-enjoyer163/agent-scrub](https://github.com/rm-rf-enjoyer163/agent-scrub) 0★，MIT，当日建仓并发布 v1.0.1。有 CI，以及号称不上传数据的浏览器扫描页。

## When to use
担心 Claude Code、Codex、Cursor、Antigravity、Windsurf、OpenCode 或 Aider 把 `.env`、API 密钥、数据库口令或 SSH 钥匙写进本机会话日志（如 `~/.claude/projects/`、`~/.codex/sessions/`）时，用来只读审计或在确认后原地脱敏。

## What it does
约 1 MB 的离线 Rust CLI，加上可加载技能。先解析或自动拉取平台二进制，再发现本机各类 agent 缓存并扫描；标准输出和 JSON 里的密钥是遮罩过的。可选把 shell 历史一并纳入，或只扫某个项目目录。脱敏默认先 dry-run，技能要求先征得你同意，再 `redact --apply` 做带备份的原子替换（备份在 `~/.agent-scrub/backups/`），并避免破坏 JSONL 语法。也提供 [浏览器扫描页](https://rm-rf-enjoyer163.github.io/agent-scrub/)（上游称 100% 本地、0 字节上传）。需要 Node 18+ 来拉取二进制，或预先安装好 `agent-scrub`。脱敏不能代替轮换已经泄露过的密钥。

## Recipe / links
- Repo: https://github.com/rm-rf-enjoyer163/agent-scrub（MIT，0★）
- 技能路径：`skills/agent-scrub/SKILL.md`
- 安装：`npx skills add rm-rf-enjoyer163/agent-scrub`
- 预编译包：https://github.com/rm-rf-enjoyer163/agent-scrub/releases/tag/v1.0.1
- 常用命令：`agent-scrub agents` → `agent-scrub scan --json` → `agent-scrub redact`（预览）→ `agent-scrub redact --apply`（需确认）

## Why it made the cut
场景具体，有可加载 SKILL.md、可单独运行的 CLI、CI 和明确的确认/备份步骤。仓当天新建、尚无星标，按可验证配方收录；改本机文件前应自己看 dry-run 结果。
