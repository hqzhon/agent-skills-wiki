# Three.js Cinematic Skill（给一张参考图 → 像电影镜头拍出来的实时 three.js 场景 / 预告片）

**Tags:** threejs, webgl, cinematic, 3d, trailer, lookdev, post-processing, glsl, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2130902818471207310) · 2026-12-10 13:49（Asia/Shanghai）
**Engagement:** 介绍帖互动低；仓库 [michaelheina/threejs-cinematic-skill-for-agents](https://github.com/michaelheina/threejs-cinematic-skill-for-agents) 233★ / 28 forks，MIT。

## When to use
有一张参考图（截帧、概念画、照片、AI 图）或一段描述，想让编码 agent 在 three.js 里做成「像电影镜头拍的」实时场景或按音乐剪的短预告片：风景 + 主体建筑 / 载具、黄金时刻氛围、体积云与丁达尔光。目标是不像游戏引擎渲染的画面。

## What it does
- 技能 = `skills/threejs-cinematic-scenes/SKILL.md`（流程、规则、默认值）+ `references/`（后期链、天空云雾大气、地形植被、主体材质、载具与生命、预告片与声音、测试、AI 参考图循环、离线渲染、bug 目录）。
- 流程：读参考（镜头、太阳、大气、色板、尺度）给出 look brief → 第一天就搭好完整电影后期链 → 以主镜头为基准搭世界 → 每加一层就渲 check 帧，与参考并排比对再修。
- 示例：12 个镜头的实时预告片《Last Autumn on Earth》，约 4,500 行 three.js r187 + GLSL；浏览器实时播放 64 秒，另有离线 4K、每帧 8 次子采样、真运动模糊的 1080p 成片。技能里的数值都在这次制作中调过。

## Recipe / links
- Repo: https://github.com/michaelheina/threejs-cinematic-skill-for-agents
- 在线演示：https://www.michaelheina.com/lab/last-autumn-on-earth/
- 安装（README，Claude Code）：
  ```bash
  git clone https://github.com/michaelheina/threejs-cinematic-skill-for-agents
  cp -r threejs-cinematic-skill-for-agents/skills/threejs-cinematic-scenes ~/.claude/skills/
  ```
- 提问时先说清：画幅、静帧 / 运镜 / 预告片、时长、是否配乐、要跑在什么硬件上。

## Why it made the cut
把「电影感」拆成可执行的后期链、参考图循环和逐帧校验，示例源码完整可拆用；233★、MIT。与 [Cinematic Skill](cinematic-skill.md)（Python/Skia 旁白电影）不是同一项目。门槛：GLSL 出错常表现为黑屏，需要逐帧截图定位；实时播放最好有像样的 GPU。
