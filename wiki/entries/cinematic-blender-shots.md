# cinematic-blender-shots（Cinematic City：纯代码在 Blender 里搭电影感城市镜头的 Claude Code 技能）

**Tags:** blender, 3d, cinematic, procedural, rendering, skill
**Source:** [@fan1769311](https://x.com/fan1769311/status/2133220678166020495) · 2026-12-16 23:20（Asia/Shanghai）
**Engagement:** 安装帖 ♥5。仓库 [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender)，47★，MIT，`skill/cinematic-blender-shots/SKILL.md`。

## When to use
想让 Claude Code 在 Blender 里用代码程序化搭建电影感场景（城市、山村、港口等），出静帧或短镜头，而不下载模型素材时。

## What it does
- 源自一段 10 秒曼哈顿 8K 航拍镜头：约 750 万三角面、1,311 个行人、150 辆车，全部由代码生成，没有下载模型或贴图包
- 技能打包了方法、测量工具、49 种材质、35 种屋顶道具、渲染脚本和 15 章制作指南（含踩坑记录）
- 仓库附另外两个示例镜头（雪夜山村、清晨雾港）及其代码

## Recipe / links
- 克隆仓库后按技能目录安装 `skill/cinematic-blender-shots`
- 示例请求：「Use the cinematic-blender-shots skill. No reference, one still frame first. A snowy mountain village at dusk, seen from a drone above the rooftops, smoke from the chimneys.」
- 构建源码：`git clone https://github.com/Prithvi-Web/cinematic-city-blender && cd cinematic-city-blender/source`，`python3 -m pip install numpy scipy OpenImageIO`

## Why it made the cut
满足 ①②③：技能内容、示例和源码齐全，场景明确，仓库可验证。
