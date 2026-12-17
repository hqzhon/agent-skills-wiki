# Researcher Skills（学术研究技能集：找文献、找论据、改写润色、选期刊、解读统计结果）

**Tags:** academic, research, literature-search, journal-selection, writing, claude-code-plugin, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2133049478915793383) · 2026-12-16 12:00（Asia/Shanghai）
**Engagement:** 安装提示词帖 1 赞。仓库 [vadym-khodak/researcher-skills](https://github.com/vadym-khodak/researcher-skills)；Star 数与许可证本轮未确认。

## When to use
写论文或做综述时，需要找文献、给某个论断找出处、润色或改写段落、挑投稿期刊、把统计输出写成文字。

## What it does
- 找资料：`search-sources`（Scholar、Semantic Scholar、PubMed 等）、`search-guide`（检索式与数据库选择）、`find-claims`（为具体论断找支持文献）
- 写作：`grammar-check`、`paraphrase`、`simplify`、`expand-paragraph`、`improve-structure`
- 投稿：`journal-selector`（按范围、影响因子、收录情况比较期刊）、投稿信等
- 分析：`statistical-explainer` 等
- `workflows/` 下有多视角审稿工作流（`review-paper.js`）

## Recipe / links
- Claude Code：`/plugin marketplace add vadym-khodak/researcher-skills` → `/plugin install researcher-skills@researcher-skills`
- 审稿工作流：把 `workflows/review-paper.js` 软链到 `~/.claude/workflows/`
- 原帖附的安装提示词要求：期刊指标必须注明年份与来源、不得编造；候选期刊分冲刺 / 稳妥 / 备选三档

## Why it made the cut
满足 ①②③：每个技能都写了触发语，覆盖研究写作全流程，可直接按场景挑用。
