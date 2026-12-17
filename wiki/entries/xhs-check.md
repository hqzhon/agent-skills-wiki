# xhs-check（小红书发前质检：检查视频、字幕、封面的过审与限流风险）

**Tags:** xiaohongshu, chinese, content-review, pre-publish, ocr, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2133106426470125936) · 2026-12-16 15:46（Asia/Shanghai）
**Engagement:** 推荐帖互动低。仓库 [oil-oil/xhs-check](https://github.com/oil-oil/xhs-check)，156★，MIT，1 个 SKILL.md。

## When to use
小红书笔记发布前，想检查视频、字幕和封面里可能触发审核或限流的表达，又不希望敏感词被机械误杀时。

## What it does
- 结合本地 OCR、AI 上下文盲评和个人历史数据校准
- 运营词密度有基线：冷启动按作者正常视频 P90（约每分钟 2.5 次）计算，导入 5 条以上自己的字幕后改用个人基线

## Recipe / links
- `npx skills add oil-oil/xhs-check`（或在克隆后的仓库根目录 `npx skills add .`）
- 或把仓库地址发给 agent：「请帮我安装这个仓库里的 xhs-check Skill」；也可手动复制整个目录到技能目录

## Why it made the cut
满足 ①②③：有 SKILL.md 和安装方式，中文创作者场景明确，仓库可验证。
