# Prompt and Agent Engineering（免费多语种教材 + 16 个编码 agent 工程技能）

**Tags:** engineering, textbook, test-audit, code-review, onboarding, agent-workflow, skill-pack
**Source:** [@maiacreate](https://x.com/maiacreate/status/2133284745496625383) · 2026-12-17 03:34（Asia/Shanghai）
**Engagement:** 推广帖互动低。仓库 [O2eg/prompt-and-agent-engineering](https://github.com/O2eg/prompt-and-agent-engineering)，864★，Apache-2.0，16 个 SKILL.md。

## When to use
想让编码 agent 按规格交付功能、少返工：接手陌生代码库、审查测试是否真能抓住缺陷、评估大 diff、安排跨会话增量开发、审查第三方技能更新时。

## What it does
- 16 个技能：project-onboarding、task-design、incremental-development、ui-consistency、test-audit、architecture-review、stabilization-review、autonomous-task、external-operation-safety、skill-update-safety、release-verification、harness-evolution、workflow-evaluation、project-knowledge、engineering-mentor、engineering-workflow
- test-audit 检查测试能否拒绝错误实现、接受合理的其他实现（例如边界值只测了两侧）
- 配套教材有英、俄、西、简中、韩五种语言在线版，技能配有行为检查用例

## Recipe / links
- 把 `skills/<名称>/` 整个目录复制到：Codex `.agents/skills/`、Claude Code `.claude/skills/`、Kimi Code CLI `.agents/skills/`（项目级或用户级）
- 教材：https://o2eg.github.io/prompt-and-agent-engineering/zh/book.html

## Why it made the cut
满足 ①②③④：技能清单和安装路径清楚，工程场景明确，仓库可验证，星数不错。
