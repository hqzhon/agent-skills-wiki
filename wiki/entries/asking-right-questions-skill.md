# Asking the Right Questions Skill（《学会提问》批判性审查）

**Tags:** critical-thinking, writing, prompts, chinese, skill
**Source:** [@HanQiqun](https://x.com/HanQiqun/status/2127972253967221161) · 2026-12-02 11:44（Asia/Shanghai）
**Engagement:** 第一方发布，1 赞 / 0 转 / 2 回复 / 0 收藏 · [Henry2012/asking-right-questions-skill](https://github.com/Henry2012/asking-right-questions-skill) · MIT · 0★

## When to use
要审查一个观点、方案、研报或提示词，希望 agent 先复述核心主张、再只问最能改变判断的几个问题，而不是顺着夸或甩出一长串检查清单的时候。默认不会在未授权时改写原文。

## What it does
作者称按《学会提问》（第 12 版）正文提炼了 12 项审查方法、3 种隔离工作模式（批判性提问 / 提示词只诊断 / 明确要求后才改写）和 13 条边界测试。调用时按需分段读取方法论，不默认整本装进上下文；并声明 `allow_implicit_invocation: false`，需显式点名才会启用。这是方法蒸馏，不能替代原书。

## Recipe / links
- Repo: https://github.com/Henry2012/asking-right-questions-skill （MIT，0★；2026-12-02 新建）
- 安装：`npx skills add Henry2012/asking-right-questions-skill`
- 或把 `skills/asking-right-questions` 拷到 `~/.claude/skills/` / `~/.agents/skills/`
- 入口：[skills/asking-right-questions/](https://github.com/Henry2012/asking-right-questions-skill/tree/main/skills/asking-right-questions) · [methodology.md](https://github.com/Henry2012/asking-right-questions-skill/blob/main/skills/asking-right-questions/references/methodology.md)

## Why it made the cut
有可安装技能、模式边界、显式触发和评测文件，场景清楚。本窗几乎没有社区热度，星数也还是 0，但材料和结构可以复核。注意它是对一本受版权保护著作的方法蒸馏，条目只指向开源技能，不转载书中正文。
