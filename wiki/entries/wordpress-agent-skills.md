# WordPress Agent Skills（官方）

**Tags:** official, wordpress, php, blocks, skill-pack
**Source:** [@EdgeFillAI](https://x.com/EdgeFillAI/status/2128185033982615672) · 2026-12-03 01:50（Asia/Shanghai）
**Engagement:** 来自盘点帖 32 赞 / 24 收藏；仓库 [WordPress/agent-skills](https://github.com/WordPress/agent-skills) 现 2,423★，GPL-2.0-or-later。2026-01-20 建仓，2026-11-30 仍有推送。README 写明技能初稿由 GPT-5.2 Codex 根据官方文档生成，经 WordPress 贡献者审改。

## When to use
写 Gutenberg 区块/区块主题、插件、REST/Abilities API、WP-CLI、性能或 Playground 环境，希望 agent 按官方流程而不是过时记忆时用。

## What it does
官方技能包，README 表格包括：`wordpress-router`、`wp-project-triage`、`wp-block-development`、`wp-block-themes`、`wp-plugin-development`、`wp-rest-api`、`wp-interactivity-api`、`wp-abilities-api`、`wp-ability-development`、`wp-abilities-audit`、`wp-abilities-verify`、`wp-wpcli-and-ops`、`wp-performance`、`wp-phpstan`、`wp-playground`、`wpds`、`wp-plugin-directory-guidelines`、`blueprint`、`wp-env`。

可用 `npx skills add` 按技能安装，或用仓内 `skillpack-build.mjs` / `skillpack-install.mjs` 装到 Claude / Cursor / Codex / VS Code / Antigravity。

## Recipe / links
- Repo: https://github.com/WordPress/agent-skills（2,423★，GPL-2.0-or-later，默认分支 `trunk`）
- 安装示例：
  ```bash
  npx skills add WordPress/agent-skills --list
  npx skills add WordPress/agent-skills --skill wp-plugin-development
  ```

## Why it made the cut
WordPress.org 官方仓，技能列表和安装脚本都公开。本窗由盘点帖带出。许可是 GPL-2.0-or-later，不是 MIT。
