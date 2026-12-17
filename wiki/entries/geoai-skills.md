# GeoAI Skills（18 个地理空间分析技能，数据撑不起结论时会停下）

**Tags:** gis, geospatial, hydrology, terrain, remote-sensing, earth-engine, postgis, research, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132445499521397129) · 2026-12-14 20:00（Asia/Shanghai）；[安装回复](https://x.com/IntimacyLabX/status/2132445500217696391)
**Engagement:** 介绍帖 12 赞 / 5 收藏。仓库 [muend/geoai-skills](https://github.com/muend/geoai-skills) 72★，MIT。

## When to use
让 Codex / Claude Code 做 GIS、水文、遥感、空间统计等分析，并需要方法前提、检查和证据都交代清楚时用。介绍帖重点讲其中的 terrain-hydrology（地形与水文分析）。

## What it does
- 18 个技能，包括 terrain-hydrology、google-earth-engine、postgis-spatial-sql、remote-sensing-analysis、point-cloud-lidar、spatial-statistics、cartography-geoviz、change-detection 等。
- 不替代 GDAL、PostGIS、Earth Engine、QGIS 等工具，而是规定前提条件、必做检查、要报告的证据，以及何时数据不足以支持结论。
- terrain-hydrology：DEM 预处理、坡度 / 坡向 / 曲率、流向与汇流累积、河网提取、流域划分、地形湿度指数和空间质量校验，依赖 WhiteboxTools、PySheds、GDAL、GRASS GIS。

## Recipe / links
- 技能路径：`skills/<name>/SKILL.md`，如 [skills/terrain-hydrology/SKILL.md](https://github.com/muend/geoai-skills/tree/main/skills/terrain-hydrology)
- 安装回复给出让 agent 自动检测环境、安装技能与依赖并跑一次真实水文任务的步骤。

## Why it made the cut
成套 SKILL.md、使用场景清楚（科研 GIS），强调可复现和方法正确性，MIT。
