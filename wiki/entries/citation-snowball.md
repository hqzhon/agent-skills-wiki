# Citation Snowball（零依赖学术论文正反向引用滚雪球阅读地图 Skill）

**Tags:** research, academic, papers, citation, literature-review, bibtex, python, claude-code, codex, copilot, skill
**Source:** [@Danmo_lab](https://x.com/Danmo_lab/status/2135249051595714785) · 2026-12-22 13:40（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [Andy-LZH/citation-snowball](https://github.com/Andy-LZH/citation-snowball)（55★ / 11 forks，MIT）。

## When to use
刚切入一个陌生科研方向、手头只有 1 篇或几篇种子论文（标题 / DOI / arXiv ID），想快速梳理出「先读哪 5–8 篇、基线与奠基工作是什么、后续有哪些高影响跟进与开源代码」时加载。

## What it does
- **多源学术与代码检索**：基于论文标题、DOI 或 arXiv 编号，自动查询 Semantic Scholar、OpenAlex、arXiv、GitHub 与 Hugging Face。
- **五类分级阅读地图**：将相关论文收敛为精简排序清单而非冗长列表——最值得先读的 5–8 篇、种子论文表格对比的基线与数据集、共引奠基工作、重要后续跟进研究，以及近期值得关注的新模型。
- **可追溯产出与零依赖运行**：每篇附带推荐理由、开源仓库链接与 Star 数，自动输出 Markdown 阅读地图与配套 BibTeX 文件；仅需 Python 3.8+ 标准库，无需安装第三方包。

## Recipe / links
- Repo: https://github.com/Andy-LZH/citation-snowball（55★ / 11 forks，MIT，根目录含 `SKILL.md`，兼容 Claude Code / Codex / GitHub Copilot）

## Why it made the cut
设计克制且工程扎实：Python 3.8+ 纯标准库零依赖、带 CI 验证、根目录 `SKILL.md` 开箱即用，把文献滚雪球调研沉淀为可复现的 Markdown + BibTeX 交付物。
