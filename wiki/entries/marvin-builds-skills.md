# Marvin Builds Skills: render-flicker-check（渲染视频闪烁与边缘爬行量化质检）

**Tags:** video, rendering, blender, godot, unity, unreal, qa, ffmpeg, python, mit, skill
**Source:** [@atimisMoon](https://x.com/atimisMoon/status/2135769991261888674) · 2026-12-24 00:10（Asia/Shanghai）
**Engagement:** ❤️0。仓库 [MoonAndEye/marvin-builds-skills](https://github.com/MoonAndEye/marvin-builds-skills)（MIT）。

## When to use
使用 Blender、Godot Movie Maker、Unity Recorder、Unreal Movie Render Queue 等引擎渲染视频或帧序列后，发现画面存在细微闪烁（temporal aliasing / shimmering / crawling edges），需要用客观指标定位问题帧段、比较抗锯齿/阴影/灯光/动态模糊调参前后的改善效果，并产出放大对比视频时使用。

## What it does
- **像素级闪烁量化**：统计相邻三帧亮度发生「升-降-升」或「降-升-降」（每步变化超过 12/255）的闪烁像素，区分真实闪烁与普通物体边缘移动。
- **定位最差区域与帧段**：自动找出闪烁最集中的局部窗口与帧区间。
- **前后修复对比成片**：对比同一镜头的两次渲染结果，输出局部放大的并排对比视频，让肉眼在小屏上也能清晰验收修复是否生效。
- **轻量依赖**：仅需 Python 3（`numpy` + `Pillow`）与 `ffmpeg`，无需 OpenCV 或 GPU。

## Recipe / links
- Repo: https://github.com/MoonAndEye/marvin-builds-skills
- SKILL.md: https://raw.githubusercontent.com/MoonAndEye/marvin-builds-skills/main/skills/render-flicker-check/SKILL.md
- 配套影片（YouTube）：https://www.youtube.com/watch?v=P7Yfy4Ebh-8

## Why it made the cut
非常少见的「计算机图形/渲染管线可量化验收」Skill，把主观的“看起来不闪了”变成了数字、坐标与局部放大对比视频，依赖极轻且脚本扎实。
