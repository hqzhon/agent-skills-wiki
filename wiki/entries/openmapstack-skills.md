# OpenMapStack Skills（开放 GIS 栈上的可复现地理空间分析：选数据源 → 空间 SQL → 交互地图）

**Tags:** gis, geospatial, spatial-sql, duckdb, postgis, qgis, maplibre, reproducible, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132792812479422799) · 2026-12-15 19:00（Asia/Shanghai）
**Engagement:** 安装提示帖 2 赞、2 转。仓库 [jaakla/openmapstack-skills](https://github.com/jaakla/openmapstack-skills) 84★，MIT。

## When to use
让 agent 做多阶段 GIS 分析时用：要从权威数据源出发、在矢量 / 栅格 / 点云上做空间分析、路网或制图，并交付一个能复跑、能检查的项目，而不是一次性脚本。

## What it does
- 四个技能：`open-map-stack`（总控：同时选数据源、计算、存储和交付方式）、`geospatial-data-discovery`、`spatial-sql`、`reproducible-gis-project`；有专用技能时总控会让位。
- 产出一个工作流项目：`project.yaml` 定义数据源与假设，`pipeline.py` 做确定性处理，`dashboard.html` 交付交互地图（可选 QGIS 或 Observable 视图）。
- 固定数据源版本、显式写 CRS 选择与假设，支持局部覆盖、机器可读的校验和来源追溯。
- 开放优先、云原生：STAC 发现，GeoParquet / COG / PMTiles 存储，DuckDB / PostGIS 计算，QGIS / MapLibre / Martin 展示；规模或可靠性需要时才用托管服务。
- 明确不用于随手查地点、普通出行路线或非空间编码。
- 附 NYC、Tartu 示例和样例画廊。

## Recipe / links
- 安装：`npx skills@1.5.26 add jaakla/openmapstack-skills --skill open-map-stack -g`
- Skill：[skills/open-map-stack/SKILL.md](https://github.com/jaakla/openmapstack-skills/blob/main/skills/open-map-stack/SKILL.md)
- 主页与示例：[jaakla.github.io/openmapstack-skills](https://jaakla.github.io/openmapstack-skills/)

## Why it made the cut
多个 SKILL.md、安装命令、可运行示例和清晰的「何时不用」边界，流程强调可复现与来源追溯；84★。与已收的 GeoAI Skills 方向相近，这个更偏工程化交付（项目文件 + 管线 + 地图）。
