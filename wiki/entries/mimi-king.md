# Mimi（咪咪大王：零依赖代数与 AST 供应链及 AI Agent Skill 安全校验器）

**Tags:** security, supply-chain, ast, static-analysis, pypi, ci, skill-verifier, tool
**Source:** [@deepsuck555](https://x.com/deepsuck555/status/2135677414957273590)（另见 [@O0mG4KyR0fwiHJ7](https://x.com/O0mG4KyR0fwiHJ7/status/2135687341134229675)）· 2026-12-23 18:02（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [2468686928-cmd/mimi-king](https://github.com/2468686928-cmd/mimi-king)（MITNC-1.0）。

## When to use
在安装第三方 AI Agent Skills、PyPI 包或审查 CI / Git 提交历史（特别是防范 LeaderboardCoup 类型的技能投毒与 git-revert 洗白攻击）前，需要用无外部依赖的本地静态分析工具做快速安全筛查时使用。

## What it does
- **零依赖代数与 AST 静态校验**：无需联网调用大模型或安装庞大安全依赖栈，直接基于语法树与代数规则分析可疑载荷与执行流。
- **多供应链攻击面覆盖**：同时覆盖 PyPI 恶意包、CI 工作流投毒、git-revert 历史洗白以及 AI Agent Skills（`SKILL.md` 附带脚本）。
- **低误报实测数据**：作者公布 v1.1.1 在 2,000 个文件与 160 个完整良性包上实现 0 误报，在真实 PyPI 恶意样本集上 Youden's J 达 0.8553。

## Recipe / links
- Repo: https://github.com/2468686928-cmd/mimi-king

## Why it made the cut
在 Agent Skill 供应链攻击频发背景下，提供“零依赖 + 确定性 AST/代数静态校验”而非依赖易被绕过的 LLM 自审，适合嵌入本地安装前钩子或 CI 门禁。
