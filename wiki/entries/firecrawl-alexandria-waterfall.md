# firecrawl-alexandria-waterfall（B2B 决策人查找：先读公开法律声明页，再按额度上限逐级付费补全）

**Tags:** lead-enrichment, b2b, firecrawl, cost-guard, impressum, waterfall, typescript, skill
**Source:** [@MallorcaSignals](https://x.com/MallorcaSignals/status/2132873965265732036) · 2026-12-16 00:22（Asia/Shanghai）
**Engagement:** 作者帖 0 赞。仓库 [HeinzNaumann/firecrawl-alexandria-waterfall](https://github.com/HeinzNaumann/firecrawl-alexandria-waterfall)，MIT，零依赖 TypeScript；Star 数本轮未取到（GitHub API 限流）。

## When to use
让 agent 给一批公司域名找负责人和邮箱时，不想每个域名都跑付费检索、默认拉手机号，白白烧额度。

## What it does
四级「瀑布」，每一级命中就停：
0. 直接 HTTP 抓取 `/impressum`、`/aviso-legal`、`/legal`、`/team` 等公开页（0 额度）。德国、西班牙法律要求在这些页公开公司负责人。
1. 页面需 JS 渲染或被拦时，才用 Firecrawl `/v1/scrape`（1 额度，`onlyMainContent`）。
2. 找到负责人和直邮就结束；只有姓名时，用 `people_company_enrich` 补全（10 个一批，只要 work_email）。
3. 完全没找到时，才用 `people_company_search`（25 个一批，按职级过滤），再按 hunter → findymail → prospeo → dropcontact 顺序付费兜底。
- 每次调用都设 `max_credits` 上限，除非加 `--include-mobile`，否则不要手机号。

## Recipe / links
- 仓库：https://github.com/HeinzNaumann/firecrawl-alexandria-waterfall（需 Node.js ≥22.18，用 `node:test` 测试）
- 注意：抓取和联系个人信息前，先确认符合目标地区的隐私法规（如 GDPR）和你的使用场景。

## Why it made the cut
满足 ①②③：省钱步骤和每级的停止条件写得具体，「先免费、后付费、每次设上限」的做法也适用于别的付费 API。场景偏获客，社区信号很弱。
