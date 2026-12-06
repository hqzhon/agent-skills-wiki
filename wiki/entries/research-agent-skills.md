# Research Agent Skills（文献到同行评审的科研技能包）

**Tags:** science, research, citations, writing, skill-pack
**Source:** [@CommunismHaruh1](https://x.com/CommunismHaruh1/status/2129452004653285604) · 2026-12-06 13:44（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills) 238★ / 24 forks。README 标 MIT（GitHub 未识别 SPDX），最近推送 2026-12-03。

## When to use
要用 Claude Code、Codex、Cursor、Gemini CLI 等做文献综述、假设、实验设计、数据分析、论文写作、引用核验或同行评审时用。适合从研究问题走到可投稿草稿，而不是只写一段说明文字。输出仍须领域专家审阅，不是发表或临床结论。

## What it does
Kalaris Labs 的开源科研技能包，README 计 280+ / 徽章 283 个技能，覆盖文献、假设、实验设计，以及 AI/ML、生物、化学、医学、物理中的分析，再加上写作、引用检查和审稿。带校验、技能安全和基准工作流，以及交互目录。介绍帖点名的单项包括 `citation-verification`、`systematic-review-prisma`、`scanpy`、`rdkit`、`astropy`、`pydicom`、`scientific-writing`。与已收的 [scientific-agent-skills](scientific-agent-skills.md)（K-Dense-AI，偏科学计算工具流）不是同一仓库：这条更完整地覆盖「科研共同作者」从文献到审稿的流程。

## Recipe / links
- Repo: https://github.com/KalarisLabs/research-agent-skills（README 标 MIT，238★）
- 交互目录：https://skills.kalarislabs.com
- 安装：
  ```bash
  npx skills add KalarisLabs/research-agent-skills
  npx skills add KalarisLabs/research-agent-skills --skill citation-verification --agent codex
  npx skills add KalarisLabs/research-agent-skills --list
  ```
  也可用 `uvx research-agent-skills install citation-verification`。
- 示例请求：「Verify every reference in refs.bib using the citation-verification skill.」

## Why it made the cut
体量大、安装命令清楚，有目录、CI 和可单独安装的引用核验等技能，仓库信号明显。与已有科学计算包互补；第三方技能仍应先读 SKILL.md 并尽量固定 commit。
