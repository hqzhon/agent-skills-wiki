# MCK PPT Design Skill（麦肯锡咨询风、70 种版式与代码校验的原生 PPTX 设计 Skill）

**Tags:** ppt, slides, pptx, consulting, mckinsey, business, cjk, apache-2.0, skill
**Source:** [@zhouluobo](https://x.com/zhouluobo/status/2136463222412914834) · 2026-12-25 22:05（Asia/Shanghai）
**Engagement:** 原帖 ❤️17 · 🔁2 · 🔖15；仓库 [likaku/Mck-ppt-design-skill](https://github.com/likaku/Mck-ppt-design-skill)（382★，Apache-2.0）。

## When to use
撰写商业汇报、战略复盘、咨询提案或投资人演示稿，需要严密金字塔结构、麦肯锡式信息密度、中文字体不乱码且交付后可二次编辑的原生 `.pptx` 时使用。

## What it does
- **70 种咨询级版式系统**：内置覆盖商业分析、矩阵对比、时间轴、数据洞察等场景的 70 种咨询风版式，拒绝花哨模板味。
- **代码驱动生成与自动质检**：用 Python 脚本生成原生可编辑 PowerPoint 元素，并通过代码检查排版边界与一致性。
- **原生 CJK 东亚字体支持**：自动为文本 run 写入东亚字体（默认楷体/可配），避免中文 PPT 在跨设备打开时回退成方块乱码。

## Recipe / links
- Repo: https://github.com/likaku/Mck-ppt-design-skill
- Install:
  ```bash
  pip install "git+https://github.com/likaku/Mck-ppt-design-skill.git"
  ```
  或克隆仓库按 README 接入 Agent Skills 目录。

## Why it made the cut
382★ Apache-2.0 开源，精准切中「商业咨询汇报 + 原生可编辑 + 中文防乱码 + 代码质检」细分刚需。
