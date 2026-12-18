# skill-gate（零依赖 Agent Skill 安装闸门 CLI：安装前扫描注入、密钥外传、Token 成本与触发冲突）

**Tags:** security, audit, cli, token-cost, prompt-injection, skill-tooling
**Source:** [@su_eliot](https://x.com/su_eliot/status/2133770517622780235) · 2026-12-18 11:45（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Eliot5566/skill-gate](https://github.com/Eliot5566/skill-gate)（MIT）。

## When to use
准备用 `npx skills add` 安装第三方 Skill 仓库（尤其是动辄几十上百个 `SKILL.md` 和脚本的大包）前，想先做一轮自动化安全、Token 开销和触发冲突体检再放行。

## What it does
- 定位为 Agent Skills 的「VirusTotal + Lighthouse」日常安装闸门，零外部依赖、支持离线运行
- 在安装前扫描 prompt injection、敏感密钥外传风险、每轮常驻上下文 Token 成本（实测热门包跨度从 +32 到 +8,765 tokens/turn）以及与现有技能的触发描述冲突
- 对高风险技能包自动拦停并输出评分与差异供人工审阅

## Recipe / links
- 仓库：https://github.com/Eliot5566/skill-gate
- 直接替代 `npx skills add`：`npx @eliot5566/skill-gate add owner/repo -g`

## Why it made the cut
满足 ①②③：直击 Agent Skills 生态最现实的供应链安全与上下文膨胀痛点，零依赖一条命令即可落地。
