# Paper Deconstruction（从目标刊会范文拆出可复用的写作方法）

**Tags:** academic-writing, papers, zotero, corpus-linguistics, skill
**Source:** [@OLDPANN](https://x.com/OLDPANN/status/2126989224683733001) · 2026-11-29 18:38（Asia/Shanghai）
**Engagement:** 本窗介绍帖 5 赞 / 1 转发 / 1 书签。仓库 [LunarXuan/paper-deconstruction](https://github.com/LunarXuan/paper-deconstruction) 现 31★，MIT；2026-11-27 开源，带 38 个测试和 OSDI 端到端演示。

## When to use
要给某个会议/期刊投稿，手里有范文或本地 Zotero 库，卡在「知道范文写得好，却拆不出它为什么好、也迁不到自己的实验材料上」。它不做泛泛的 PDF 摘要，也不当通用代写模板。普通全文翻译或审稿任务不是它的主场。和已收的 [best-paper-writing-skill](best-paper-writing-skill.md)（按获奖论文笔法起草）互补：这边先逆向拆范文、沉淀素材库，再可选编译成你自己的写作 Skill。

## What it does
技能目录是 `skills/paper-deconstruction`。流程是：选范文（或从本地只读 Zotero 取论文）→ 取得全文与原始版面 → 四层拆解（结构、逻辑、语言、细节）→ 入库可检索素材 → 按当前写作任务检索，并可汇总成专属写作指南、再编译为独立 Skill。语言层可选做语料库量化（Biber 67 维、句法模板、Hyland 元话语等）。仓库强调区分原文观察 / 分析推断 / 复用建议；演示里 StageReplay 的数字是虚构教学数据。

可选依赖：`spacy`、`pybiber`、`polars<2`、`pymupdf`（完整 67 维量化与 PDF 直读）。Python 3.10+。

## Recipe / links
- Repo: https://github.com/LunarXuan/paper-deconstruction（31★，MIT）
- 技能正文：[skills/paper-deconstruction/SKILL.md](https://github.com/LunarXuan/paper-deconstruction/blob/main/skills/paper-deconstruction/SKILL.md)
- 演示：`examples/osdi-abstract-demo/`（TensorFlow / Ray / TVM 三篇 OSDI 范文 → 生成写作 Skill → 为虚构系统写摘要）
- 安装：Codex 可用 `$skill-installer` 安装 `skills/paper-deconstruction`；或手动复制（保留 `SKILL.md`、`references/`、`scripts/`、`agents/` 相对路径）：
  ```bash
  git clone https://github.com/LunarXuan/paper-deconstruction.git
  mkdir -p ~/.claude/skills
  cp -R paper-deconstruction/skills/paper-deconstruction ~/.claude/skills/paper-deconstruction
  ```
  Codex 对应目录是 `~/.codex/skills/`（若设置了 `CODEX_HOME`，放入 `$CODEX_HOME/skills/`）。

## Why it made the cut
场景具体，拆解分层和学术诚信边界写得清楚，有可复现演示和测试，MIT，可只读本地 Zotero。仓很新、星不多，介绍帖互动一般，质量要看它在你自己的目标刊会范文上是否站得住。
