# bug-bounty-hunting-prompts（证据优先的漏洞赏金狩猎 Agent Skills）

**Tags:** security, bug-bounty, pentest, evidence-first, claude-code, codex, skill-pack
**Source:** [@mdp_sec](https://x.com/mdp_sec/status/2135593745470857625)（仓库回复 [2135593746448199843](https://x.com/mdp_sec/status/2135593746448199843)）· 2026-12-23 12:30（Asia/Shanghai）
**Engagement:** ❤️25 🔁0 🔖15。仓库 [mdpsec/bug-bounty-hunting-prompts](https://github.com/mdpsec/bug-bounty-hunting-prompts)（作者称 1,000+★）。

## When to use
用 Claude Code 或 Codex 辅助开展授权范围内的 Bug Bounty（漏洞赏金）挖掘，希望避免模型仅凭单轮静态阅读臆测误报、要求严格先锁 Scope 再用真实流量验证时加载。

## What it does
- **Scope-first 门控**：在开始测试循环前先锁定授权资产与测试边界，防止越界探测。
- **证据优先循环（Evidence-first loop）**：强制 Agent 用真实请求/响应流量复现并证明漏洞存在，减少幻觉式安全报告。
- **面向编码 Agent 适配**：提供可直接接入 Claude Code 与 Codex 工作流的提示词与 Agent Skills。

## Recipe / links
- Repo: https://github.com/mdpsec/bug-bounty-hunting-prompts

## Why it made the cut
针对 AI 辅助漏洞挖掘最常见的“单轮臆测、高误报”问题，将授权范围锁定与真实流量举证固化为可复用 Agent Skill 循环，社区互动信号强。
