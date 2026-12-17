# App Store Screenshots（生成 App Store / Google Play 截图编辑器：真机框 + 一键按商店尺寸导出）

**Tags:** app-store, google-play, screenshots, aso, marketing, nextjs, mobile, design, skill
**Source:** [@jolsondc](https://x.com/jolsondc/status/2132085237937328282) · 2026-12-13 20:08（Asia/Shanghai）
**Engagement:** 介绍帖 5 赞 / 8 收藏；仓库 [ParthJadhav/app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots) 8,270★，MIT。2026-03 建仓，2026-12-13 仍有推送。

## When to use
要为 iOS、visionOS、macOS 或 Android 应用做商店营销截图时用：需要真机框、跨屏排版、多语言和浅色 / 深色版本，并按 Apple / Google 要求的各种分辨率导出 PNG。技能会搭一个基于 Next.js + ShadCN 的截图编辑器，把截图当广告页来设计，而不是单纯展示 UI。

## What it does
- 编辑器支持实时预览、拖拽排序、逐屏改文字和切换布局，设备框、标题和图层元素可以跨相邻屏幕摆放，导出时按屏裁切。
- 覆盖 iPhone、iPad、iPhone Duo、Apple Vision Pro、Apple TV、Apple Watch、CarPlay、Mac，以及 Android 手机和平板；另有 App Store 创意素材尺寸。
- 状态自动保存到项目根目录的 `app-store-screenshots.json`；一键批量导出各设备所需分辨率（`html-to-image`）。
- 附 `copy-ideas.md`（标题文案公式）和 `style-prompts.md`。

## Recipe / links
- Repo: https://github.com/ParthJadhav/app-store-screenshots
- 技能文件：[`skills/app-store-screenshots/SKILL.md`](https://github.com/ParthJadhav/app-store-screenshots/blob/main/skills/app-store-screenshots/SKILL.md)
  ```bash
  npx skills add ParthJadhav/app-store-screenshots
  ```

## Why it made the cut
场景清楚（商店截图），SKILL.md 和安装命令可在仓库核对，8,270★、MIT。与已收录的 App Store Connect CLI 技能、app-store-compliance 互补：那两条管提交和合规，这条管截图素材。
