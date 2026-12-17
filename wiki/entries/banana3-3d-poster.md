# banana3-3d-poster（一张平面图 → 60fps 3D 空间字动态海报）

**Tags:** poster, 3d, motion-graphics, typography, nano-banana, hyperframes, parallax, ecommerce, chinese, skill
**Source:** [@NkaNkOMG](https://x.com/NkaNkOMG/status/2131722857721839707) · 2026-12-12 20:08（Asia/Shanghai）
**Engagement:** 专题介绍帖 10 赞 / 2 收藏；另在 @xiangxiang103 的 Nano Banana 3 盘点帖（287 赞 / 417 收藏）中出现。仓库 [maobao-ai/banana3-3d-poster](https://github.com/maobao-ai/banana3-3d-poster) 180★，MIT。2026-12-11 建仓。

## When to use
手里有一张人像、产品图或电商主图，想做成有景深的 3D 杂志封面、文字在主体后面的海报、奢侈品 / 电商动态广告，或苹果 / Vogue 风格的空间字视频时用。适合商品展示、动态封面和片头。

## What it does
- 用 Nano Banana 3 原生 RGBA 拆层，把原图按深度拆成多层透明板，最多 3 个并发调用，并检查 alpha 通道。
- 按卖点做文案与美术方向：内容、50 款商用字体、贴合轮廓的排版、材质匹配的样式，以及文字在主体前 / 后的层级安排。
- 用 HyperFrames 做 3D 多板渲染，支持横屏、竖屏、满版画布；输出前做图层合成和关键帧 QA。
- 每次运行建立独立的时间戳工作目录，保存提示词和配置。不做 AI 重绘，主体保持原样。

## Recipe / links
- Repo: https://github.com/maobao-ai/banana3-3d-poster
- 技能文件：[`SKILL.md`](https://github.com/maobao-ai/banana3-3d-poster/blob/main/SKILL.md)
- 需要可用的 Nano Banana 3 图像能力与 HyperFrames 渲染环境。

## Why it made the cut
SKILL.md 写清输入、拆层、排版和 QA 流程，仓库有脚本和参考资料，180★、MIT。与已收录的 nano-banana-parallax 同属拆层路线，但输出是 3D 空间字海报。
