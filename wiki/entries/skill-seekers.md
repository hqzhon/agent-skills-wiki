# Skill Seekers（把文档站、GitHub 仓库和 PDF 整理成可复用的 agent 技能）

**Tags:** skill-authoring, documentation, meta, knowledge, skill
**Source:** [@vintcessun](https://x.com/vintcessun/status/2133518832757293536) · 2026-12-17 19:05（Asia/Shanghai）
**Engagement:** 介绍帖 ♥7。仓库 [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers)，15,523★，MIT。

## When to use
想把文档网站、代码仓库或 PDF 变成 agent 可复用的技能，而不是每次把整包文档塞进上下文时；也用于在本地文档中查一个事实。

## What it does
- 生成以 SKILL.md 为入口、指向按主题归档的示例、API 与原始资料的技能，支持自动检测多来源冲突
- 自带 `skills/skill-seekers/SKILL.md`：区分「查一个事实」和「做可复用技能」；构建时可用 `--enhance-level 0` 避免再启动一个 AI，`--index` 附带检索脚本，`--install-to codex` 安装到项目
- 生成后检查入口是否写明任务、链接是否存在、是否保留项目约束，并用一个真实问题测试

## Recipe / links
- 仓库：https://github.com/yusufkaraaslan/Skill_Seekers

## Why it made the cut
满足 ①②③④：有 SKILL.md 和具体命令，场景清楚，仓库 15.5k★、MIT。
