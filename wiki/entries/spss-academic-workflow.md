# SPSS Academic Workflow（中文实证：分析到 LaTeX/PDF）

**Tags:** academic, spss, statistics, latex, chinese, skill
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2127978389336441242) · 2026-12-02 12:09（Asia/Shanghai）
**Engagement:** 第三方介绍 14 赞 / 3 转 / 7 回复 / 7 收藏；安装说明在[跟帖](https://x.com/CommunismHaruh1/status/2127978413009113253) · [EXIST-D/spss-academic-workflow](https://github.com/EXIST-D/spss-academic-workflow) · MIT · 33★

## When to use
在 Windows 上已安装 IBM SPSS Statistics，要用 Codex（或配好 MCP 的其他 agent）做中文实证：从数据整理、统计分析到论文表格、结果段落和 LaTeX/PDF 的时候。

## What it does
面向 Codex 的技能 `spss-academic-workflow`：建可复现项目目录，设计变量和模型，经 [SPSS-MCP](https://github.com/Exekiel179/SPSS-MCP) 把分析需求转成 SPSS syntax 并在本机 SPSS 引擎上执行，再导出表格、中文结果说明和可编译的 LaTeX。覆盖描述统计、相关、t/ANOVA、信度、因子/主成分、回归、Logistic、稳健性/异质性/中介调节等常见实证路径。作者声明在 Codex + Windows + 本机 SPSS 上测过。

## Recipe / links
- Repo: https://github.com/EXIST-D/spss-academic-workflow （MIT，33★；2026-04 建仓，同日之后未见新推送）
- 推荐安装（Windows / Codex）：`npx skills add EXIST-D/spss-academic-workflow --skill spss-academic-workflow --agent codex --yes --copy`
- 依赖：Windows 10/11、Python 3.10+、本机 IBM SPSS（SPSS-MCP 文档写支持 20–31）、已安装的 `spss-mcp`，并在 Codex 的 config.toml 里配置 STDIO MCP（见仓库 README）
- 入口：[skills/spss-academic-workflow/](https://github.com/EXIST-D/spss-academic-workflow/tree/main/skills/spss-academic-workflow)
- 注意：本仓库不打包 SPSS 或 SPSS-MCP；统计结论仍需人工核对口径和模型设定

## Why it made the cut
有可安装 SKILL.md、明确的本机 SPSS 依赖和从分析到中文论文产出的步骤，不是让模型编造统计结果。需商业 SPSS 许可，且主要面向 Windows + Codex。可与已收录的 [Auto-Empirical Research Skills](auto-empirical-research-skills.md) 互补：那边是更广的社科技能库，这条是绑本机 SPSS 的实证写作流水线。仓自 2026-04 后再无推送，装前核对 SPSS-MCP 与本机 SPSS 版本。
