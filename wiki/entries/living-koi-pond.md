# Living Koi Pond（零图片资产的纯 WebGPU/WGSL 交互锦鲤池网页背景 Claude Skill）

**Tags:** webgpu, wgsl, graphics, shader, creative-coding, frontend, claude-code, skill
**Source:** [@artmpa3b](https://x.com/artmpa3b/status/2135145486655111239) · 2026-12-22 06:48（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [artmpa3b/living-koi-pond](https://github.com/artmpa3b/living-koi-pond)（MIT，2026-12-21 建库）。

## When to use
想给落地页、个人主页或交互作品集加上实时可点击的 WebGPU 流体/锦鲤动态背景，且不依赖任何外部图片或视频素材时加载。

## What it does
- **纯 GPU 程序化渲染（WebGPU + WGSL）**：绘制实时水面波谱、折射、水底焦散、水深渐变、日光斑与睡莲/荷花，零图片/视频加载开销。
- **自主游动与点击交互**：内置 8 种锦鲤品种，默认三条锦鲤（红白、山吹黄金、昭和）具备平滑路径规划、避让交错与柔阴影；点击水面扩散涟漪并将鱼群吸引过来。
- **Claude Skill + 可运行模板**：把着色器结构与页面集成约定封装为 Claude Skill 与独立模板，方便 Agent 直接定制配色、品种与布局。

## Recipe / links
- Repo: https://github.com/artmpa3b/living-koi-pond（MIT）

## Why it made the cut
提供完整可运行的 WebGPU/WGSL 模板与 Claude Skill，无外部素材依赖，视觉与交互质量高，适合前端创意背景复用。
