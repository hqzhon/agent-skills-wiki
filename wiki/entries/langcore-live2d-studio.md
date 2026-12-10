# LangCore Live2D Studio（一张角色设定图 → 47 层零 SDK 网页 Live2D 虚拟形象）

**Tags:** live2d, avatar, vtuber, 2.5d, webgl2, nano-banana, face-tracking, physics, cloudflare, skill
**Source:** [@Alacritic_Super](https://x.com/Alacritic_Super/status/2130659495949062631) · 2026-12-09 21:43（Asia/Shanghai）；另见 [@yopd3y](https://x.com/yopd3y/status/2130760980632150363)
**Engagement:** 介绍帖 4 赞 / 1 收藏；仓库 [Misakago/langcore-live2d-studio](https://github.com/Misakago/langcore-live2d-studio) 317★，MIT，2026-12-09 首次发布，最近推送 2026-12-10 01:13（Asia/Shanghai）。

## When to use
想用一张角色立绘 / 设定图做一个能在浏览器里互动的 2.5D Live2D 风格虚拟形象或虚拟主播皮套，并且不想依赖闭源 Cubism SDK 时。用于搭建、绑定、打磨、视觉测试、打包和部署网页 Live2D 形象或 Studio。

## What it does
仓库 `.agents/skills/nb3-live2d-studio/SKILL.md` 给出 6 个阶段的端到端流程，每阶段先读对应 reference：

1. 主正面图 + 用 Nano Banana 3 拆成 47 个像素对齐的 RGBA 图层（眼睛 7 层、嘴 5 层、头发和服装分层），脚本去底、去毛边，生成带归一化枢轴和 zIndex 的 `rig.json`。
2. 零 SDK 的 WebGL2 绑定：4×4 三次贝塞尔 FFD 变形、硬件 Stencil 遮罩、Body → Neck → Head 正向运动学、透眉 / 透眼等动画惯例，以及 10 条 Physics3 耦合摆链（头发、呆毛、耳朵、裙摆等）。
3. 本地 MediaPipe ARKit 52 面部追踪，摄像头画面不出本机。
4. 桌面 + 手机的 Studio 界面。
5. Playwright 等自动视觉 QA。
6. 自包含静态包，部署到 Cloudflare Workers Static Assets。

有在线演示（桌面和手机）。

## Recipe / links
- Repo: https://github.com/Misakago/langcore-live2d-studio
- 技能：`.agents/skills/nb3-live2d-studio/SKILL.md`
- 本地运行 / 构建：
  ```bash
  npm run dev
  npm run build          # 自包含静态包，无外部 CDN
  npx wrangler deploy    # Cloudflare Workers Static Assets
  ```
- 把技能目录复制到 agent 的 skills 目录（如 `~/.claude/skills/`）即可加载。拆层依赖 Nano Banana 3 出干净的透明图层，换别的图像模型效果可能不同。

## Why it made the cut
当天新发布，流程分成 6 个阶段，每阶段有参考文件和踩坑修复，附带在线演示和示例角色。317★、MIT，技能可直接加载。介绍帖本身互动不多，收录依据是仓库的完整配方。
