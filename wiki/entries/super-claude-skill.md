# Super Claude Skill（将 Boris Cherny 的 Claude Code 工作流封装为 6 个技能）

**Tags:** claude-code, workflow, verification, code-review, meta-skill, npm, plugin, skill
**Source:** [@ellen_in_sf](https://x.com/ellen_in_sf/status/2135896865446969656) · 2026-12-24 08:34（Asia/Shanghai）
**Engagement:** ❤️2 🔖0。仓库 [liviaellen/super-claude-skill](https://github.com/liviaellen/super-claude-skill)。

## When to use
想把 Claude Code 作者 Boris Cherny 公开分享的 12 条实战技巧直接落地到自己的项目里，形成「明确结果 → 分片构建 → 自动验证 → 变更审查 → 输出证据」的闭环工作流时使用。

## What it does
- **6 个串联工作流技能**：以 `Outcome → /super-claude → Build in slices → /verify → /review-changes → Evidence` 为主干，验证失败自动回退到切片修复环节。
- **项目模板与多种安装方式**：既可通过 npm CLI（`npx super-claude-skill`，支持 `--dry-run` 与 `--global`）同时安装技能与项目模板，也可只装纯技能。
- **清晰声明社区实现**：明确标注为受 Boris Cherny 原帖启发的开源社区实现，非 Anthropic 官方包。

## Recipe / links
- Repo: https://github.com/liviaellen/super-claude-skill
- npm: https://www.npmjs.com/package/super-claude-skill
- Install:
  - `npx super-claude-skill`（含模板；`--dry-run` 预览）
  - `npx skills add liviaellen/super-claude-skill`（仅装技能）
  - Claude Code plugin: `/plugin marketplace add liviaellen/super-claude-skill` + `/plugin install super-claude@super-claude-skill`

## Why it made the cut
第一时间将热点实战帖转化成可一键安装、带验证与变更审查闭环的 6 个 Claude Code 技能与项目模板，开箱即用且支持 `--dry-run` 审计。
