# quantum-safe（把代码库迁到后量子密码并做验证）

**Tags:** security, cryptography, pqc, skill
**Source:** [@benny1388](https://x.com/benny1388/status/2129435006997258404) · 2026-12-06 12:37（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [DrCintas/quantum-safe](https://github.com/DrCintas/quantum-safe) 39★，MIT。作者强调这是迁移助手，不是认证或审计结论。

## When to use
要把现有应用迁到后量子密码（或从零按量子安全方式搭新项目），并要求改完有测试和 TLS 检查时用。默认先盘点再动手；不碰线上密钥、不推送、不改云资源，除非你明确要求。不能替代人工审查或合规认证。

## What it does
Agent Skill：先用自带的标准库 Python 扫描器清点 RSA / ECDH / X25519 / ECDSA / EdDSA / DSA、遗留算法、TLS/SSH 设置和依赖；再按「现在收割、将来解密」的数据寿命排优先级；把密钥交换迁到混合 ML-KEM（如 `X25519MLKEM768`），签名迁到 ML-DSA / SLH-DSA，并收到一个可替换算法的模块后面；每步跑测试、旧数据兼容和握手检查；最后写出 `QUANTUM_SAFE.md`，并把规则补进 `CLAUDE.md` / `AGENTS.md`。扫描器也可单独当 CI 门禁。与已收的 [migrate-post-quantum](migrate-post-quantum.md)（Factory 官方盘点/开 PR）和 [Certora Post-Quantum Exposure Checker](certora-pqc-exposure-checker.md)（暴露优先级，不直接改代码）互补，这条更偏「迁移 + 验证」。

## Recipe / links
- Repo: https://github.com/DrCintas/quantum-safe（MIT，39★）
- 技能路径：https://github.com/DrCintas/quantum-safe/blob/main/skills/quantum-safe/SKILL.md
- Claude Code 插件：`/plugin marketplace add DrCintas/quantum-safe` → `/plugin install quantum-safe@quantum-safe`
- 或复制 `skills/quantum-safe/` 到 `~/.claude/skills/`
- 只扫描：`python3 skills/quantum-safe/scripts/pqc_scan.py /path/to/repo`
- 示例请求：「Run a post-quantum crypto inventory and tell me what's most at risk. Don't change anything yet.」

## Why it made the cut
步骤完整（盘点、优先级、迁移、验证、报告），有 MIT 仓库、SKILL.md 和可单独跑的扫描器。社区信号中等，生产改动必须人工审查和测试。
