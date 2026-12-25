# pqc-migration-skill（零依赖离线后量子密码审计与 NIST 迁移规划）

**Tags:** security, cryptography, pqc, post-quantum, tls, audit, python, mit, skill
**Source:** [@sujalmallick27](https://x.com/sujalmallick27/status/2135769981145199091) · 2026-12-24 00:10（Asia/Shanghai）
**Engagement:** ❤️2。仓库 [sujalmallick/pqc-migration-skill](https://github.com/sujalmallick/pqc-migration-skill)（MIT）。

## When to use
需要评估代码库或线上服务对后量子密码（Post-Quantum Cryptography, PQC）的就绪度，排查易受量子计算攻击的传统非对称加密算法，并制定符合 NIST FIPS 203/204/205 标准的分阶段迁移计划时使用。

## What it does
- **零依赖静态扫描**：纯 Python 3.8+ 标准库实现，结合 Python AST 与多语言扫描定位 RSA、ECDSA、ECDH、DH、Ed25519 等量子脆弱算法，大幅减少直接让大模型通读代码的 Token 消耗（作者称约节省 68% Token）并降低误报。
- **TLS 1.3 混合密钥交换探测**：探测线上端点是否已支持混合后量子套件 `X25519MLKEM768`。
- **NIST 标准迁移路线图**：输出按风险优先级排序的 `ML-KEM` / `ML-DSA` / `SLH-DSA` 迁移方案，兼容 Agent Skills 规范与 Slash Commands，并自带自测脚本（`selftest.py`）。

## Recipe / links
- Repo: https://github.com/sujalmallick/pqc-migration-skill
- SKILL.md: https://raw.githubusercontent.com/sujalmallick/pqc-migration-skill/main/pqc-migration/SKILL.md

## Why it made the cut
高度专业且工程克制的安全审计 Skill：纯 Python 标准库零依赖、带自测脚本，把“确定性 AST/TLS 探测”与“Agent 生成迁移方案”做了清晰分工。
