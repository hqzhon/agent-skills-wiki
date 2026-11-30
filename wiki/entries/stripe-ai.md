# Stripe AI（官方支付与接入技能包）

**Tags:** official, stripe, payments, billing, connect, skill-pack
**Source:** [@xiangxiang103](https://x.com/xiangxiang103/status/2127193460411359370) · 2026-11-30 08:10（Asia/Shanghai）
**Engagement:** 发现帖是一人公司工具盘点（18 赞 / 46 书签）；仓库 [stripe/ai](https://github.com/stripe/ai) 现 2,101★，MIT，2026-11-25 仍有推送。按官方可加载技能包收录。

## When to use
要让编码 agent 按 Stripe 当前最佳实践接支付、订阅计费、Connect 平台、Stripe Apps，或先做实现规划、查文档和目录，而不是凭训练数据里的过时 API 瞎写。

## What it does
官方仓库提供 11 个 Agent Skills（stripe-best-practices、stripe-pay、stripe-docs、stripe-implementation-planner、stripe-apps、stripe-projects、stripe-directory、connect-recommend、connect-required-verification-information、stripe-bfcm-dashboard、metronome），并按 Claude / Codex / Cursor / Grok / Gemini 等客户端打成官方插件。仓库里的旧 toolkit / 旧 MCP 包已弃用，官方改为托管 MCP（https://mcp.stripe.com）和这套技能/插件。接入支付或改线上配置时，仍应人工确认，不要把密钥交给技能脚本乱发。

## Recipe / links
- 仓库：https://github.com/stripe/ai
- 推荐走各客户端官方插件（会随仓库更新）：

```bash
claude plugin install stripe@claude-plugins-official
codex plugin add stripe@openai-curated
# Cursor: /add-plugin stripe
# Grok Build: grok plugin install stripe --trust
```

- 手动安装技能（不会自动更新，可用 `npx skills update -y` 刷新）：

```bash
npx skills add https://docs.stripe.com
```

## Why it made the cut
Stripe 官方维护、MIT、技能清单和安装路径清楚，补上一人公司「上线收钱」这一环。本窗来自盘点帖，依据是仓库本身，不是把整份 20 项清单再抄一遍。
