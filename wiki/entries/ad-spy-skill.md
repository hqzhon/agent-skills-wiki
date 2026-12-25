# Ad Spy Skill（Claude Code 竞品 Meta 广告库情报采集与视频脚本拆解 Skill）

**Tags:** marketing, meta-ads, competitive-intelligence, video-transcription, claude-code, skill
**Source:** [@pixclipper](https://x.com/pixclipper/status/2136168636700369068) · 2026-12-25 02:34（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [tenfoldmarc/ad-spy-skill](https://github.com/tenfoldmarc/ad-spy-skill)。

## When to use
做跨境电商、独立产品或投放增长，需要定期追踪竞品在 Meta Ad Library 的在投广告、筛选长跑赚钱素材、拆解视频开头钩子并改编成自己产品广告创意时使用。

## What it does
- **一次配置、增量刷新**：首次运行记录自家业务与竞品 Meta Ad Library 链接，后续每次运行 `/ad-spy` 仅增量处理新增在投广告，刷新速度快。
- **素材下载 + 视频转录抽帧**：自动抓取图片与视频广告，对视频进行语音转录与关键帧提取，还原口播钩子（spoken hook）、屏幕字幕（on-screen text）与完整脚本。
- **长跑识别与角度输出**：按投放时长（识别大概率盈利的长跑广告）与最新上线排序，标记疑似再营销广告，输出 3–5 个适配自身产品的创意切入角度，并可衔接 `/ad-copy`、`/ad-image-gen`、`/video-ad-copy` 直接产出。

## Recipe / links
- Repo: https://github.com/tenfoldmarc/ad-spy-skill
- Install: 参考仓库 README 将 `SKILL.md` 放入 Claude Code skills 目录，在对话中运行 `/ad-spy`

## Why it made the cut
把繁琐的竞品广告库人工刷片、扒脚本、判长跑与写改编角度串成一条可重复触发的增量情报流水线，场景清晰、步骤具体。
