# Cross-Border E-Commerce AI Skills（跨境运营知识库与 9 个技能）

**Tags:** ecommerce, marketplace, operations, chinese, skill-pack
**Source:** [@evander2021](https://x.com/evander2021/status/2128392701578203599) · 2026-12-03
**Engagement:** 介绍帖 3 赞 / 3 收藏；仓库 [kangise/ecommerce-ai-skills](https://github.com/kangise/ecommerce-ai-skills) 现 128★ / 24 forks，CC0-1.0，2026-11-30 仍有推送。

## When to use
要给 agent 做跨境电商运营辅助时用：Amazon / Shopify / TikTok Shop 等平台的 Listing、广告、客服、合规、库存、定价与选品研究。它把平台字符上限等硬约束写进技能，并要求缺真实数据时不要编造销量和售价。不要用它自动改线上店铺：写操作走「提案 → 人工审批 → 执行」。和已收录的 [commerce-agent-skills](commerce-agent-skills.md) 不是同一包——那套偏向店铺工程实现（支付、webhook、库存代码），这一套偏向卖家运营知识库与只读查询。

## What it does
一份源稿两种用法：69 章中英日指南给人读，9 个可安装技能给 agent 用（`ecom-listing`、`ecom-advertising`、`ecom-customer-service`、`ecom-compliance`、`ecom-applicability`、`ecom-inventory`、`ecom-pricing`、`ecom-research`、`ecom-social`）。另有本体约束、带自检的 Prompt、MCP（只读资源和查询工具），以及可选的本地 Commerce Agent OS 演示界面。数字声称有 CI 校验；预测类任务在样本不足时会停手。

## Recipe / links
- Repo: https://github.com/kangise/ecommerce-ai-skills（128★，CC0-1.0）
- 在线指南：https://kangise.github.io/ecommerce-ai-skills/en/
- Claude Code 插件：`/plugin marketplace add kangise/ecommerce-ai-skills`，再 `/plugin install ecommerce-ai-skills@ecommerce-ai-skills`
- 本地演示：`pip install "ecommerce-ai-skills[mcp] @ git+https://github.com/kangise/ecommerce-ai-skills"`，然后 `opc-ecommerce demo-seed` / `opc-ecommerce demo`
- 接 Amazon SP-API、Amazon Ads 或 Shopify 时需自备凭证；未授权不得改线上数据

## Why it made the cut
有可安装技能、清楚的使用边界和可核对的仓库（CC0、近期仍在推送）。128★ 中等信号；本窗来自第三方介绍帖。接真实店铺前要审权限，写操作必须人工审批。
