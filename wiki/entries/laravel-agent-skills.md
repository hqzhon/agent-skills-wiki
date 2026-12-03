# Laravel Agent Skills（官方）

**Tags:** official, laravel, php, cloud, skill-pack
**Source:** [@EdgeFillAI](https://x.com/EdgeFillAI/status/2128185033982615672) · 2026-12-03 01:50（Asia/Shanghai）
**Engagement:** 来自盘点帖 32 赞 / 24 收藏；仓库 [laravel/agent-skills](https://github.com/laravel/agent-skills) 现 748★。2026-01-09 建仓，2026-12-01 仍有推送。根目录未见 LICENSE。

## When to use
在 Laravel（PHP）项目里让 agent 审最近改动、部署到 Laravel Cloud、配置 Nightwatch，或把 starter kit 的上游改进同步回来时用。这不是 [Laravel Rust Skills](laravel-rust-skills.md)（laravel/rust 应用骨架里的 7 个 Rust 技能）。

## What it does
官方插件/技能集合，README 写明可装到 Claude Code 与 Cursor：

- `laravel` 插件：含 `laravel-simplifier` agent，审刚改的 PHP/Laravel 代码，收清晰度与一致性
- `laravel-cloud`：部署与管理 Laravel Cloud 资源（含 staging 的数据库/缓存）
- `laravel-nightwatch`：配置采样率、PII 脱敏等
- `starter-kit-upgrade`：把官方 starter kit 的上游修复/功能拉回已有项目

## Recipe / links
- Repo: https://github.com/laravel/agent-skills（748★，根目录未见 LICENSE）
- Claude Code：
  ```
  /plugin marketplace add laravel/agent-skills
  /plugin install laravel@laravel
  /plugin install laravel-cloud@laravel
  /plugin install laravel-nightwatch@laravel
  ```
- 单技能也可 `npx skills add https://github.com/laravel/agent-skills/tree/main/laravel/skills/starter-kit-upgrade`（Cloud / Nightwatch 路径见 README）。
- Cursor：在插件市场搜 Laravel。

## Why it made the cut
Laravel 官方 PHP/Cloud 技能包，和已收录的 Laravel Rust 骨架技能不是同一仓。本窗由盘点帖带出，文档里有明确安装与触发示例。许可未在根目录标明，用前需自行确认。
