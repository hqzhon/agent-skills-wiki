# SciVisAgentSkills（ParaView / napari / VMD / TTK 科学可视化）

**Tags:** science, visualization, paraview, napari, vmd, ttk, research, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129958924866711665) · 2026-12-07 23:19（Asia/Shanghai）
**Engagement:** 源帖为安装提示（3 赞 / 1 收藏）；仓库 [KuangshiAi/SciVisAgentSkills](https://github.com/KuangshiAi/SciVisAgentSkills) 41★，MIT。

## When to use
要让 coding agent 做科学可视化时用：ParaView 大规模仿真可视化、napari 显微 / 生物图像、VMD + MDAnalysis + GROMACS 分子动力学、TTK 拓扑数据分析。

## What it does
四个自包含技能包，每个嵌入工具专属知识：环境搭建、无头渲染、API 模式和错误处理。可用于在 [SciVisAgentBench](https://scivisagentbench.github.io/) 上对比有 / 无技能增强的 agent。
- `paraview-viz`（带 API 参考、示例、MCP 工具说明）
- `napari-viz`
- `vmd-mdanalysis-viz`
- `ttk-viz`

## Recipe / links
- Repo: https://github.com/KuangshiAi/SciVisAgentSkills（MIT；paraview-viz 另有第三方声明）
- 环境：conda（Python 3.10）装 paraview、napari、vmd-python、topologytoolkit 等。
- Claude Code：把各技能目录链接 / 复制到 `~/.claude/skills/`；Codex 同理放进其技能目录。

## Why it made the cut
四个标准 SKILL.md + 明确工具边界 + MIT；科研可视化场景清楚。
