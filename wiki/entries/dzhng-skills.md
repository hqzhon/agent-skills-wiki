# dzhng/skills（软件农场：播种、看护、策展）

**Tags:** workflow, specs, review, unattended, skill-pack
**Source:** [@THEROARINGSIGGY](https://x.com/THEROARINGSIGGY/status/2127236178218721762) · 2026-11-30 11:00（Asia/Shanghai）
**Engagement:** 发现帖是高星合集（0 赞）；仓库 [dzhng/skills](https://github.com/dzhng/skills) 现 1,523★，MIT，2026-11-13 仍有推送。按可加载技能包收录。

## When to use
要让 agent 在多个项目里用同一套「先探未知、写活规格、长时间无人值守实现，再由人来策展」的流程：除草、修剪过度设计和复核，而不是每次从零写提示词。

## What it does
作者的跨项目技能库，可按分类安装。当前仓库里约 38 个 SKILL.md，分成：
- plan：explore-unknowns、write-spec、auto-research
- implement：按规格实现、写测试/文档、移植功能、营销页，以及 Claude / Codex 相关实现技能
- review：代码审查、找过度设计、审计测试与决策、重构、复盘；其中 ratchet-files 是用来收紧文件规则的技能，不是独立的 Ratchet 产品仓
- visual / graphics：截图对照、设计配图、发布片、等距运动等
- authoring：写技能、评估技能、审计 agents

安装后文件落在 `.agents/skills/`，并给 Claude Code 做相对符号链接。

## Recipe / links
- 仓库：https://github.com/dzhng/skills
- 安装（可加 `--list` 只挑单个技能）：

```bash
npx skills add dzhng/skills
```

- 从克隆安装：`npm run install-skills`（默认进 `~/.agents/skills`，并链接到 `~/.claude/skills`）

## Why it made the cut
场景具体、技能按农事隐喻拆成可组合配方，MIT，1,523★。本窗来自合集帖，依据是仓库本身。
