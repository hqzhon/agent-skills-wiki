# GEEMu（Google Earth Engine / geemap 遥感工作流技能）

**Tags:** science, remote-sensing, google-earth-engine, geemap, gis, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129965437828071489) · 2026-12-07 23:45（Asia/Shanghai）
**Engagement:** 源帖 57 赞 / 42 收藏 / 6 转发；仓库 [sadassimov/geemu-skill](https://github.com/sadassimov/geemu-skill) 63★，MIT。

## When to use
要让 Codex / Claude Code 回答或编写 Google Earth Engine（GEE）Python / geemap 代码时用：Sentinel-2 植被监测、Landsat 地表水、野火损毁与恢复、随机森林回归、大规模 GeoTIFF 导出等。

## What it does
- 第一步永远是确认 Earth Engine Cloud Project ID 并用 `scripts/check_local_environment.py --project <ID>` 验证 `ee` / `geemap` 导入与凭据；失败时先查代理（`HTTP_PROXY` / `HTTPS_PROXY`），再查凭据。
- 内置本地向量知识库 `gee_vector_db/`、社区数据集索引 `awesome-gee-community-datasets/`，以及环境、代理、研究设计等工作流关卡参考文档。
- 记录空间分辨率、波段变换和预处理决策。

## Recipe / links
- Repo: https://github.com/sadassimov/geemu-skill（MIT，另有第三方声明）
- Codex：`git clone https://github.com/sadassimov/geemu-skill.git ~/.codex/skills/GEEMu`
- Claude Code：`git clone https://github.com/sadassimov/geemu-skill.git ~/.claude/skills/GEEMu`
- 必须安装完整文件夹（含知识库）。

## Why it made the cut
环境校验前置、知识库随包，遥感场景清楚；源帖互动较好，仓库 63★ MIT。与已收的地理 / 遥感写作包（sci-writing-geors）互补。
