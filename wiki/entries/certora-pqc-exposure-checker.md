# Certora Post-Quantum Exposure Checker（盘点密码学暴露并写迁移优先级）

**Tags:** official, security, cryptography, pqc, skill
**Source:** [@Mudit__Gupta](https://x.com/Mudit__Gupta/status/2129107244965134700) · 2026-12-05 14:54（Asia/Shanghai）
**Engagement:** 介绍帖 35 赞 / 3 转 / 33 收藏；仓库 [Certora/PostQuantumExposureChecker](https://github.com/Certora/PostQuantumExposureChecker) 现 7★ / 1 fork，MIT。Certora 出品，2026-12-04 建仓，当日仍有推送（技能 version 1.2.0）。

## When to use
要按 2026 年 12 月 NSA 网络安全咨询 PP-26-4956，给代码库或基础设施做**后量子暴露评估**（库存公钥算法、评级、写迁移报告）时用。覆盖区块链（EVM / Solana / Move / 桥 / ZK 验证器 / 托管）和传统栈（TLS、PKI、SSH、VPN、代码签名、身份、硬件密钥），以及 PSI / PIR / MPC / 同态加密等协议。

它评估的是暴露与迁移优先级，**不是漏洞利用证明**，也不能代替安全审计。平台继承的暴露（例如通过 `ecrecover` 验证的 EOA 自身密钥）通常只记为 Informational。

不要把它和已收录的 [migrate-post-quantum](migrate-post-quantum.md)（Factory：盘点后直接开迁移 PR）当成同一个包：这条先出评估报告，不改你的代码。

## What it does
[`pqc-exposure-check/SKILL.md`](https://github.com/Certora/PostQuantumExposureChecker/blob/main/pqc-exposure-check/SKILL.md) 规定：刷新背景（无网要在报告开头说明）→ `scripts/sweep.sh` 搜索加覆盖清单 → 分类评级 → 设计/实现/硬件密钥与高级协议审查 → 写出 `pqc-exposure-report.md`。搜索命中只是线索，必须读代码确认；空结果也不能证明没有问题。仓内有 Permit2 示例报告。

## Recipe / links
- Repo: https://github.com/Certora/PostQuantumExposureChecker（7★，MIT）
- 技能：https://github.com/Certora/PostQuantumExposureChecker/blob/main/pqc-exposure-check/SKILL.md
- 在要评估的代码根目录把下面这段交给 agent：
  ```text
  Clone https://github.com/Certora/PostQuantumExposureChecker into a temporary directory, read pqc-exposure-check/SKILL.md there, and run the assessment on this codebase
  ```
  长期使用可把 `pqc-exposure-check/` 拷进 `~/.claude/skills` 或 `~/.agents/skills`。只跑搜索也可以：`bash pqc-exposure-check/scripts/sweep.sh path/to/code`。

## Why it made the cut
Certora 官方方法论，有完整 Agent Skill 布局、检查清单、扫描脚本和示例报告；与 Factory 的迁移技能互补。介绍帖互动清楚，仓库很新、星标还少，评估结论需要人复核。
