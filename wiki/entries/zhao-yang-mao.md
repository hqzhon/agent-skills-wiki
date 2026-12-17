# 找羊毛（只读比价技能：核对历史低价、算券后到手价、按关注清单巡查，同款只推一次）

**Tags:** shopping, price-compare, deals, smzdm, watchlist, read-only, chinese, skill
**Source:** [@Lann330](https://x.com/Lann330/status/2132976152205779418) · 2026-12-16 07:08（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞。仓库 [gyf2026/zhao-yang-mao](https://github.com/gyf2026/zhao-yang-mao)，MIT；Star 数本轮未取到（GitHub API 限流）。

## When to use
想买某样东西时，让 agent 判断现在是不是最佳价；或者挂个定时任务盯关注清单、银行立减金和 AI 免费额度。

## What it does
- 三种用法：一次性查好价；说「扫一轮」按 `watchlist.md` 巡查；定时巡检时只输出推送正文，没有好价就不输出。
- 数据源：什么值得买（以「全部好价」为主力，不只看精选）、慢慢买、V2EX、赚客吧、LINUX DO、Slickdeals、CamelCamelCamel 等。
- 写死的五道筛选：门槛 → 新鲜度（超过 12 小时不推）→ 同款合并 → 打分排序 → 限额（一轮最多 3 条、同品类最多 2 条），由 `scripts/pick.py` 执行，同样输入得到同样输出。
- 全程只读：不下单、不领券、不发帖；需要登录的站点由你自己扫码，不经手密码。被验证码拦住和确实没有货会分开报告。

## Recipe / links
- 仓库：https://github.com/gyf2026/zhao-yang-mao（WorkBuddy、Claude Code 等客户端可装；README 写了定时巡检的前提：电脑不能休眠等）

## Why it made the cut
满足 ①②③：筛选门槛和顺序是确定的，只读边界和「没抓到不等于没有好价」的诚实报告值得借鉴。中文场景，社区信号很弱。
