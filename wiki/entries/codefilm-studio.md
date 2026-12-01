# CodeFilm Studio（纯代码 1080p60 商业宣传片）

**Tags:** video, launch, webgl, canvas, commercial, skill
**Source:** [@Leviwoyun](https://x.com/Leviwoyun/status/2127717446014660631) · 2026-12-01 18:52（Asia/Shanghai）
**Engagement:** 介绍帖 45 赞 / 24 收藏；仓库 [WoYun520/codefilm-studio](https://github.com/WoYun520/codefilm-studio) 现 3★ / 2 forks，Apache-2.0。同一作者已收录 [GIF 工厂（gif-factory）](gif-factory.md)（929★）。仓库今天刚建，星数会落后于帖子热度。

## When to use
要把产品简介或 GitHub 仓库做成 1080p 60fps 商业发布片，又不想花 AI 视频额度、也不想开 Blender / Remotion 时用。适合「做一条产品宣传片 / 发布会视频 / 仓库展示片」，并指定或混搭现成风格。

## What it does
可加载的统一导演技能（根目录 `SKILL.md`），后面挂 32 个按需读取的风格包，分 SaaS/开发工具、社论、硬件光学、金融终端、游戏/科幻等五类。画面用 HTML5 Canvas + WebGL2 本地绘制，配乐可走纯本地程序化合成或导入 MP3 对拍；渲染前会出 16 帧质检图查遮挡和裁切。技能要求先选 1 个主风格再读对应 `styles/<id>/style.md`，避免一次把全部风格包塞进上下文。

## Recipe / links
- Repo: https://github.com/WoYun520/codefilm-studio（Apache-2.0，3★）
- 安装：`npx skills add WoYun520/codefilm-studio`
- 技能入口：[SKILL.md](https://github.com/WoYun520/codefilm-studio/blob/main/SKILL.md)
- 需要本机或环境里有 Chromium（CDP 截帧）和 FFmpeg；出片是本地渲染，先看磁盘和权限。

## Why it made the cut
场景清楚，有完整 SKILL.md、32 个风格包和安装命令。本窗介绍帖互动明显高于新仓星数；作者已有可验证的 gif-factory。和已收录的 [BB-Video](bb-video.md)（37 种风格 + URL 调研）、[product-launch-motion](product-launch-motion.md)、[launch-video-skill](launch-video-skill.md) 互补：这条强调零 AI 视频额度的 WebGL2 商业风格包，而不是 Remotion 或提示词出片。
