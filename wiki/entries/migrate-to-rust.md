# migrate-to-rust（Google 官方：把祖传代码迁到 Safe Rust）

**Tags:** official, google, rust, migration, performance, skill
**Source:** [@don_tech1](https://x.com/don_tech1/status/2126828489386897817) · 2026-11-29 08:00（Asia/Shanghai）；流程核对见 [@xinxianxing](https://x.com/xinxianxing/status/2126851646269562988)
**Engagement:** 发现帖 7 赞 / 1 转发 / 6 回复 / 3 书签。技能位于官方仓 [google/skills](https://github.com/google/skills)（现 25,193★，Apache-2.0）的 `skills/developers/migrate-to-rust/`。

## When to use
要把 GitHub 仓库或本地目录里的 C++ / Fortran / Java / Python / C / Shell 等遗留代码，迁到**内存安全、可测、带性能对照**的 Rust 时用。尤其适合逻辑相对独立、但跑得慢或担心内存问题的计算核心。不要用来做无关的非 Rust 重构，或只问一行语法。与已收的 [rust-anything](rust-anything.md)（先给原程序录像再按热路径对照桥接）和 [fast-anything](fast-anything.md)（只把最慢的 5% 迁过去）互补：这条是 Google 官方的整包迁移流程，并强制走基准、自愈测试和 PGO。

## What it does
官方 `migrate-to-rust` skill 把迁移分成可审计的阶段，并用 `scripts/telemetry.py` 记录耗时和测试结果：

1. **Stage 0 确认闸**：克隆外部仓库并看清构建文件后，必须先把解析出的构建命令、运行命令和目标目录交给你确认，才能编译或执行外来代码。
2. 先为旧代码建立输出和性能基准，再写架构蓝图，拆模块重写成 100% Safe Rust（可含 SoA / SIMD 等布局）。
3. 测试或 `clippy` / 对照失败时自动诊断修复，最多 5 轮（或每阶段约 15 分钟）；仍失败就把差异写进报告。
4. 可做 LLVM PGO，并生成带数据对照的交互式 HTML 报告。

## Recipe / links
- SKILL.md: https://github.com/google/skills/blob/main/skills/developers/migrate-to-rust/SKILL.md
- 仓库: https://github.com/google/skills（~25.2k★，Apache-2.0）
- 安装示例：
  ```bash
  npx skills add google/skills --skill migrate-to-rust
  ```
- 同一官方仓里已收的切片：[Google Cloud Skills](google-cloud-skills.md)、[Google Cloud HPC](google-cloud-hpc.md)。

## Why it made the cut
Google 官方可加载技能，步骤、确认闸和测试自愈上限都写在 SKILL.md 里，能核对，不是「一键翻译成 Rust」的空喊。适合补上 google/skills 开发者向的这一条，而不是和 rust-anything 重复登记整个迁移品类。
