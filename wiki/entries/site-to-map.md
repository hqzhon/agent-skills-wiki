# Site to Map（个人主页 / 导航站 → 折纸风 3D 地图页）

**Tags:** web, 3d, visualization, navigation, personal-site, paper-craft, skill
**Source:** [@dextune](https://x.com/dextune/status/2132339810886881655) · 2026-12-14 13:00（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞 / 3 收藏；仓库 [dofy/site-to-map](https://github.com/dofy/site-to-map) 9★，MIT。2026-11-11 建仓。

## When to use
想把个人主页、link-in-bio 页、导航站或书签变成一张折纸风 3D 地图时用：分类变成城镇，链接变成地标建筑或可点击的路牌。

## What it does
- agent 读取站点、规划城镇、分配建筑，生成一个独立页面；链接列表在没有 JavaScript 时也能用。
- 只需写一个 `site.json`，其余由 `engine/` 生成（海岸、岛屿、山脉、河流、道路按种子生成，最多九个城镇）。
- 光照和界面颜色随访客当地时间变化；可选纸墨线、蓝图、半调、像素等风格，支持多语言、导览模式和快捷键。

## Recipe / links
- Repo: https://github.com/dofy/site-to-map
- 技能文件：[`skills/site-to-map/SKILL.md`](https://github.com/dofy/site-to-map/blob/main/skills/site-to-map/SKILL.md)，另有 `.claude-plugin`。
- 安装：`npx skills add dofy/site-to-map`，或 Claude Code `/plugin install site-to-map --marketplace dofy/site-to-map`

## Why it made the cut
用途清楚，输入格式和引擎分工明确，有中英文 README，MIT。星数不高，按配方和可验证材料收录。
