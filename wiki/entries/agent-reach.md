# Agent Reach（给 agent 补上读不到的公开网页）

**Tags:** research, social, cli, mcp, chinese, skill
**Source:** [@123dghas](https://x.com/123dghas/status/2128381469051502859) · 2026-12-03
**Engagement:** 本窗出现在一篇 8 项盘点里（1 赞 / 2 收藏）；仓库 [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) 现 116,855★ / 10,548 forks，MIT，2026-11-24 仍有推送。

## When to use
编码 agent 的自带网页搜索/读取拿不到正文、评论或字幕，而你要只读地搜或读 X、Reddit、YouTube、GitHub、B 站、小红书、V2EX、雪球、LinkedIn/Boss 直聘职位、Instagram、Facebook、小宇宙等公开内容时用。不要用它发帖、评论、点赞或私信，也不要让 agent 代为登录或索要密码。和已收录的 [last30days](last30days-skill.md)、[x-post-reader](x-post-reader.md)、[Social Media Research Skills](social-media-research-skills.md) 互补：Reach 是多平台只读 CLI/技能/MCP，不是近 30 天调研包，也不依赖付费社媒 API。

## What it does
可加载技能 `agent_reach/skill/SKILL.md`：优先检查会话里是否已挂上 Agent Reach MCP；没有再走本地 `agent-reach` 命令。公开内容先用 agent 自带工具，不够再补渠道。安装入口是把仓库的 `docs/install.md` 交给 agent 执行；装好后可用大白话加/去掉渠道、查看状态、升级或卸载。部分平台会复用你本机已有登录，或打开窗口由你本人登录。设置集中在 `~/.agent-reach/`。

## Recipe / links
- Repo: https://github.com/Panniantong/Agent-Reach（116,855★，MIT）
- 技能路径：https://github.com/Panniantong/Agent-Reach/blob/main/agent_reach/skill/SKILL.md
- 安装：把这句话发给 agent：`帮我安装 Agent Reach：https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md`
- 文档：https://github.com/Panniantong/Agent-Reach/blob/main/docs/install.md
- 注意：PyPI 上的 `agent-reach` 包不是本项目，不要从 PyPI 安装

## Why it made the cut
有可加载技能、只读边界写清楚，并提供 CLI/MCP 与一句话安装。116,855★、MIT，本窗来自盘点帖漏收。提醒：部分渠道需要你本人登录；密钥不要发在聊天里。
