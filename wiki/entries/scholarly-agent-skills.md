# Scholarly Agent Skills（把工程质控搬到论文检索与写作）

**Tags:** academic, research, writing, skill-pack
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129102399705129329) · 2026-12-05 14:35（Asia/Shanghai）
**Engagement:** 第三方介绍 10 赞 / 2 转 / 10 收藏；仓库 [hideshi/scholarly-agent-skills](https://github.com/hideshi/scholarly-agent-skills) 现 8★，MIT。2026-08 建仓，仓最近推送停在 2026-10-21。

## When to use
要在 Cursor、Claude Code、Codex 等环境里，给文献检索、研究计划和论文写作加上可重复的质控门禁时用：主张必须对上证据、引用要对得上正文、来源要分级，并在长会话之间交接未核实的说法。英、日各有一套相同技能。文稿、引文和投稿的最终责任仍在作者。

它不是「自动发论文」按钮，也不能替代已收录的 [SciWrite](sciwrite.md)、[Paper Deconstruction](paper-deconstruction.md)、[Rebuttal-Skills](rebuttal-skills.md) 或 [Zotero MCP](zotero-mcp.md)；侧重点是把 DDD / TDD / 规格缺口分析等工程纪律搬到学术写作。

## What it does
`skills/en/` 与 `skills/ja/` 各有 24 个 `SKILL.md`，包括研究计划工作坊、开放文献检索（OpenAlex / arXiv / Crossref / Semantic Scholar）、文献缺口分析、主张-证据门禁、来源批评、引用可追溯审计、PDF 入库、投稿前分诊、会议/仓储建议、会话交接等。安装可用 git submodule 或把技能符号链接进论文仓库（脚本用 Python 3 标准库）。

## Recipe / links
- Repo: https://github.com/hideshi/scholarly-agent-skills（8★，MIT）
- 英语说明：https://github.com/hideshi/scholarly-agent-skills/blob/main/README.en.md
- 技能目录：https://github.com/hideshi/scholarly-agent-skills/tree/main/skills/en
- 安装示例：
  ```bash
  git clone https://github.com/hideshi/scholarly-agent-skills.git
  python3 scholarly-agent-skills/scripts/link_shared_skills.py /path/to/your-paper-repo --lang en
  ```
  或在论文仓库里把该仓加为 submodule 后运行 `scripts/setup_submodule.py --lang en`。

## Why it made the cut
有完整双语技能包、免责声明和可核对的安装脚本，使用场景清楚。介绍帖互动尚可，但社区信号仍薄，且仓库自 2026-10-21 后再无推送；产出需要作者本人核证引用和主张。
