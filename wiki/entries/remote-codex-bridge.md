# Remote Codex Bridge（云端 agent 当经理，用私网 SSH 派活给你电脑上的 Codex，再自己复核）

**Tags:** multi-agent, codex, remote, tailscale, ssh, verification, delegation, skill
**Source:** [@rhbrbrMing](https://x.com/rhbrbrMing/status/2132854745945760049) · 2026-12-15 23:06（Asia/Shanghai）
**Engagement:** 作者帖 2 赞。仓库 [zj280668-rgb/remote-codex-bridge-skill](https://github.com/zj280668-rgb/remote-codex-bridge-skill)，MIT；Star 数本轮未取到（GitHub API 限流）。

## When to use
你的个人 agent 跑在云上（或另一台机器），但代码、桌面应用和已登录的工具都在自己的 Windows 电脑上，电脑上也装好了 Codex CLI。

## What it does
1. 你把需求告诉云端经理 agent。
2. 经理把任务圈小：指定工作目录、文件、期望结果和检查项（prompt 越窄越省额度）。
3. Codex 在你电脑的指定目录里用 `codex exec` 执行。
4. 经理通过 SSH 自己复核：读回改动的文件、比对哈希、跑测试。Codex 说成功不算数。
5. 经理汇报：验证了什么、证据、token 用量，以及还没验证的部分。
- 角色可以按任务互换（经理实现、Codex 审查，或反过来）。
- 只走私网：Tailscale + 仅密钥 SSH，防火墙只放行 tailnet，不开公网端口；停一个服务或删一把 key 就能撤销。

## Recipe / links
- 仓库：https://github.com/zj280668-rgb/remote-codex-bridge-skill（README 有架构图和配置步骤）

## Why it made the cut
满足 ①②③：派活 → 独立复核 → 带证据汇报的流程清楚，安全边界具体。适合「云端 agent + 本地机器」的配置。社区信号很弱。
