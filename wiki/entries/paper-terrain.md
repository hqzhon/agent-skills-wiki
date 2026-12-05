# Paper Terrain（用公开 USGS 数据做历史地图 3D 地形和纪录片）

**Tags:** maps, 3d, usgs, video, creative-coding, skill
**Source:** [@alexanderchen](https://x.com/alexanderchen/status/2129070614455501184) · 2026-12-05 12:29（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 16 赞 / 8 收藏（线索帖另有仓库与技能链接）；仓库 [alexanderchen/paper-terrain](https://github.com/alexanderchen/paper-terrain) 现 1★，MIT。2026-12-02 建仓，当天仍有推送。在线演示：https://alexanderchen.github.io/paper-terrain/

## When to use
要把一座城镇、街区或地质景观做成可静态托管的 3D「纸质地形 + 历史地图」浏览页，或导出多画幅 1440p 纪录片 MP4（可配 48 kHz 音轨）时用。数据走公开的 USGS 高程和历史地形图，**零 API key、也不需要 `npm` / `pip` 安装第三方包**。本机需要 Node 18+、Chrome/Chromium、ffmpeg、python3（标准库）和 curl。

不要把它当成通用 GIS 分析或商业地图 SDK 的替代品。

## What it does
自包含技能在 [`skills/paper-terrain/`](https://github.com/alexanderchen/paper-terrain/tree/main/skills/paper-terrain)，含 [`SKILL.md`](https://github.com/alexanderchen/paper-terrain/blob/main/skills/paper-terrain/SKILL.md)。agent 按公开 USGS 3DEP 高程和历史地图为新地点生成资源，写入 `docs/places/<slug>/`，并可启动本地 Explorer / Export 工作室，或用脚本批量导出与浏览器 Export 一致的 MP4。仓库已带 28 个地点的演示，高程用统一的物理夸张公式，不按城市手调。

## Recipe / links
- Repo: https://github.com/alexanderchen/paper-terrain（1★，MIT）
- 演示：https://alexanderchen.github.io/paper-terrain/
- 技能：https://github.com/alexanderchen/paper-terrain/blob/main/skills/paper-terrain/SKILL.md
- 本地预览：
  ```bash
  git clone https://github.com/alexanderchen/paper-terrain.git
  cd paper-terrain
  node skills/paper-terrain/scripts/studio.mjs --places-dir docs/places --default westport-ma --port 4173
  ```
- 安装技能（仓库文档示例）：
  ```bash
  cp -R skills/paper-terrain ~/.gemini/config/skills/paper-terrain
  ```
  也可把同一目录拷进 Claude Code / Codex 的 skills 路径。

## Why it made the cut
第一方发布：完整 `SKILL.md`、可运行演示和公开数据管线都在仓库里，使用场景清楚（新地点生成 + 纪录片导出）。星标还少，按可验证配方和介绍帖互动收录。
