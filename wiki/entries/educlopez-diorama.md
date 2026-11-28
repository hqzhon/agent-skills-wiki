# Diorama（educlopez：一个离线 HTML 里的等距动画插画）

**Tags:** illustration, isometric, animation, svg, threejs, pixel-art, skill-pack
**Source:** [@dextune](https://x.com/dextune/status/2126707694241517595) · 2026-11-29 00:00（Asia/Shanghai）
**Engagement:** 本窗介绍帖 75 赞 / 9 转发 / 1 引用 / 83 书签；仓库 [educlopez/diorama](https://github.com/educlopez/diorama) 现 41★ / 2 forks，MIT，2026-10-16 建仓，最近推送 2026-11-19。站点 [dioramas.dev](https://dioramas.dev)。与已收录的 [diorama](diorama.md)（sloemo01/diorama，可旋转 Three.js 模型盒）不是同一仓库。

## When to use
要描述一个地方，并得到**一份可离线打开的自包含 HTML 插画**时用：落地页主视觉、文档/博客小图、空状态或 404 小场景。同一仓库里有四套互不混用的技能，按目标选一个即可：

- `diorama`：无依赖 SVG 等距小世界，六种可调主题（toy / soft / mono / line / print / night），可进 React
- `diorama-worlds`：更细的 Three.js 微缩叙事，关节人物与四种现场饰面
- `diorama-pixel`：不用 Three.js / WebGL 的抖动像素微缩
- `diorama-dither`：在 Pixel 内核上做更硬的抖动院子小景

不要用它做可绕视的立体模型盒——那是 [diorama](diorama.md)（sloemo01）。等距单线插画见 [hairline](hairline.md)；弹出式剪纸场景见 [papercraft](papercraft.md)。

## What it does
Agent 按所选技能的配方搭场景、写出离线 HTML，再用无头浏览器做外观检查（需 Node.js 20+，以及 Chrome / Chromium 或 Playwright 浏览器）。对象按自己的节奏动，可响应悬停和点击，离屏或隐藏时暂停；系统若开启减少动态，会停在静帧。Worlds 首次构建前要在技能目录跑一次 `npm ci --ignore-scripts`。不需要 API key。Worlds 生成页会打包 three.js（MIT，见第三方声明）。

## Recipe / links
- Repo: https://github.com/educlopez/diorama（41★，MIT）
- 安装（列出全部技能并挑选；也可加 `--skill` 只装一个）：
  ```bash
  npx skills add educlopez/diorama
  npx skills add educlopez/diorama --skill diorama -g
  npx skills add educlopez/diorama --skill diorama-worlds -g
  npx skills add educlopez/diorama --skill diorama-pixel -g
  npx skills add educlopez/diorama --skill diorama-dither -g
  ```
  可加 `-a claude-code` 或 `-a codex`；去掉 `-g` 则装到当前项目。
- 技能正文：`skills/diorama/SKILL.md`、`skills/diorama-worlds/SKILL.md`、`skills/diorama-pixel/SKILL.md`、`skills/diorama-dither/SKILL.md`

## Why it made the cut
四套可加载技能、场景清楚、安装命令明确，本窗介绍帖互动也不低。与已有的 sloemo01/diorama 同名不同仓，条目里写清了分工。
