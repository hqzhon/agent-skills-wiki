# muse-skill-fusion / 百炼（技能与工具的合并升级门：证明严格更好才替换，否则回滚）

**Tags:** skill-management, upgrade, regression-testing, rollback, meta, skill
**Source:** [@hgg1668](https://x.com/hgg1668/status/2133418911815356512) · 2026-12-17 12:28（Asia/Shanghai）
**Engagement:** 推荐帖 ♥2、回复 5。仓库 [Jonnyhlkw/muse-skill-fusion](https://github.com/Jonnyhlkw/muse-skill-fusion)，16★，MIT，根目录 `SKILL.md`。

## When to use
agent 的技能库或工具箱已经攒了很多，准备合并、升级或替换某个技能，又担心新版悄悄变差、改坏相邻功能或无法回滚时。

## What it does
- 原则：现成优先、包装而不替换、严格更好才保留、不胜就回滚
- 八步流程：盘点 → 找现有方案 → 双门审查 → 隔离安装与测试 → 包装合并 → 三部分验收 → 棘轮式保留 / 回滚 → 记账与观察
- 15 道机器门，`scripts/merge_gate.py` 为纯 Python 标准库：符号 diff、契约快照、按影响选回归测试、配对统计判定（至少 8 对，bootstrap 95% CI 不含 0）、变异抽检等
- 每次取舍落盘存档

## Recipe / links
- 仓库：https://github.com/Jonnyhlkw/muse-skill-fusion

## Why it made the cut
满足 ①②③：流程和机器门具体可执行，场景明确，仓库 MIT 可验证。
