# shader-anime（纯 GLSL 片元着色器实时绘制二次元动画短片 Skill）

**Tags:** glsl, shaders, webgl, anime, animation, video, ffmpeg, html, mit, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135978783618510969) · 2026-12-24 14:00（Asia/Shanghai）
**Engagement:** ❤️1 🔖0。仓库 [ChetasLua/shader-anime](https://github.com/ChetasLua/shader-anime)（MIT）。

## When to use
想把静态角色立绘（自有原画或 AI 生图）变成纯代码驱动的动画短片、AMV 或可交互网页影片，且希望最终既导出 MP4 又生成一个不依赖任何外部图片/视频文件的单页 HTML 时使用。

## What it does
- **多边形追踪 + SDF 片元着色器渲染**：一次性将关键帧原画追踪成多边形坐标存入数据纹理，再由 GLSL 片元着色器以有向距离场（SDF）实时填充并切分角色部位。
- **逆向变形器与物理跟随**：内置行走、出拳、眨眼、说话口型、头发/衣摆物理跟随与动态投影的 GLSL 动作配方（`references/motion-recipes.md`）。
- **端到端制片与盲审流程**：按「创意简报 → 分镜规划 → 原画追踪 → 单镜绑定试看 → 并行铺开其余镜头（每镜配一次盲审与一次修复）→ 剪辑配乐导出 MP4 与单文件 HTML」推进，并附带首部 37 镜 114 秒成片总结的避坑清单（`references/dos-and-donts.md`）。

## Recipe / links
- Repo: https://github.com/ChetasLua/shader-anime
- Example film (37 shots, 114s, 30fps): https://github.com/ChetasLua/noroi-iwai-shader-remake
- Install: `git clone https://github.com/ChetasLua/shader-anime ~/.claude/skills/shader-anime`（需 Python 3 + opencv/numpy/scipy/pillow、Node 22+、Chrome、ffmpeg）

## Why it made the cut
极具创意且工程落地的「纯代码动画引擎 + 制片工作流」Skill：包含完整脚本管线、首部百秒成片验证案例、盲审质检机制与详尽避坑参考文档。
