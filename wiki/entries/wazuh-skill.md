# Wazuh Agent Skill（运维 Wazuh SIEM/XDR：代理、规则与解码器、告警调查、看板、监控）

**Tags:** security, wazuh, siem, xdr, detection-rules, soc, skill
**Source:** [@seguridadyredes](https://x.com/seguridadyredes/status/2133257450103152655) · 2026-12-17 01:46（Asia/Shanghai），引用自 Wazuh 用户的分享
**Engagement:** 转发帖 ♥12、RT2。仓库 [xezpeleta/wazuh-skill](https://github.com/xezpeleta/wazuh-skill)，3★，MIT，`wazuh/SKILL.md`。

## When to use
运维 Wazuh 4.x / 5.x 部署时：管理代理、编写和测试检测规则、调查告警、维护看板、配置监控和保留策略。

## What it does
- 代理与管理端：列出、筛选、重启、升级、分组、移除、集群健康；破坏性操作先预览，需明确同意
- 规则与解码器：编写 4.x XML 或 5.x YAML/Sigma 规则，离线 lint，用 logtest 测试，上传前备份
- 告警调查：查最吵的规则、来源 IP 和时间线，辅助调优误报
- 看板、索引器监控（阈值、密码喷洒、静默代理告警）、ISM 保留策略、主动响应 lint；脚本为无依赖的 Python 3

## Recipe / links
- `git clone https://github.com/xezpeleta/wazuh-skill.git`，把 `wazuh/` 目录放进 agent 的技能目录

## Why it made the cut
满足 ①②③：操作范围和安全预览机制写得清楚，安全运维场景明确，仓库可验证。
