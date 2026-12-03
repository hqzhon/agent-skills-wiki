# Geoscience Skills（地球科学：地震、测井、三维建模）

**Tags:** science, geoscience, geology, geophysics, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2128402629810352586) · 2026-12-03
**Engagement:** 介绍帖 12 赞 / 9 收藏；仓库 [SteadfastAsArt/geoscience-skills](https://github.com/SteadfastAsArt/geoscience-skills) 现 95★ / 12 forks，MIT；2026-11-02 之后未见推送。

## When to use
要用 Codex、Claude Code 等编码 agent 做地球科学研究时用：读 SEG-Y / 地震波形、解析 LAS/DLIS 测井并算孔隙度与含水饱和度、建带断层褶皱的三维地质模型、做电法/重力/磁法反演、克里金与变差函数、水文与地貌、NetCDF 气候/海洋数据、地球化学分类图，以及出版级科学可视化。不要把它当成野外或工程决策的替代。和已收录的 [Science Skills](science-skills.md)、[Scientific-Agent-Skills](scientific-agent-skills.md) 不是同一包。

## What it does
48 个可加载技能：39 个领域技能、8 个工作流，加 1 个发现/路由技能。同一套 `SKILL.md` 可在多种编码 agent 里用；平台命令、hooks 和 subagent 是可选的。仓库提供兼容性说明和验证结果。

## Recipe / links
- Repo: https://github.com/SteadfastAsArt/geoscience-skills（95★，MIT）
- 安装（先列出再按需勾选）：`npx skills add SteadfastAsArt/geoscience-skills --full-depth --list`
- 交互安装：`npx skills add SteadfastAsArt/geoscience-skills --full-depth`
- 不要默认一次全装。部分工作流依赖本机科学计算库（如 ObsPy）和数据文件。

## Why it made the cut
有明确使用场景、可安装的 48 个 `SKILL.md` 和 MIT 许可，介绍帖和仓库都能核对。95★ 不算高，仓最近推送停在 2026-11-02；本窗为专业技能包漏收。输出需人工审阅，不是勘探或工程结论。
