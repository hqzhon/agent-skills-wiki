# Blood Language Skill（Blood 编程语言官方开发与测试工作流 Skill）

**Tags:** official, programming-language, compiler, blood-lang, testing, workflow, skill
**Source:** [@permutans](https://x.com/permutans/status/2135887072015827066) · 2026-12-24 07:55（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [anomalyco/blood](https://github.com/anomalyco/blood)。

## When to use
使用新兴高性能编程语言 Blood 编写、测试或发布 `.blood` 代码，处理 `package.blood` / `workspace.blood`、`@derive` 宏、Blood store 目录，或参与 `compiler/` 编译器开发与诊断信息解码时使用。

## What it does
- **快慢分层验证策略**：明确规定内循环（inner loop）编辑后仅跑定向 `blood test`（跳过全量 `check`/`lint`），把全量检查、lint 与完整构建留到最终交付验证阶段。
- **Store 目录与分支同步规范**：说明 `.blood/store` 与 `--db DIR` / `$BLOOD_DB` 的自动同步机制及 `--frozen` 行为。
- **编译器与诊断解码**：覆盖 `compiler/` 工作流与 Blood 特有编译诊断信息的定位和修复。

## Recipe / links
- Repo: https://github.com/anomalyco/blood
- SKILL.md: https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md

## Why it made the cut
语言官方仓库随源码一起维护的 `SKILL.md` 范本，其中「开发内循环只跑定向测试、最终验证才跑全量 check/lint/build」的工程节奏对其他新语言与编译器项目也很有参考价值。
