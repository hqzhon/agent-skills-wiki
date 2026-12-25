# web-vuln-skills（授权 Web 安全测试手册与 Agent Runbook）

**Tags:** security, pentest, appsec, audit, web, checklist, skill
**Source:** [@SaifuddinAmri](https://x.com/SaifuddinAmri/status/2134910993620783345) · 2026-12-21 15:17（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖2。仓库 [DsokeyyV/web-vuln-skills](https://github.com/DsokeyyV/web-vuln-skills)（77★ / 17 forks，MIT）。

## When to use
在**明确获得书面授权**的自有系统、安全实验环境、CTF 或明确范围内的 Bug Bounty 项目中，用 AI Agent 辅助开展系统化 Web 应用安全审计与复现验证时加载。严禁用于未授权第三方目标。

## What it does
- **21 类 Web 漏洞第一性原理参考**：覆盖 SQLi、NoSQL/LDAP/XPath 注入、XSS、CSRF、CORS、SSRF、XXE、LFI/RFI、命令注入、SSTI、文件上传、反序列化、IDOR/越权、JWT/OAuth/SAML、API/GraphQL、请求走私、缓存投毒、原型污染、竞态条件与信息泄露等。
- **分阶段门禁 Runbook**：强制先填写 `templates/agent-engagement-brief.md`（授权、范围、速率限制、影响级别），并按 `docs/03-agent-workflow.md` 与 `checklists/agent-run.md` 分阶段推进；**默认在 Phase 2 产出攻击面清单（`recon/endpoints.tsv`）、鉴权图与高优假设后停止，经人工审核再决定是否进入验证探测**。

## Recipe / links
- 仓库：https://github.com/DsokeyyV/web-vuln-skills
- 核心入口：根 `SKILL.md`（8.6KB）+ `AGENTS.md` + `templates/agent-engagement-brief.md` + `checklists/agent-run.md`
- 使用方式：在私有审计工作区复制并填好 `agent-engagement-brief.md`，再加载 `SKILL.md` 按阶段运行。

## Why included
77★、MIT 协议，不是粗暴堆砌 payload，而是带有「授权任务书 + 分阶段人工复核门禁 + 根因/检测梯队」的工程化安全审计 Skill。
