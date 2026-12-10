# Muse UGC Skills（用 Muse 做真人感 AI UGC 视频：脚本 → 定妆 → 分镜 → 生成 → 成片，7 步）

**Tags:** ugc, video, muse, nano-banana, script, storyboard, review, chinese, skill-pack
**Source:** [@textboxoperator](https://x.com/textboxoperator/status/2130664882936648016) · 2026-12-09 22:04（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [Frio99/muse-ugc-skills](https://github.com/Frio99/muse-ugc-skills) 60★，MIT，2026-12-05 首次发布。

## When to use
想做一条看起来像真人用手机随手拍的 UGC 视频（带货广告、社媒起号、推广 App、品牌内容），需要有人一步步带着从台词脚本走到成片时。用户说「做一条 UGC 视频」「AI UGC」「用 Muse 做视频」「真人口播视频」时使用。

## What it does
- **muse-ugc-video**（全流程引导）：先做第 0 步准备（选手动还是自动、建项目文件夹），再按 7 步走：台词脚本 → 找真人照片反推提示词 → 定妆母图 → 视频分镜脚本 → 每段首帧 → Muse 生成并逐段审片 → 剪辑成片。每步开头说清要做什么，结尾等用户确认；进度写进 `progress.md`，中断后接着做。
- 分工原则：说什么由用户定，怎么拍得像真人由 agent 带。
- 避坑清单：主要覆盖「一个人在室内用手机自拍、手里拿产品」这类视频；审片校准时用户每提一条意见就记成一条规则。
- **photo-reverse-prompt**：一张真人照片反推成能还原它的英文生图提示词。
- 脚本：Nano Banana Pro 生图、多段视频交给 Muse 生成并下载、抽帧和母图 / 产品图拼对比图查脸或包装漂移；`muse2api-patch` 让一个 Muse 账号并发生成多段。
- 剪辑可用开源 Hypit 官方 Skill，或按 agent 写的剪辑单在 CapCut 手动剪。

## Recipe / links
- Repo: https://github.com/Frio99/muse-ugc-skills
- 安装（README）：
  ```bash
  npx skills add Frio99/muse-ugc-skills -g
  ```
  或把 `skills/` 下两个文件夹复制到 `~/.claude/skills/`。
- 手动做（默认）只需 Gemini 网页版、Muse 账号和剪辑软件；自动做需 Gemini API Key、Docker + muse2api。密钥放 `~/.muse-ugc/.env`。

## Why it made the cut
中文流程型技能，7 步、分工和确认点都写清，有避坑清单和抽帧对比审片。60★、MIT，安装命令明确。介绍帖无互动，收录依据是仓库。与 Muse Video Prompt Skill 不同：这条是从脚本到成片的带教流程。
