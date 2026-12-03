# migrate-post-quantum（Factory：盘点并迁移后量子密码）

**Tags:** official, security, cryptography, pqc, skill
**Source:** [@factory](https://x.com/factory/status/2128618549803638971) · 2026-12-04 06:33（Asia/Shanghai）
**Engagement:** 官方发帖 110 赞 / 56 收藏 / 16 转帖 / 9 引用；仓库 [Factory-AI/migrate-post-quantum](https://github.com/Factory-AI/migrate-post-quantum) 本窗可见 0★（刚发布），MIT。

## When to use
要给工程系统做后量子密码（PQC）就绪盘点，或把 RSA、ECDSA、ECDH、EdDSA、X25519、有限域 Diffie-Hellman、DSA 迁到 NIST 标准（ML-KEM、ML-DSA、SLH-DSA 及混合方案）时用。审计默认只读。合并 pull request、轮换/删除密钥和证书、改生产环境、向供应商发送任何东西，都必须由人批准。这不是认证，也不会猜测政府声明里未点名的算法。

## What it does
Agent Skills 格式的官方技能：在代码库、构建与发布、云基础设施、企业系统和供应商/开源依赖里盘点量子脆弱的公钥用法，写出密码学清单（CBOM）、可读报告和修复建议；再对代码或配置类工作项开 PR，并跟到 CI 变绿。开始时问一次（用默认还是先短访谈），报告后再问哪些工作项要动手。默认一次审计约 35 分钟（一名主 agent + 六个助手）。官方同时宣布最高 100 万美元 Factory 额度，用于帮助关键开源项目做现代化，那是他们的资助计划，不是技能本身的功能。

## Recipe / links
- Repo: https://github.com/Factory-AI/migrate-post-quantum（MIT；本窗可见 0★）
- 安装：`npx skills add https://github.com/Factory-AI/migrate-post-quantum --skill migrate-post-quantum`
- 技能路径：https://github.com/Factory-AI/migrate-post-quantum/blob/main/skills/migrate-post-quantum/SKILL.md
- 说明：https://factory.com/news/migrate-post-quantum
- 触发示例：`Use the migrate-post-quantum skill to audit this repository.`

## Why it made the cut
官方发布、MIT、SKILL.md 与人工批准边界写得很清楚，发帖信号强。星标在本窗仍是 0，按官方材料和公告收录。同窗还有未完成的社区裁判仓 TANTIRA/pqc-anything（4★，部分能力仍在设计中），不另开条目。
