# Icon Design（产品 SVG 图标：匹配现有图标体系、补画、审查与交付）

**Tags:** icons, svg, design, ui, design-system, review, claude-code-plugin, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2131576875474645433) · 2026-12-12 10:28（Asia/Shanghai）
**Engagement:** 介绍帖 3 赞 / 1 收藏；另有 @TianciZhutc 介绍帖。仓库 [Jaksenc/icon-design](https://github.com/Jaksenc/icon-design) 749★，MIT。2026-12-09 发布 v0.2.0。

## When to use
编码 agent 要给项目补一个与现有图标（如 Lucide）风格一致的自定义图标、修正工具栏图标错位、审查不一致的 SVG、挑选更合适的图标，或把截图 / logo 描成 SVG 时用。也适合从零建立一套图标家族的规则。

## What it does
- 先看宿主的图标包、`<Icon>` 包装、素材和 token：标准概念优先复用宿主图标；有设计导出或仓库素材时用权威来源；缺口才按宿主几何、描边和包装补画。
- 按任务只读一份主参考：选符号、参考匹配、界面集成、体系规则、设计原则、矢量构造、光学审查、审查循环、交付。
- SVG 工作后运行 `icon_tool.py audit` 查结构缺陷；视觉检查要求在实际尺寸、浅色和深色背景下逐个对照文字查看。

## Recipe / links
- Repo: https://github.com/Jaksenc/icon-design
- 技能文件：[`skills/icon-design/SKILL.md`](https://github.com/Jaksenc/icon-design/blob/main/skills/icon-design/SKILL.md)
  ```bash
  npx skills add Jaksenc/icon-design -g
  # Claude Code 插件
  /plugin install icon-design --marketplace Jaksenc/icon-design
  ```

## Why it made the cut
场景具体，SKILL.md 有决策顺序、参考路由和审查步骤，安装方式在 README 可核对，749★、MIT。与已收录的 generate-icons、Kubai Icons 互补。
