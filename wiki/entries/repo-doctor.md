# repo-doctor（审计仓库、只修能证明的问题、再复跑检查，默认走分支 + PR）

**Tags:** code-audit, security, iac, ci-cd, tech-debt, agent-harness, remediation, skill
**Source:** [@astinashler](https://x.com/astinashler/status/2132784753115861258) · 2026-12-15 18:28（Asia/Shanghai）
**Engagement:** 作者帖 0 赞（新仓库）。仓库 [0xRuangsak/repo-doctor](https://github.com/0xruangsak/repo-doctor) 0★，MIT。

## When to use
AI 一下午写出一个应用后，想让 agent 把架构、安全、基础设施即代码、CI、测试、文档和技术债都过一遍，并在授权范围内修掉、复验时用；也适合检查 AGENTS.md、CLAUDE.md、Cursor rules、skills、MCP 配置和 hooks。

## What it does
1. 先把请求归类成模式，写下用户授权了什么。
2. 用 `scripts/discover.py` 盘点代码树，不预设语言、框架或云。
3. 运行项目自己的测试、lint、类型检查和构建，记录退出码。
4. 仅在用户要求修复时，按小批次修根因，并重跑受影响的检查。
5. 重读 diff，报告里分开写通过、失败和未运行，并在明确的权限边界下交付 git：默认交分支和 PR，只有明确授权才推 main。
- 领域参考文档按需加载，不对每个仓库套全清单；两个标准库脚本让结果不随模型措辞变化。

## Recipe / links
- 安装：`npx skills add 0xRuangsak/repo-doctor --skill repo-doctor -a claude-code -a codex -a cursor`（需 Node.js 22.20+）
- Skill：[skills/repo-doctor/SKILL.md](https://github.com/0xruangsak/repo-doctor/blob/main/skills/repo-doctor/SKILL.md)

## Why it made the cut
步骤具体、有脚本和显式的推送权限边界，符合 Agent Skills 规范；社区信号还很弱（0★），按配方质量收录。
