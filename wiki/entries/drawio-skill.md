# drawio-skill（自然语言和源码做成可编辑架构图）

**Tags:** diagrams, drawio, architecture, iac, cli, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129614750543991272) · 2026-12-07 00:31（Asia/Shanghai）
**Engagement:** 本窗为安装提示帖，互动很少；仓库 [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) 11,152★ / 766 forks，MIT。2026-03-03 建仓，2026-12-05 仍在推送（技能元数据写 v3.5.0）。文档站：[agents365-ai.github.io/drawio-skill](https://agents365-ai.github.io/drawio-skill/)。与已收录的 Mermaid 转换类技能不同：默认产物是可编辑的 `.drawio`。

## When to use
要把自然语言、代码、Terraform / Kubernetes / docker-compose、SQL、OpenAPI / AsyncAPI / Protobuf / GraphQL，或白板照片，做成**可继续改**的 draw.io 架构图、UML/ERD/时序图、C4、BPMN 或泳道图时用。只要 diagrams-as-code（Mermaid / PlantUML）就够用时，不必上这个。核心 IR、同步、查询和测试只需 Python 3；要出官方渲染或 Mermaid→`.drawio` 时，需 draw.io Desktop CLI **30 或以上**。Graphviz 可选。

## What it does
可加载技能 `skills/drawio-skill`，入口是 `diagramctl.py`：规划布局并写 XML，导出后自检 PNG，自动修重叠、文字截断和叠线；也能从源码或线上快照增量同步且尽量保留手工布局，按同一模型投影多种视图，并在 CI 里做架构契约测试和视觉 diff。还能查询依赖、模拟故障传播，以及导出交互 HTML、PPTX、Mermaid 等。不要把仓库根目录整仓丢进技能目录，技能入口必须是 `skills/drawio-skill/SKILL.md`。

## Recipe / links
- Repo: https://github.com/Agents365-ai/drawio-skill（MIT，11,152★）
- 文档：https://agents365-ai.github.io/drawio-skill/
- 安装技能：`npx skills add Agents365-ai/drawio-skill -g`
- 技能路径：`skills/drawio-skill/SKILL.md`
- draw.io CLI（≥30）：macOS `brew install --cask drawio`；Windows / Linux 见 [jgraph/drawio-desktop](https://github.com/jgraph/drawio-desktop/releases)。用 `drawio --version` 检查。

## Why it made the cut
有完整 SKILL.md、CLI、测试和文档站，使用场景清楚，仓库信号很强（1 万星以上），且目录里此前没有 draw.io 架构图技能。本窗介绍帖本身几乎无互动，按仓库质量收录。
