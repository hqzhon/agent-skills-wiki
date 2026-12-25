# viral-hook-launch（官网链接一键生成 7 秒 1080p 60fps 发布短片 Skill）

**Tags:** video, remotion, launch-video, marketing, branding, nodejs, mit, skill
**Source:** [@zyvre_ic](https://x.com/zyvre_ic/status/2136054412170690775) · 2026-12-24 19:00（Asia/Shanghai）
**Engagement:** ❤️0 🔖0。仓库 [atharvamhaske/viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch)（MIT）。

## When to use
产品上线、发推宣发或做 Product Hunt 预热时，只需丢给 Agent 一个官网 URL，就想快速产出一支贴合品牌视觉的 7 秒高节奏发布钩子短视频（`out/hook.mp4`）时使用。

## What it does
- **自动品牌资产提取**：从目标站点抓取导航栏 Logo（或站点图标并自动重着色适配明暗/品牌底色）、按钮与标题的主品牌色、标题/正文字体，以及手机与桌面端真实截图。
- **30 镜头快转慢节奏成片**：Logo 居中定锚，围绕其快速切出 30 个镜头再逐步放慢落版到品牌名，通过 Remotion 渲染为 `1920x1080`、`60 fps` 的 7 秒 MP4。
- **逐帧自检 + 无 Agent 独立模式**：支持导出接触表（`npm run sheet`，依赖 ffmpeg）供 Agent 检查每一帧，也可脱离 Agent 直接用 Node 22.18+ 运行。

## Recipe / links
- Repo: https://github.com/atharvamhaske/viral-hook-launch
- Install: `npx skills add atharvamhaske/viral-hook-launch`（或复制 `skills/viral-hook-launch` 到 `~/.claude/skills`）

## Why it made the cut
独立开发者和出海产品极高复用度的轻量视频 Skill：一条 URL 输入即可自动对齐品牌色与字体，零剪辑门槛产出 1080p 60fps 宣发短片。
