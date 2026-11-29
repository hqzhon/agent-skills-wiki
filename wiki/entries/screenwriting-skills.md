# screenwriting-skills（编剧 / 剧集 / 戏剧的 27 个专业技能）

**Tags:** screenwriting, tv, dramaturgy, writing, skill-pack
**Source:** [@fngly343149](https://x.com/fngly343149/status/2126927291360096665) · 2026-11-29 14:32（Asia/Shanghai）
**Engagement:** 本窗介绍帖 2 赞 / 2 书签。仓库 [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) 现 2,213★，MIT。

## When to use
要把长篇小说拆成剧集大纲、修「太直白」的对白、给 12 集剧排幕和 act out，或建一个可追踪进度的编剧项目时用。这是给 Claude Code / Codex 的开放 Agent Skills 包，不是视频渲染工具；和已收的成片类技能（如 [Claude Shorts Skills](claude-shorts-skills.md)）不是同一件事。

## What it does
27 个技能，作者称蒸馏自 47 本技法书和 23 卷已出版剧本 / 乐谱 / 剧作（中、美、英、日、韩）。技能正文用中文写，但你可以用中 / 英 / 日 / 韩 / 法提问，agent 按你的语言回答。示例：`sw-series-structure`、`sw-dialogue`、`sw-scene-craft`、`sw-chinese-series-practice`、`sw-series-engine-bible`、`sw-workflow`。介绍帖举的例子是把 40 万字小说拆成 40 集剧本——这是作者场景，不是本窗独立核实的一次运行记录。

## Recipe / links
- Repo: https://github.com/jtydhr88/screenwriting-skills（2,213★，MIT）
- Claude Code：
  ```
  /plugin marketplace add jtydhr88/screenwriting-skills
  /plugin install screenwriting@screenwriting-skills
  ```
  之后用 `/screenwriting:<skill>`，例如 `/screenwriting:sw-dialogue`。
- Codex：`codex plugin marketplace add jtydhr88/screenwriting-skills`，再在插件列表里安装 Screenwriting Skills。
- 也可把 `plugins/screenwriting/skills/*` 复制到 `~/.claude/skills/` 或 `~/.agents/skills/`。

## Why it made the cut
场景清楚，技能数量和安装路径明确，MIT，星数有信号。来源书单和「40 万字小说拆 40 集」是仓库 / 介绍帖的自我陈述，用的时候仍要按你的剧本验收。
