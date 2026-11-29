# Demo Studio（把真实产品录成完整演示视频）

**Tags:** video, product-demo, playwright, ffmpeg, skill-pack
**Source:** [@jllkm11197](https://x.com/jllkm11197/status/2126853780163494269) · 2026-11-29 09:40（Asia/Shanghai）
**Engagement:** 本窗介绍帖 40 赞 / 3 转发 / 32 回复 / 16 书签，作者附了官网实操视频。仓库 [cyruspastelero/demo-studio](https://github.com/cyruspastelero/demo-studio) 现 2★，MIT，带 CI；有[在线剪辑器](https://demo-studio.pastelero.ph/#editor)和成品样片。

## When to use
独立产品要拍发布演示：你只说目标（例如「新用户建项目再邀请同事」），希望 agent **先出分镜计划，你点头后再用真浏览器录产品、剪辑并加旁白**。和已收的 [repo-cinema](repo-cinema.md) 不同：那边是从代码仓库用 Chrome CDP 渲出确定性演示片；这边录的是正在跑的真实应用（Playwright + 密钥打码）。默认旁白偏英文；作者主要在 Mac 上用，Linux 能跑但测得少。

## What it does
一套编排技能（`demo-studio` 加上 `demo-plan` / `demo-record` / `demo-edit` / `demo-handoff` 等）。你先在 Playwright 浏览器里登录测试账号或交出演示凭据；agent 写出故事弧、镜单和旁白草稿，**批准前不录像**。之后按场景录 1080p，打码密钥，做复核片、配免费旁白的成片，以及可选的宣传/教程切、4:5 和 9:16 版本、给剪辑师的交接包。本地 `npm run studio` 打开剪辑器，可改时间线、镜头和旁白时长。付费配音（如 ElevenLabs）和配乐是可选的。介绍帖提醒：录 60 秒素材可能临时占 0.5–1GB，最好留约 10GB 空间；项目较新，有坑正常。

## Recipe / links
- Repo: https://github.com/cyruspastelero/demo-studio（2★，MIT）
- 编排技能：[skills/demo-studio/SKILL.md](https://github.com/cyruspastelero/demo-studio/blob/main/skills/demo-studio/SKILL.md)
- 最快的方式是把仓库 README 里的安装说明交给你的编码 agent，或手动：
  ```bash
  git clone https://github.com/cyruspastelero/demo-studio.git
  cd demo-studio
  npm install
  bash scripts/doctor.sh
  bash scripts/new-workspace.sh ./demos
  ```
  需要 Node.js 20+、Python 3.10+、ffmpeg 和 Google Chrome；Playwright MCP 示例命令：`npx -y @playwright/mcp@0.0.84 --browser chrome`。默认配音走 macOS `say`。
- Claude Code 插件：`/plugin marketplace add cyruspastelero/demo-studio`，再 `/plugin install demo-studio@demo-studio`
- 在线试剪辑器：https://demo-studio.pastelero.ph/

## Why it made the cut
有分镜批准闸、真实产品录屏、密钥打码和本地剪辑器，SKILL.md 与安装/自检脚本齐全，和 repo-cinema / Launch Video 不是同一条流水线。仓还新、星很少，质量看这条「计划 → 录屏 → 质检」是否在你的环境跑通。
