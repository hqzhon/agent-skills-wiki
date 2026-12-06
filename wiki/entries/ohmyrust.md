# ohmyrust（Rust 编码 agent 的技能 + 零依赖 CLI）

**Tags:** rust, cli, lint, tooling, skill
**Source:** [@meow2149](https://x.com/meow2149/status/2129402952918159494) · 2026-12-06 10:30（Asia/Shanghai）
**Engagement:** 介绍帖 5 赞；仓库 [agnogad/ohmyrust](https://github.com/agnogad/ohmyrust) 39★，MIT。2026-12-05 建仓。

## When to use
让编码 agent 新建、迭代或移植 Rust 项目，却不想它叠冲突的 `RUSTC_WRAPPER`、把 `./target` 堆满、跳过 fmt/clippy，或把 `.unwrap()` 送进生产时用。

## What it does
一套 Agent Skill + 零依赖 Node CLI，把 Rust agent 工作流收成「体检 → 脚手架 → 构建缓存卫生 → 门禁」循环。`doctor.mjs` 检查包装器冲突；`gate.mjs` 跑检查并把缺失工具标成 degraded，而不是假装测试已过；`new` 可搭 cli / lib / service / workspace / rune-gui 脚手架，并写入 BeautifulRust 风格的 clippy / deny 配置。文档把生态分成五层（构建缓存、迭代、严格 lint、GPU GUI rune、已验证移植），需要整应用迁移时会转到已收录的 [rust-anything](rust-anything.md) / [fast-anything](fast-anything.md)，而不是自己重做一遍。

## Recipe / links
- Repo: https://github.com/agnogad/ohmyrust（MIT，39★）
- 文档：https://agnogad.github.io/ohmyrust/
- 安装（需 Node.js 18+）：
  ```bash
  git clone https://github.com/agnogad/ohmyrust
  cd ohmyrust
  node bin/install.js            # 检测本机 agent 并复制 skills/ohmyrust/
  node bin/install.js --all
  ```
- 示例请求：「Use ohmyrust to doctor this crate, fix wrapper conflicts, then run the gate before you claim tests passed.」

## Why it made the cut
针对 agent 写 Rust 的具体失败模式，有可独立运行的 CLI 和 SKILL.md，并和已收的 rust-anything 分工清楚。仓库很新（前一日建仓），按可验证配方收录，后续看维护情况。
