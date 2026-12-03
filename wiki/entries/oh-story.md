# Oh Story（ZenStory 网文写作技能包）

**Tags:** writing, web-novel, chinese, skill-pack
**Source:** [@fgchiu](https://x.com/fgchiu/status/2128096806093615223) · 2026-12-02 19:59（Asia/Shanghai）
**Engagement:** 来自盘点帖 4 赞；仓库 [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) 现 9,085★，MIT。README 标明 14 个技能，适配 Claude Code / Codex / Antigravity / OpenCode 等。

## When to use
要用编码 agent 写长篇或短篇网文：扫榜选材、拆爆款、搭大纲/细纲、写正文、追伏笔、去 AI 味、做封面时用。它复用你已在用的编程 agent 的模型，不必另配显卡。这不是已收录的 [drama-skills](drama-skills.md)（短剧/漫剧十二技能）。

## What it does
14 个 skill 覆盖网文全流程。入口是 `story`（`/story`），按一句话需求转交对应技能；另有大纲、正文、一致性检查、人设、考据、书稿检索、拆书抽取等专职角色，长篇缺细纲或追踪状态异常时会先拦住。安装后可在项目里跑 `/story-setup` 部署子代理与 hooks。README 有真实产出 demo，并指向部署排查文档。

同组织还有已收录的 drama-skills，以及 video-recap-skills（本窗未单独成条）。

## Recipe / links
- Repo: https://github.com/zenstory-ai/oh-story-claudecode（9,085★，MIT）
- 项目页：https://zenstory.ai/zh/oh-story
- 安装：
  ```bash
  npx skills add zenstory-ai/oh-story-claudecode -y -g
  ```

## Why it made the cut
高星、可安装、阶段清楚的网文技能包，与已收的短剧包互补。本窗帖子互动低，按高星漏收补上。
