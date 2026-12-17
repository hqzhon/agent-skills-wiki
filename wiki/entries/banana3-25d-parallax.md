# banana3-25d-parallax（一张平面图 → 原生 RGBA 拆层 → 60fps 2.5D 视差短视频）

**Tags:** parallax, 2.5d, nano-banana, rgba-layers, image-to-video, antigravity, chinese, skill
**Source:** [@JakerJoe1](https://x.com/JakerJoe1/status/2132707528891150810) · 2026-12-15 13:21（Asia/Shanghai）
**Engagement:** 盘点帖 0 赞（「3 个 MIT 开源代码视频 Skill」，另两项 explainer-video、GPT-code-video-skills 已收录）。仓库 [maobao-ai/banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax) 约 1.2k★，MIT。姊妹仓库 banana3-3d-poster 已收录。

## When to use
想把一张静态图（插画、海报、AI 生成图）做成不变形的 3D 视差短视频，又不想用会扭曲画面的生成式视频时用。主要面向 Antigravity 的 Nano Banana 3 图像工具。

## What it does
- 先分析画面景深与坑点（外边框、水印、倒影、雨丝、前景缺口顺序），按结构动态决定 3–6 层，不硬凑层数。
- 分批调用 Nano Banana 3（最多 3 路并发，防限流），直接输出带透明通道的原生 RGBA PNG，并补全被遮挡背景，不用绿幕抠图。
- 每次自动留存 `prompts.md` 与 `prompts.json`。
- 合成 60fps 2.5D 视差镜头；README 附拆层与回叠校验图。

## Recipe / links
- 克隆到技能目录，例如 `git clone https://github.com/maobao-ai/banana3-25d-parallax.git ~/.gemini/config/skills/banana3-25d-parallax`，或 `.agents/skills/banana3-25d-parallax`
- `pip install -r requirements.txt`
- Repo：https://github.com/maobao-ai/banana3-25d-parallax

## Why it made the cut
流程具体（拆层、并发控制、回叠校验、提示词留存），约 1.2k★，MIT。注意它依赖 Antigravity 内置图像工具，不是全平台通用。
