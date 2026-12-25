# col-stack（大规模多 Agent 工程规划 /megaplan 与立项调研 /ideaguy 技能集）

**Tags:** planning, multi-agent, parallel, architecture, spec, cursor, claude-code, codex, skill-pack
**Source:** [@colinlevine_](https://x.com/colinlevine_/status/2135439849775902765) · 2026-12-23 02:18（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [colinlevine/col-stack](https://github.com/colinlevine/col-stack)（实战案例：[colinlevine/skia-rust](https://github.com/colinlevine/skia-rust)）。

## When to use
推进大型跨文件重构或从零搭建复杂工程，想先对模糊想法做带引用的深度调研，再把规格拆成可安全并行、文件所有权互斥的多 Agent 依赖图执行计划时加载。

## What it does
- **`/ideaguy`（`skills/ideaguy/SKILL.md`）**：通过引导式提问与深度调研压力测试粗略想法，产出带引用的调研报告与高层规格书。
- **`/megaplan`（`skills/megaplan/SKILL.md`）**：将既定目标或规格转化为依赖图驱动的工程计划，最大化安全并行扇出（ASAP parallel waves）、强制互斥文件所有权（zero file overlap）并内嵌验收门控。
- **工具无关**：可直接用于 Cursor、Claude Code、Codex、Antigravity 等读取 `SKILL.md` 的客户端。

## Recipe / links
- Repo: https://github.com/colinlevine/col-stack
- 实战验证案例（单人多 Agent 完成 C++ Skia 到 Rust 重写）: https://github.com/colinlevine/skia-rust

## Why it made the cut
从真实超大规模单人多 Agent 重写项目（Skia C++ → Rust）中提炼出的模块化规划技能，解决多 Agent 并行最痛的文件冲突与验收门控问题。
