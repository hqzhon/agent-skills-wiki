# cos顶会skill（把领域文献炼成可验证的科研 Skill）

**Tags:** academic, research, meta-skill, papers, skill
**Source:** [@OLDPANN](https://x.com/OLDPANN/status/2128065965909049363) · 2026-12-02 17:57（Asia/Shanghai）
**Engagement:** 第三方长文介绍 8 赞 / 1 收藏 · [OrrrGE/cos-topconf-skill](https://github.com/OrrrGE/cos-topconf-skill) · MIT · 55★

## When to use
要进入一个新研究方向，需要把多篇顶会/专业资料变成可复用、带引用核查的领域科研与写作 Skill，而不是只要一篇论文摘要的时候。

## What it does
元技能（Domain Research Skill Factory）：接入 Zotero、本地 PDF/文档、BibTeX/CSV、arXiv/URL 或混合来源，经七阶段流水线完成去重分层、逐篇精读建卡、机械原文回查、跨文献综合，再组装目标 `SKILL.md`，并用「洁净室」让一个没有上下文的新 agent 做 idea / 实验方案 / 引言写作验收。最终技能支持领域问答、Idea 查新、实验设计、论文写作、模拟审稿。核心脚本以 Python 标准库为主；PDF 表格建议另装 `pymupdf` 或 `pdftotext`。介绍帖也提醒：公开材料主要是作者工作流说明，尚未见到独立对照评测；安装脚本会删除并替换同名技能目录，已有定制需先备份。

## Recipe / links
- 仓库：https://github.com/OrrrGE/cos-topconf-skill （MIT，55★；2026-12-02 仍有推送）
- 安装：
  ```bash
  git clone https://github.com/OrrrGE/cos-topconf-skill.git
  cd cos-topconf-skill
  python install.py --list
  python install.py all    # Antigravity / Claude Code / Codex / opencode
  ```
- 对话里可直接说「用 cos顶会skill 帮我做一个某某方向的科研与顶会写作 skill」
- 说明：技能目录名为 `cos-topconf-skill`；[README](https://github.com/OrrrGE/cos-topconf-skill/blob/main/README.md) · [English](https://github.com/OrrrGE/cos-topconf-skill/blob/main/README_EN.md)

## Why it made the cut
有可执行流水线、机械校验和多 agent 安装脚本，使用场景清楚，第三方介绍把限制也写明了。55★ 和介绍帖互动都不算高，按内容收录，不当成熟的「发顶会按钮」。
