# papercut-explainer（剪纸风竖屏讲解短片）

**Tags:** video, remotion, shorts, explainer, skill-pack
**Source:** [@dextune](https://x.com/dextune/status/2129463347942969523) · 2026-12-06 14:30（Asia/Shanghai）
**Engagement:** 介绍帖 33 赞 / 5 转帖 / 44 收藏；仓库 [0xS4N4TG/papercut-explainer](https://github.com/0xS4N4TG/papercut-explainer) 282★ / 31 forks，MIT，最近推送 2026-12-05。

## When to use
要用已有的编码 agent，把仓库、产品页或一个想法做成约 20–45 秒、9:16 的剪纸层叠风格竖屏讲解短片时用。只要文案或分镜、暂不渲染也可以。

## What it does
九个 Agent Skill 跑完整条流水线：`papercut-explainer`（路由）以及 setup / strategy / hook / script / storyboard / voice / build / qa；另有只给文件和 shell 工具的 `papercut-scene` 子 agent，方便并行搭场景。配套 Remotion 组件库：剪纸零件、24 个背景、17 种运镜、10 种转场、胶片感图层、79 个音效和 8 条床垫。Agent 先调研、按固定口播骨架写脚本、规划运镜和剪辑，再可选配音并在 Remotion 里搭场景；你审静帧和成片。`npx skills add` 只装技能，不拉库；要渲染需再让 agent 跑 `papercut-setup`，或 `./install.sh`。

## Recipe / links
- Repo: https://github.com/0xS4N4TG/papercut-explainer（MIT，282★）
- 只需技能：`npx skills add 0xS4N4TG/papercut-explainer`，再对 agent 说「set up papercut-explainer」
- 含组件库：`git clone` 后执行 `./install.sh`（Minimal / Standard / Full；Full 本地配音约再占 4–6 GB）
- 需要 Node 20+、npm、ffmpeg、rsync 和 Python 3
- 路由技能：`skills/papercut-explainer/SKILL.md`

## Why it made the cut
九个可加载技能 + 可验证的 Remotion 库和安装脚本，场景（剪纸竖屏讲解）与已收的黑底 MG / 口播成片技能不重复；有示例短片和明确的安装档位。
