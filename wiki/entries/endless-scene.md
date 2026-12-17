# Endless Scene（在 Spline 里做无尽行进的电影感 3D 场景）

**Tags:** spline, 3d, web, animation, parallax, endless-runner, scenes, skill
**Source:** [@dextune](https://x.com/dextune/status/2131577277829795920) · 2026-12-12 10:30（Asia/Shanghai）
**Engagement:** 介绍帖 31 赞 / 29 收藏；仓库 [josazar/skill-endless-scene](https://github.com/josazar/skill-endless-scene) 64★，MIT。2026-11 建仓，2026-12-11 仍有推送。

## When to use
想做无限循环的公路、小径或轨道，车辆、骑手或角色在画面中不动而世界不断向后流动的 3D 场景，或展示车辆 / 角色运动速度感时用。也用于排查循环接缝跳变、世界或卡片边缘露出、背景滑动、各层同速、场景卡顿等常见问题。成品是可编辑的 Spline 文件，可发布为 3D 网站。

## What it does
- 相机和主角保持不动，世界循环流过；近景、中景、远景以不同速度移动来表现速度感。
- 通过 Spline MCP（`run_code`、`get_scene_mcp`、`edit_html_content` 等）用代码几何、驱动循环的 HTML 文档和贴在卡片上的图像 sprite 搭建。
- 子技能按需读取：road、vehicle 等，各有 `SUBSKILL.md` 和脚本。
- 脚本需要 Node.js 18+，无需额外包。

## Recipe / links
- Repo: https://github.com/josazar/skill-endless-scene
- 技能文件：[`skills/endless-scene/SKILL.md`](https://github.com/josazar/skill-endless-scene/blob/main/skills/endless-scene/SKILL.md)，安装说明见 `INSTALL.md`；仓库带 `.claude-plugin`。
- 需要 Spline MCP。

## Why it made the cut
场景和缺陷清单具体，SKILL.md 与子技能结构可核对，64★、MIT。
