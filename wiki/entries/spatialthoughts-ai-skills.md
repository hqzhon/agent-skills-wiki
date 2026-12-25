# SpatialThoughts AI Skills（云原生遥感与 COG 地理空间分析 Claude Code 技能）

**Tags:** geospatial, gis, remote-sensing, python, stac, cog, claude-code, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2134665132701806709) · 2026-12-20 23:00（Asia/Shanghai）
**Engagement:** ❤️3 🔁0 🔖2。仓库 [spatialthoughts/spatialthoughts-ai-skills](https://github.com/spatialthoughts/spatialthoughts-ai-skills)（由 [SpatialThoughts](https://spatialthoughts.com) 发布）。

## When to use
在 Python 中编写或调试遥感与云原生地理空间分析代码（STAC 检索、Sentinel-2 预处理、NDVI 与光谱指数计算、区域统计、监督分类或输出 Cloud-Optimized GeoTIFF）时，在会话开始先加载，避免 Agent 写出过时或不符合云原生规范的 GIS 代码。

## What it does
- 内置 `cloud-native-remote-sensing` 技能：覆盖 STAC 搜索、`odc-stac` / XArray / Dask 数据加载、Sentinel-2 预处理、光谱指数、区域统计与监督分类
- 内置 `create-cog` 技能：指导将栅格数据转换为标准 Cloud-Optimized GeoTIFF（COG）并校验坐标系、分辨率与合规性
- 适合配合 GeoPandas、GDAL、Rioxarray、pystac-client、DuckDB 与 scikit-learn 构建可复现遥感流水线

## Recipe / links
- 仓库：https://github.com/spatialthoughts/spatialthoughts-ai-skills

## Why included
专业 GIS 培训与咨询机构 SpatialThoughts 官方发布的垂类 Claude Code 技能包，明确标注「何时调用」且直击云原生遥感代码最佳实践。
