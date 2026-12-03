# x-post-reader（免登录、免 API key 读 X）

**Tags:** twitter, x, research, mcp, cli, skill
**Source:** [@pingfengjj](https://x.com/pingfengjj/status/2128437311017017827) · 2026-12-03
**Engagement:** 介绍帖 0 赞；仓库 [escape9th/x-post-reader](https://github.com/escape9th/x-post-reader) 现 86★ / 9 forks，MIT；2026-10-18 之后未见推送。

## When to use
agent 直接抓 `x.com` 只能拿到要登录的 JS 空壳，而你想只读地看一条帖子（含长文）、评论、线程、用户时间线、公开粉丝/关注、热门或搜索时用。不需要 X API key，也不能发帖、点赞或看私密内容。搜索接口经常空结果，找具体内容时最稳的是读链接。和 [Agent Reach](agent-reach.md)、[muse-grok-x-search](muse-grok-x-search.md)、[last30days](last30days-skill.md) 互补。

## What it does
一个仓库三种用法：根目录 `SKILL.md`（Claude Code / Codex / dsh）、MCP server（11 个工具：读帖、评论、线程、时间线、媒体、粉丝/关注、用户、热门、搜索），以及零第三方依赖的 Python CLI `scripts/xpost.py`。实现走免费公开镜像 FxEmbed / fxtwitter，不直接抓 x.com。

## Recipe / links
- Repo: https://github.com/escape9th/x-post-reader（86★，MIT）
- 安装：`git clone https://github.com/escape9th/x-post-reader`，再按 agent 拷到 `~/.claude/skills/` 或 `~/.agents/skills/`
- MCP：`pip install "mcp<2"`，再把 `mcp/server.py` 配进 MCP 客户端
- CLI 示例：`python scripts/xpost.py tweet <url-or-id>`；`thread` / `replies` / `timeline` / `search` 见 README
- 镜像有速率限制（文档写约 1000 次/分钟）；互动数据是抓取时刻的快照

## Why it made the cut
有可加载技能、MCP 和 CLI，使用场景和局限写得很清楚。86★，仓最近推送停在 2026-10-18；按仓库完整度和与其他 X 阅读条目的互补收录。搜索不是完整索引。
