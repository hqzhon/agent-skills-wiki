# blender-anything（手机拍一段真实场景视频 → 在 Blender 里按真实尺寸重建，相机路径与光照对齐原片）

**Tags:** 3d, blender, reconstruction, camera-solve, digital-twin, video, skill
**Source:** [@RootAITools](https://x.com/RootAITools/status/2133362186906964213) · 2026-12-17 08:42（Asia/Shanghai）
**Engagement:** 推荐帖互动低。仓库 [TiElixir/blender-anything](https://github.com/TiElixir/blender-anything)，314★，MIT，`skills/blender-anything/SKILL.md`。

## When to use
手里有某个房间、店铺、街道、立面或单个物体的手机视频（或一组有重叠的照片），想在 Blender 里得到按真实尺寸、可编辑的 3D 场景、平面图或数字孪生时；或者已有 Blender 场景的比例、相机匹配、光照和参考视频对不上，需要修正时。

## What it does
- 原则是「先测量，再建模」：先解算相机位置，再据此推墙、地面、屋顶和物体
- 产出：逐帧解算的相机、以米为单位的真实尺寸（用地砖、砖块或一个已知门高定标）、拟合手机曝光与镜头眩光后的匹配光照、沿手机路径运动的场景相机
- 证据清单：每个物体标注为实测 / 估计 / 猜测，有误差时给出厘米数
- 技能 + 普通 Python 脚本，脚本在本机运行；agent 会看到它查看的帧，隐私受模型提供方条款约束
- 依赖 Blender 5、ffmpeg、Python 3.10+

## Recipe / links
- 仓库：https://github.com/TiElixir/blender-anything
- 安装为 Claude Code 插件或复制 `skills/blender-anything` 到 agent 的技能目录（以仓库 README 为准）

## Why it made the cut
满足 ①②③④：SKILL.md 写清适用场景与「先测量」流程，输出带测量 / 猜测标注，仓库 MIT、314★，可验证。
