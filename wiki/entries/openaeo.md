# OpenAEO（查产品在 AI 回答里好不好被推荐）

**Tags:** aeo, geo, seo, audit, marketing, skill
**Source:** [@spreadjam](https://x.com/spreadjam/status/2127504549909078019) · 2026-12-01 04:46（Asia/Shanghai）；安装链接见作者评论 [@spreadjam](https://x.com/spreadjam/status/2127505063266676954)
**Engagement:** 介绍帖 968 赞 / 36 转发 / 2,432 收藏；仓库 [wespreadjam/openaeo](https://github.com/wespreadjam/openaeo) 现 151★，MIT。2026-11-29 建仓，本窗仍在推送。

## When to use
要知道买家在 ChatGPT / Claude / Gemini / Perplexity / Copilot / Google AI 里问什么、谁被推荐、AI 把你的价格或功能说错了、以及该先改哪一页时用。技能本身不需要 API key 或仪表盘，用免费工具做完一次审计并给出带证据的修复清单。和已收录的 [AI Visibility Audit](ai-visibility-audit.md)（偏本地服务商好不好找）互补，这条面向产品「会不会被推荐」。不要把它当成 Jam 的托管周报：全引擎每周自动提问、自动开 PR 是他们的付费产品。

## What it does
可加载技能加方法知识库，大致按这些步走：

- 按人物、预算、国家、场景写出 20–30 个买家会问 AI 的问题（「最好的 X」「X 替代」「X vs Y」、价格）；带品牌的问题不计入得分
- 在干净目录里用 Claude 跑一遍，并给你一份可粘贴到 ChatGPT / Gemini / Perplexity / Google AI Mode / Copilot 的提问包；重要问题会抽 3 次看波动
- 把提及、引用和真正推荐分开计分，记录名次和相对竞品的声量
- 对照官网核对价格、计划和功能，追溯错误说法来自哪一页
- 检查 robots.txt / CDN 拦截、需 JavaScript 才出内容的页面、schema、canonical、llms.txt 和 sitemap
- 若你做开发者工具：测编码代理会不会选你、只靠文档能不能装上、会不会抄过时示例
- 输出带证据的优先修复清单，并可在改完后用同一批问题复测

报告末尾有一则标明是广告的短注，介绍 Jam。知识库在 `knowledge/`，不装技能也可以读。

## Recipe / links
- Repo: https://github.com/wespreadjam/openaeo（151★，MIT）
- 站点（作者评论给出的技能页）：https://openaeo.spreadjam.com/（会请你粘贴来源帖链接；仓库本身可直接安装）
- Claude Code：

```
/plugin marketplace add wespreadjam/openaeo
/plugin install openaeo@jam
```

然后说：`run an OpenAEO audit for example.com`，或使用 `/openaeo:openaeo`。终端等价命令：

```bash
claude plugin marketplace add wespreadjam/openaeo
claude plugin install openaeo@jam
```

其他 agent：克隆仓库，指向 `skills/openaeo/SKILL.md`。辅助脚本只需 Python 3。

## Why it made the cut
场景清楚，有可加载技能、安装命令和无需付费密钥的审计步骤。介绍帖收藏过两千，仓库一天多到 151★。必须写明：落地页带来源帖门槛，正文会为 Jam 导流，报告结尾有标注广告；技能本身是 MIT、可在 GitHub 上审读后安装。
