# Ratchet（把技能规则编译成确定性钩子）

**Tags:** cli, hooks, skill-hygiene, linter, tool
**Source:** [@bhaskarmelkani](https://x.com/bhaskarmelkani/status/2127360451121934465) · 2026-11-30 19:13（Asia/Shanghai）；同窗安装说明见 [@Cuiszt_Cui](https://x.com/Cuiszt_Cui/status/2127342333670683043)
**Engagement:** 介绍帖 1 赞；仓库 [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) 现 147★ / 5 forks，MIT。2026-11-28 建仓，本窗仍有推送。上一窗已列入观察。

## When to use
仓库里的 `CLAUDE.md`、`AGENTS.md` 或 `SKILL.md` 已经写了「只用 pnpm、不要跑 npm」这类能检查的规则，但模型仍可能忽略时用。它把能静态检查的句子编成钩子，在工具调用前拦截，并给 agent 一条可执行的 `fix:` 命令。不要把它当成又一份可加载的任务配方——它是技能卫生工具，和已收录的 [Skill Lens](skill-lens.md)（查本机哪一份 SKILL.md 真正生效）、[agnix](agnix.md)（配置 lint + autofix）、[skill-guard](skill-guard.md) / [SkillSpector](skillspector.md)（安装前安全扫描）互补，职责不同。

## What it does
单条约 5 MB 的 Rust CLI，默认离线、不用 API key：

- `ratchet lint`：检查未落地的断言、过期路径、坏链和锁文件矛盾
- `ratchet setup`：编译规则并写入各编码 agent 的原生钩子（`PreToolUse` / `PostToolUse` / `Stop`）。默认 `enforce`（调用前拦截）；可改成 `warn`、`shadow` 或 `ask`
- `ratchet try "npm install lodash"`：干跑一条命令，看会不会被拦

官方写明执行侧不经过 LLM，约 1.8 ms。支持 Claude Code、Cursor、Codex、Antigravity 等多套 harness，也可加 git pre-commit 和 CI。`setup` 默认开始强制执行，先用 `--level warn` 或 `shadow` 观察更稳妥。预编译安装目前面向 Linux 与 macOS（x86_64 / arm64）。

## Recipe / links
- Repo: https://github.com/itsthecsguy/ratchet（147★，MIT）
- 安装（SHA-256 校验的预编译包）：

```bash
curl -fsSL https://raw.githubusercontent.com/itsthecsguy/ratchet/main/scripts/install.sh | sh
```

在已有 `CLAUDE.md` / `AGENTS.md` / `SKILL.md` 的仓库里：

```bash
ratchet lint
ratchet setup          # 默认为 enforce；可加 --level warn 或 --level shadow
ratchet try "npm install lodash"
```

也可用 `cargo install --git https://github.com/itsthecsguy/ratchet --locked ratchet-cli`（需 Rust 1.82+）。

## Why it made the cut
场景清楚：把「写在 markdown 里、模型可以忽略」的规则变成可验证的钩子，有安装命令和干跑示例。仓库两天内到 147★，且上一窗已观察到开源。它本身不是一条任务技能，按技能卫生工具收录，与 Skill Lens / agnix / 安全扫描器并列。
