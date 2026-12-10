# Blender Procedural Animation Skill（全程 Python 驱动 Blender 的 3D 短片制作技能组，10 个技能）

**Tags:** blender, 3d, animation, film, directing, rigging, lookdev, quality-review, hermes, skill-pack
**Source:** [@ainotesus](https://x.com/ainotesus/status/2130769314961646036) · 2026-12-10 04:59（Asia/Shanghai）；作者更新帖 [@CarbonneRe86754](https://x.com/CarbonneRe86754/status/2130706763309523036)
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) 141★，MIT（技能和示例代码 MIT；随附角色和影片素材另有权利），最近推送 2026-12-10 00:48（Asia/Shanghai）。

## When to use
要让 agent 在 Blender 里用 Python（后台模式，不开 GUI、不手工打关键帧）执导、建模、绑定、动画、审片并交付一支 3D 短片、静帧或场景时，例如角色短片或写实产品广告。README 强烈建议用有视觉能力的模型，因为整个循环依赖 agent 看自己的渲染。

## What it does
`skills/` 下 10 个可加载技能，按分工拆开：

- **procedural-blender-animation**（主控）：五问接单、brief、视觉质量契约、agent 工作流与审批关卡、特效、物理落定、委派契约、快速迭代。
- **three-d-modeling**：按参考建模，比例、轮廓、相似度、场景和道具。
- **three-d-rigging**：程序化搭建并验证绑定和控制。
- **three-d-body-animation**：身体表演，黄金姿势、重量、时机、跟随、行走。
- **three-d-hands-contacts**：手、抓握和接触审查。
- **three-d-staging** / **three-d-mise-en-scene**：故事节拍、分镜、机位、剪辑、变速和 animatic。
- **three-d-lookdev**：材质、灯光和渲染风格，从风格化到写实。
- **three-d-quality-review**：独立的、基于证据的审查和逐元素判定。
- **three-d-finishing**：剪辑、字幕、调色、混音、编码交付。

技能本身与项目无关，主控附带 `scripts/validate_suite.py` 检查是否混入项目名或个人路径。仓库展示两支成片：15 秒角色短片 Octet 和 17.5 秒写实汉堡广告 Maison Braise（全部 Cycles 渲染，没有生成式图像 / 视频环节）。

## Recipe / links
- Repo: https://github.com/remi-kailli/blender-procedural-animation-skill
- 安装（README）：先装 Blender（以 5.3 测试）、Python 3、FFmpeg，可选 Rhubarb Lip Sync；然后
  ```bash
  cp -r skills/* ~/.claude/skills/     # Claude Code
  cp -r skills/* ~/.hermes/skills/creative/   # Hermes Agent
  ```
  技能里写的是 Hermes 工具名，Claude Code / Codex 的对应关系见 `docs/COMPATIBILITY.md`。

## Why it made the cut
10 个技能分工清楚，主控技能写了何时用 / 不用于什么，有质量关卡和两支可看的成片。141★、MIT，可验证。介绍帖无互动，收录依据是仓库。与已收录的 Blender Agent Skills、Unrender 互补：这条的重点是「导演 + 分工 + 审片」的短片生产流程。
