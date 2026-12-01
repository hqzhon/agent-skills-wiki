# Jason Zhu GEO/SEO Skills（知识图谱、AEO 与 AI 搜索流量）

**Tags:** seo, geo, aeo, schema, marketing, skill-pack
**Source:** [@GoSailGlobal](https://x.com/GoSailGlobal/status/2127813527343903028) · 2026-12-02 01:14（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 9 赞 / 12 收藏 / 1 转；技能以 MIT 发布在 [jasonzhu.ai/skills](https://jasonzhu.ai/skills)，提供 raw `skill.md` 直链和一行 curl 安装。本窗未见独立 GitHub 仓库。介绍帖点名 4 套生产配方，落地页现列出 10 套。

## When to use
要排查品牌或创始人在 Google Knowledge Graph / ChatGPT / Perplexity / Gemini 里认错、漏推荐，或要做可复现的多引擎 AEO 月榜、GSC 品牌词与 GA4 AI 引荐归因、llms.txt / AI 爬虫 robots、Schema.org `@graph`、去库存图的内容剪枝时用。和只给出「AI 可见度修复清单」的审计技能分工不同。

## What it does
面向 Claude Code、Cursor、Codex 的一套可加载 `SKILL.md` 玩法，作者称从真实出海项目和 OpenSEO MCP 实战提炼。介绍帖点名的 4 套是：

- `geo-entity-gap-audit`：Entity Home 与 `@id`、`sameAs` 卫生、重名碰撞、站外双向引用，输出健康度记分卡和可粘贴的 JSON-LD 补丁（已核对全文，5 步工作流完整）
- `aeo-answer-index`：可复现的 20-prompt、四引擎（ChatGPT / Perplexity / Gemini / Claude）推荐月榜，附 CC BY 4.0 数据集 JSON-LD
- `gsc-genai-branded-halo`：GSC `brandedClassification` + Generative AI 导出，配合 GA4 ChatGPT/Perplexity 引荐正则
- `seo-image-chisel`：去掉 AI 废话和装饰图，约束真实截图 / 确定性 SVG、≤220KB WebP 与高信息密度段落

落地页另外还有 llms.txt 校验、AI 爬虫 robots 审计、Schema.org `@graph` 构建、GA4 AI 搜索流量、面向引用的 Reddit 策略、Next.js/SaaS 技术 SEO 上线前审计等。部分步骤可选用 OpenSEO MCP 加速，但技能正文也可以按手工清单执行。

## Recipe / links
- 目录与 raw 直链：https://jasonzhu.ai/skills（frontmatter 声明 MIT）
- 安装示例（知识图谱审计）：
  ```bash
  mkdir -p .claude/skills/geo-entity-gap-audit && curl -fsSL https://jasonzhu.ai/skills/geo-entity-gap-audit/skill.md -o .claude/skills/geo-entity-gap-audit/SKILL.md
  ```
- 已核对的技能原文：https://jasonzhu.ai/skills/geo-entity-gap-audit/skill.md
- 介绍帖还给出了其它技能的同样 curl 安装方式；装前打开对应落地页确认路径。

## Why it made the cut
第一方开源、使用场景清楚，至少一套 `SKILL.md` 全文可复核，步骤具体且声明 MIT。介绍帖互动一般，也还没有 GitHub 仓可看提交历史，所以把完整 10 套都当作同一作者的技能包来收，而不是拆成十条。和已收录的 [OpenAEO](openaeo.md)、[SEO Skills](seo-skills.md)、[SEO Prompt Master](seo-prompt-master.md) 互补：这条更偏知识图谱实体卫生、可复现 AEO 月榜和 GSC/GA4 的 AI 流量归因。
