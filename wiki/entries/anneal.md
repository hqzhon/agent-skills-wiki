# Anneal Agent Skills（Google：Rust 形式化验证的规格 / 证明 / 边界审计技能）

**Tags:** official, google, rust, lean4, formal-verification, specification, proof, audit, skill-pack
**Source:** [@summer_ikiki_](https://x.com/summer_ikiki_/status/2130553825123787053) · 2026-12-09 14:43（Asia/Shanghai）
**Engagement:** 介绍帖 29 赞 / 6 收藏；仓库 [google/anneal](https://github.com/google/anneal) 1,819★，Apache-2.0（另有 BSD / MIT 许可文件），最近推送 2026-12-09 19:45（Asia/Shanghai）。

## When to use
要用 Anneal 给 Rust（含 unsafe、FFI、内联汇编）写 Lean 4 规格并证明时：把参考意图译成规格、推进证明、在验证通过后审计「证明覆盖了什么、交付物实际包含什么」，以及审查 Anneal 相关改动、整理提交与堆叠 PR。README 标明 alpha：它还不是可信的正确性预言机，但是有用的 bug 预言机。

## What it does
Anneal 要求三样东西：程序、规格、证明，产出一份可读回执，写明哪些已证明、哪些被假定、哪些不成立。仓库 `skills/` 下 6 个可加载技能：

- **spec-authoring**：把 Rust / C 参考意图写成 Lean 规格，检查空泛或自我复述的规格，区分规格改动与证明。
- **proof-scaling**：证明 `Expected.claim`，处理 Lean 内存 / heartbeat 超时，选择证明路线。
- **boundary-audit**：`cargo anneal verify` 成功且涉及 unsafe / FFI 等边界时，盲审「已证明」与「将发布」之间的缝。
- **change-review**：审查 Anneal 改动、编排本地与 Gate 2 审查；不授予编辑、发布或合并权限。
- **trust-review**：对照信任边界做对抗性审查（不可信包含、规格接缝、TCB、CI、钉住的清单）。
- **source-control**：提交、分支、堆叠 PR；同样不授予改写历史、推送或合并权限。

另有打进 `cargo-anneal` 的同名技能副本。

## Recipe / links
- 技能目录：https://github.com/google/anneal/tree/main/skills
- 列出内置技能：`cargo anneal skill list`（含 spec-authoring、proof-scaling、boundary-audit）；`cargo anneal skill` 打印 `cargo-anneal` 的 SKILL.md
- GitHub CLI 实验性安装（README，需把 `ANNEAL_REV` 设为明确的 release tag 或 commit）：
  ```bash
  gh skill install google/anneal \
    trusted/cargo-anneal/skills/cargo-anneal/SKILL.md \
    --agent codex --scope project --pin "${ANNEAL_REV:?set the source revision}"
  ```

## Why it made the cut
Google 仓库里成套、可加载的 SKILL.md，触发条件写清「何时用 / 不用于什么」，覆盖规格、证明和信任边界审计。1,819★、Apache-2.0，可验证。介绍帖点名其中 3 个技能；仓库 `skills/` 实际有 6 个。
