# paper-research-skill（学术论文检索 → Zotero → Obsidian Wiki 全流程 Skill）

**Tags:** academic, research, zotero, obsidian, karpathy-wiki, arxiv, pubmed, mcp, mit, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2135948582251610509) · 2026-12-24 12:00（Asia/Shanghai）
**Engagement:** ❤️2 🔖1。仓库 [Geek96/paper-research-skill](https://github.com/Geek96/paper-research-skill)（v1.4.4，MIT）。

## When to use
需要把学术文献调研做成持续沉淀的个人知识库，打通「多库论文检索与下载 → Zotero 文献库去重入库 → Obsidian 结构化 Wiki 精读与跨论文综述」全链路时使用。

## What it does
- **多源文献检索与抓取**：覆盖 arXiv、PubMed、Semantic Scholar、bioRxiv、Google Scholar（模块化拆分 `paper-research` / `paper-fetch` / `paper-zotero` / `paper-wiki`）。
- **Zotero 自动去重导入**：通过 DOI 或 PDF 自动导入 Zotero 并避免重复条目，配合 Paper Search MCP、Zotero MCP、Obsidian MCP 协同工作。
- **Karpathy 风格 Obsidian Wiki 输出**：支持 7 种输出类型（benchmark / method / analysis / framework / survey / technical report / synthesis），自带 MathJax LaTeX 公式与 Dataview frontmatter，累计 10+ 篇论文时自动触发跨论文对比、矛盾分析与开放问题汇总；支持英文、中文及中英混合输出。

## Recipe / links
- Repo: https://github.com/Geek96/paper-research-skill
- Compatible: 核心全部为纯 `.md` 文件，支持 Claude Code、Codex CLI、Gemini CLI、CodeBuddy、Marvis、DeepSeek 等任意可读取 Markdown 技能的 Agent。

## Why it made the cut
把科研文献检索、Zotero 管理与 Obsidian Karpathy 风格 Wiki 真正串成了模块化纯 Markdown 管线，输出类型与跨论文综合触发条件设计得很扎实。
