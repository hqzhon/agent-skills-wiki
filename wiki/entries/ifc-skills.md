# IFC Skills（让编码 agent 用 IfcOpenShell 查询、检查并谨慎编辑 IFC 建筑模型）

**Tags:** bim, ifc, architecture, construction, ifcopenshell, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2133364051015295370) · 2026-12-17 08:50（Asia/Shanghai）
**Engagement:** 推荐帖 ♥2。仓库 [nbharathik/ifc-skills](https://github.com/nbharathik/ifc-skills)，11★，MIT，`skills/ifc/SKILL.md`。

## When to use
项目里有 `.ifc` 文件，想让 agent 汇总模型、统计面积、找出缺少某属性的构件、按 IDS 要求检查模型，或在明确要求时修改属性时。

## What it does
- 原则：IFC 文件是数据库不是文档，答案必须来自对真实文件运行 IfcOpenShell，不凭记忆、不直接读 STEP 文本
- 三类任务：查询（只读）、查术语（IFC 类、属性集、bSDD，只读）、编辑（仅在用户明确要求时，改副本并先确认）
- 大模型使用只读一次文件的快速模式；临时脚本放在 `.ifc-skills/`
- 依赖 Python 3.10+ 与 IfcOpenShell 0.8

## Recipe / links
- `python -m pip install "ifcopenshell>=0.8.4,<0.9"`
- Claude Code：`claude plugin marketplace add nbharathik/ifc-skills` 然后 `claude plugin install ifc-skills@ifc-skills`
- 其他 agent：`npx skills add nbharathik/ifc-skills`

## Why it made the cut
满足 ①②③：规则和任务边界具体，场景明确，仓库 MIT 可验证；社区信号较弱。
