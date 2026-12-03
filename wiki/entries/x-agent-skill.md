# x-agent-skill（11 个技能起草 X 内容，发帖需你批准）

**Tags:** social, x-twitter, writing, growth, skill-pack
**Source:** [@fourj_x](https://x.com/fourj_x/status/2128519459229110429) · 2026-12-03 23:59（Asia/Shanghai）
**Engagement:** 出现在一篇 5 项盘点里（1 赞）；仓库 [Jakeschincariol/x-agent-skill](https://github.com/Jakeschincariol/x-agent-skill) 现 134★ / 23 forks，MIT。仓于 2026-09-29 创建后未见新的推送。与已收 [YouTube Agent Skill](youtube-agent-skill.md)、[Instagram Agent Skill](instagram-agent-skill.md)、[founder-skill](founder-skill.md) 等为同一作者的姊妹包。

## When to use
要用 agent 起草 X 帖子、评论、简介改写、周计划和数据分析，但由你本人发帖时用。不要让它自动发帖，也不需要 API key：README 写明「These skills write. You post.」和已收录的 [X导师.skill](x-mentor-skill.md)、[x-post-reader](x-post-reader.md) 互补：前者是中文方法论手册，后者是免登录阅读；本包是带钩子公式和本地工具的运营起草包。

## What it does
11 个技能（`/x-post`、`/x-comment`、`/x-profile`、`/x-viral` 等）加 9 个本地工具：按 X 的计数方式数字符、给首行打分、把草稿切成合适的线程、读已公开的排序代码、读你导出的分析。需要先花几分钟填写 `templates/voice.md`（或放到 `~/.claude/x/voice.md`），否则口吻会很通用。

## Recipe / links
- Repo: https://github.com/Jakeschincariol/x-agent-skill（134★，MIT）
- 把仓库地址发给 Claude 安装，并确认 `/x-post` 可用
- Claude Code 插件：`/plugin marketplace add Jakeschincariol/x-agent-skill` 后 `/plugin install x-agent`
- 或 `git clone` 后 `cp -r x-agent-skill/skills/x-* ~/.claude/skills/`

## Why it made the cut
可加载技能包、使用边界清楚，134★、MIT，补上该作者系列里缺的 X 运营包。本窗帖几乎无互动，且仓在 9-29 之后未再推送，收录时注明。
