# Live2D From Image（角色插画 → 绑定好的 Live2D Cubism 5 模型）

**Tags:** live2d, vtuber, cubism, rigging, character-art, psd, skill
**Source:** [@ShippedDesk](https://x.com/ShippedDesk/status/2132310841206989144) · 2026-12-14 11:04（Asia/Shanghai）
**Engagement:** 仓库 [shino369/live2d-from-image](https://github.com/shino369/live2d-from-image) 86★，MIT。2026-12-13 建仓。上一轮列为观察项（当时 44★）。

## When to use
要把一张角色插画、拆好的多部件 PNG 或分层 PSD 做成可驱动的 Live2D 虚拟形象（VTuber / VTube Studio）时用。也可用于修眨眼、口型、头饰视差等问题，或渲染展示视频。

## What it does
- 本地 See-through 部件分解（或使用 Nano Banana 3 部件），做图层对齐与原生像素回投，再用 PSD2Live 无头 MCP 绑定。
- 导出 Cubism 5 模型（`.moc3`）、VTube Studio 文件夹、WebGL 预览、GIF，可选 60fps 展示视频。
- 支持多轮评审打磨自动绑定结果（分层口型、闭口、吐舌、眼睑、身体跟随、表情过渡残影等）。

## Recipe / links
- Repo: https://github.com/shino369/live2d-from-image
- 技能文件：[`SKILL.md`](https://github.com/shino369/live2d-from-image/blob/main/SKILL.md)
- 安装：`pnpm dlx skills add shino369/live2d-from-image`
- 在线演示：https://shino369.github.io/live2d-from-image/

## Why it made the cut
从拆层到绑定、导出的流水线具体，有在线演示和示例，MIT；发布 v1.0 后星数从 44 涨到 86，从观察转为收录。与已收录的 langcore-live2d-studio 不是同一仓。
