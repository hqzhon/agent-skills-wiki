# lowpoly-photo-collage（用真实照片碎块做低多边形物件和旋转 GIF）

**Tags:** 3d, threejs, design, gif, skill
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128814216928706654) · 2026-12-04 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖 3 赞，不是作者第一方发帖；仓库 [run58669-maker/lowpoly-photo-collage](https://github.com/run58669-maker/lowpoly-photo-collage) 现 32★，The Unlicense（脚本与模板公有领域；贴图需自行遵守来源许可）。

## When to use
想做 PS1 / 低多边形风格的小物件、吉祥物或角色，贴图来自真实照片小裁块，并输出静图、无缝旋转 GIF 或手机壁纸时用。全部在本地用 three.js 单页和无头 Chrome 截帧，外加 Python 处理图片。

## What it does
根目录 `SKILL.md` 规定先概括轮廓再加面、三角形预算，以及用 `python -I` 跑 `scripts/`。依赖 Python 3 + Pillow，以及 Chrome / Chromium（找不到时设 `CHROME_PATH`）。页面从 cdnjs 加载 three.js，渲染时需要一次网络。仓库不附带源照片；示例 GIF 的致谢在 `examples/CREDITS.md`，下载的贴图版权需自行记录（可用 `scripts/lic.py`）。

## Recipe / links
- 仓库：https://github.com/run58669-maker/lowpoly-photo-collage（32★，Unlicense）
- 技能：https://github.com/run58669-maker/lowpoly-photo-collage/blob/main/SKILL.md
- 安装：把 `lowpoly-photo-collage` 目录复制到 `~/.claude/skills/`（或项目 `.claude/skills/`）；其他 agent 把该目录放到能读到 `SKILL.md` 的技能路径。
- 不下载素材的冒烟测试：`python -I scripts/cap.py --html assets/template.html --out out --mode gif --frames 48`

## Why it made the cut
有完整配方、本地脚本和许可说明，使用场景清楚。本窗不是第一方发帖，按仓库内容收录。
