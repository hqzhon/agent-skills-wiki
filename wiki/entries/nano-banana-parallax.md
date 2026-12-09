# nano-banana-parallax（Google Gemini DemoLab：滚动驱动的 4K 多层视差叙事网站）

**Tags:** official, google, gemini, parallax, frontend, web-design, nano-banana, 4k, playwright, skill
**Source:** [@MasoNKai720](https://x.com/MasoNKai720/status/2130616751792783563) · 2026-12-09 18:53（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；同窗 [@NikolaiHri60143](https://x.com/NikolaiHri60143/status/2130605766105243972) 整理了同仓 3 个技能，3 赞 / 1 收藏。仓库 [google-gemini/demolab](https://github.com/google-gemini/demolab) 5,935★，Apache-2.0。

## When to use
要做一个滚动驱动的 4K（3840×2160）多层 2.5D 视差叙事站或产品落地页：先规划每一屏的远 / 中 / 近分层和视线，再用 Nano Banana 3 出透明底图层，最后用 Playwright 查多尺寸截图和文字对比度。需要 `GEMINI_API_KEY` 才能出图。

## What it does
SKILL.md 的五阶段工作流：

1. **先规划整帧**：默认 5–6 个场景（全出血开场封面、至少 3 个中段故事场景、收尾）。开场在滚动进度 `p = 0` 时隐藏顶栏；封面大标题夹在 `z-scene` 背景与前景层之间。每屏目标 3 个深度平面：`z-scene` + `z-mid` + `z-near`。
2. **贴合主题的视觉身份、字体与文案**。
3. **逐层生成并检查 4K 素材**：`scripts/layer_pipeline.mjs` 走官方 `@google/genai`；建议顺序生成，最多 2 路并发。
4. **搭舞台**：固定全屏舞台 + 共享 16:9 容器，约 6–10% overscan，避免视差露出空边。
5. **多视口验证 + 像素对比度 QA**：支持 `?p=`、`?screenshot=1`；`check-contrast` 按 WCAG 2.1 检查，正文 / 小字 ≥ 4.5:1，大标题 ≥ 3.0:1，失败则非零退出。

另有「Things to Avoid」：避免单层章节、假的 CSS 渐变视差、开场堆满导航。

## Recipe / links
- SKILL.md：https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md
- 安装：`npx skills add google-gemini/demolab --skill nano-banana-parallax`
- 依赖：`cd {skill_dir}/scripts && npm install && npx playwright install chromium`，并配置 `GEMINI_API_KEY`
- 同仓已收录：[gemini-frontend-design](gemini-frontend-design.md)、[Gemini Deep Research](gemini-deep-research.md)。本条只收新放出的视差技能。
- 仓库 README 声明：This is not an officially supported Google product.

## Why it made the cut
Gemini 团队 DemoLab 里独立的 SKILL.md，五阶段从分镜规划到对比度验收都写清，安装命令明确。仓库 5,935★、Apache-2.0。与同仓已收录的 deep-research、frontend-design 不是同一个技能。
