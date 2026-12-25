# WebberZone Agent Skills（法律研究、技术文档与 WordPress 性能审查 4 技能包）

**Tags:** legal, documentation, wordpress, performance, markdown, mit, skill
**Source:** [@ajaydsouza](https://x.com/ajaydsouza/status/2136123294797709544) · 2026-12-24 23:34（Asia/Shanghai）
**Engagement:** ❤️3 🔖0。仓库 [WebberZone/agent-skills](https://github.com/WebberZone/agent-skills)（MIT）。

## When to use
需要模型无关、可单独安装的 Markdown 操作手册，用于法务条款/合同风险审查、代码改动后同步核对技术文档，或基于证据排查 WordPress 查询性能与缓存失效问题时使用。

## What it does
- **`legal-counsel`**：法律检索、协议审查、实质风险识别，并输出带出处支撑的决策参考。
- **`docs-style` & `docs-update`**：按项目自身风格编写/校验技术文档，并在代码变更后识别需要同步更新的文档且对照真实实现逐项核验。
- **`wp-query-modern`**：以实际查询/缓存/失效与请求行为证据为核心审查 WordPress 性能，避免套模板式误报。

## Recipe / links
- Repo: https://github.com/WebberZone/agent-skills
- Install: 从仓库 `skills/` 目录按需复制单个子目录（内含 `SKILL.md` 与参考文件）到 `~/.claude/skills/` 或项目级 skills 目录

## Why it made the cut
每个技能都是自包含、零脚本、可独立安装的清晰 Markdown Playbook，涵盖 WordPress 性能证据化审计与文档-实现一致性核验等高实用场景。
