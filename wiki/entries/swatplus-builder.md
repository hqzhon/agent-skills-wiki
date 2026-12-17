# SWAT+ Builder（一个 USGS 测站 ID → 搭建、运行并率定 SWAT+ 水文模型，附可声明结论记录）

**Tags:** hydrology, swat-plus, watershed, calibration, geospatial, science, mcp, python, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2132656895140024330) · 2026-12-15 10:00（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞 / 2 收藏；同作者另发了让 agent 自动安装配置的提示帖。仓库 [AI-Hydro/swatplus-builder](https://github.com/AI-Hydro/swatplus-builder) 5★，MIT，已发布到 PyPI 并有文档站。

## When to use
做水文、流域或水资源研究，想让 agent 操作真实的 SWAT+ 模拟引擎（不是只生成 Python 代码），从测站 ID 搭出并率定流域模型，并要可审计的证据时用。

## What it does
- 给一个 USGS 测站 ID，全程用 Python 搭建、运行并率定 SWAT+ 模型，不需要桌面 GIS。
- 介绍帖列出：流域建模、降雨径流、地表径流与地下水、参数率定、实测与模拟流量对比、NSE / KGE / PBIAS 评估、参数敏感性筛查与模型诊断。
- README 称会输出机器可读记录，写明这个模型能声明什么、不能声明什么；介绍帖称率定结果要经独立核验才报告为已验证。
- 提供 MCP 扩展，可经 agent 操作。

## Recipe / links
- `pip install swatplus-builder`（GIS 功能用 `swatplus-builder[gis]`，MCP 用 `swatplus-builder[mcp]`）
- `swat setup engine --path /path/to/swatplus_exe` 安装引擎二进制
- [QUICKSTART.md](https://github.com/AI-Hydro/swatplus-builder/blob/main/QUICKSTART.md)：安装、运行，以及通过 agent 操作
- 文档：https://ai-hydro.github.io/swatplus-builder/

## Why it made the cut
场景明确（科研水文建模），有 PyPI 包、文档和证据约束流程；星数还少（5★），仅作参考。
