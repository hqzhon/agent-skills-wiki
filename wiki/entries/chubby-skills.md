# Chubby Skills（14 个技能：把抖音 / B站 / 小红书 / 公众号等内容采集进本地 Markdown 知识库）

**Tags:** knowledge-base, chinese, content-ingest, transcription, bilibili, xiaohongshu, douyin, wechat, mcp, skill-pack
**Source:** [@aloneyue1988](https://x.com/aloneyue1988/status/2133172571927691618) · 2026-12-16 20:09（Asia/Shanghai）
**Engagement:** 推荐帖互动很低。仓库 [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills)，1,385★，MIT，v0.15.0，14 个 SKILL.md。

## When to use
收藏夹里攒了大量抖音、B站、小红书、公众号、X、播客内容，想把它们变成可搜索、能回查出处、能直接交给 agent 写作的本地素材库时。

## What it does
- 14 个技能 + CLI：按平台转写（bilibili / douyin / tiktok / podcast / weibo-transcribe）、公众号文章入库（wechat-article-ingest）、内容增强、知识库管理、学习笔记自动化、行业情报雷达等
- B站 / YouTube 优先抓字幕（yt-dlp，不用 GPU），抖音 / 微博 / 知乎走本地转录；笔记带作者、时间和原帖链接
- 核心链路只用 Python 标准库（需 Python 3.11+），不配 API Key；附知识库 MCP server
- README 明确不做反爬对抗，失败时走手动兜底

## Recipe / links
- `git clone https://github.com/chubbyguan/chubbyskills.git && cd chubbyskills`
- `python3 tools/chubby.py init --vault "$PWD/creator-vault"`
- `python3 tools/chubby.py ingest "<链接>" --no-enrich`，再 `python3 tools/chubby.py search "<关键词>"`
- 装进 agent 的方法见 README「安装到 Agent」

## Why it made the cut
满足 ①②③④：技能目录和命令完整，中文多平台采集场景清楚，仓库可验证且星数较高。
