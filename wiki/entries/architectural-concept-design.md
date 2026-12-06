# Architectural Concept Design（建筑概念方案：校验后再出图）

**Tags:** architecture, cad, floor-plan, 3d, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129503739614785641) · 2026-12-06 17:10（Asia/Shanghai）
**Engagement:** 介绍帖 4 赞 / 1 转帖 / 4 收藏；仓库 [Mhrnqaruni/ai-agent-skill-architectural-concept-design](https://github.com/Mhrnqaruni/ai-agent-skill-architectural-concept-design) 107★ / 24 forks，MIT，v1.0.1。仓最近推送停在 2026-11-08。与已收的 [floorplan](floorplan.md)（从代码库画交互地图）和 [cad-modeling-fusion-skill](cad-modeling-fusion-skill.md)（Fusion / FreeCAD / OpenSCAD 零件）不是同一类工作。

## When to use
要把场地尺寸、房间清单或建筑任务书，做成经过规则检查的概念方案（平面/立面/剖面、带家具的 3D 模型、精确面积表）时用。面向住宅、度假屋、平房、公寓等小型建筑。不做结构计算、施工图或大型非居住建筑。

## What it does
Agent 负责设计思考（任务书、决策问题、规格和布局），把场地、楼层、墙体、开口、房间、楼梯和家具写成一份 `design.json`。自带引擎再做几何与规则检查（流线、门扇开启、采光、楼梯、面积和退界等），通过后从同一模型生成 DXF / PDF / PNG 图纸、单文件 HTML 的可交互 3D 模型和面积表，避免图纸、模型和面积对不上。引擎需 Python 3.10+（`ezdxf`、PyMuPDF、Pillow；用 `uv run` 会自动安装）；出渲染还需要 Chrome / Edge / Chromium。仓内有家庭住宅示例和 CI。

## Recipe / links
- Repo: https://github.com/Mhrnqaruni/ai-agent-skill-architectural-concept-design（MIT，107★）
- 技能路径：`skills/architectural-concept-design/SKILL.md`
- 任意 agent：`npx skills add Mhrnqaruni/ai-agent-skill-architectural-concept-design`
- Claude Code：`/plugin marketplace add Mhrnqaruni/ai-agent-skill-architectural-concept-design` → `/plugin install architectural-concept-design@architectural-concept-design`
- 引擎：`uv run scripts/concept.py ...` 或先 `pip install -r scripts/requirements.txt`

## Why it made the cut
场景清楚，有可加载 SKILL.md、确定性校验引擎、图纸/3D/面积同源输出和示例项目。仓约一个月未推送，产出仍须建筑师复核，不能当施工文件。
