# Thulite OSS Agent Skills（6 个零依赖 Rust 安全与验证工具技能：MCP 代理审计、权限漂移、常量时间与 GHA 追踪）

**Tags:** security, rust, mcp, audit, ci, verification, skill-pack
**Source:** [@NateMcBride77](https://x.com/NateMcBride77/status/2133640439743873286) · 2026-12-18 03:08（Asia/Shanghai）
**Engagement:** 源帖刚发布。仓库 [thulite-ai/skills](https://github.com/thulite-ai/skills)。

## When to use
在 Claude Code、Codex、Grok Build 或 Antigravity 中调用 Thulite 零依赖 Rust 安全、验证与确定性 CI 工具，做 MCP/A2A 权限审计、密码学常量时间检查、Linux 孤儿进程排查或 GitHub Actions 路径过滤审计时。

## What it does
包含 6 个多宿主插件化 `SKILL.md`：
- `redeye`：本地 MCP 代理、hook 集成、`xray --causal` 与 BLAKE3 审计校验
- `scopedrift`：MCP & A2A Agent Card diff、权限扩张证据与车队审计
- `slipstone`：零依赖 Rust CUDA / Metal 4 本地推理工具链（`doctor` / `repack` / `serve` / `bench`）
- `toolmark`：x86-64 / AArch64 / RV64 常量时间汇编与链接后审计
- `subreap`：Linux `PR_SET_CHILD_SUBREAPER` + cgroup v2 孤儿进程捕获与死锁分析
- `skiptrace`：基于 `strace` 的 GitHub Actions 与 `dorny/paths-filter` 盲区审计

## Recipe / links
- 仓库：https://github.com/thulite-ai/skills
- 通用安装：`npx skills add thulite-ai/skills`
- Claude Code：`/plugin marketplace add thulite-ai/skills` && `/plugin install thulite-skills@thulite-skills`
- Grok Build：`/add-plugin thulite-ai/skills`

## Why it made the cut
满足 ①②③：厂商开源多宿主技能包，覆盖安全审计与底层验证的高专业度工作流，安装方式齐全且仓库可验证。
