# Academic Writing Skills（证据锁定的学术写作与审稿技能，英 / 繁中 / 简中）

**Tags:** academic-writing, peer-review, papers, docx, track-changes, latex, citation, chinese, skill-pack
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2132102184833847425) · 2026-12-13 21:15（Asia/Shanghai）
**Engagement:** 介绍帖 10 赞 / 2 收藏；另有两条安装请求帖。仓库 [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) 666★，MIT。插件 v2.1.0，2026-12-06 发布。

## When to use
要让 agent 起草、修改、校对学术论文，或做同行评审，同时不希望它编造结果、引用，或把已调好的 Word 排版弄乱时用。适合按句段、章节或整篇投稿包分级处理，也适合需要保留修订痕迹的 .docx 修改。

## What it does
- 总原则：保留作者的证据、原意和已锁定的决定，论点不超出证据；不编造结果、机制、引用、元数据或分析。
- 按请求范围路由：单句 / 单段走零配置轻量模式；核心章节走限定范围模式；整篇或返修包走托管项目模式并做四轮检查（`scripts/manuscript_check.py` 等）。
- 写作入口 `skills/academic-writing-skills/` 与默认只审不改的 `skills/paper-review/` 分开；提供英文、繁中、简中入口。
- 子代理交接用 `scripts/build_context_envelope.py` 生成上下文，回收文本前用校验脚本核对数字。

## Recipe / links
- Repo: https://github.com/WenyuChiou/academic-writing-skills
- Claude Code：
  ```bash
  claude plugin marketplace add WenyuChiou/ai-research-skills
  claude plugin install academic-writing-skills@ai-research-skills --scope user
  ```
- Antigravity / OpenClaw / Cursor / Muse Code：克隆到 `~/.agents/skills/academic-writing-skills`，再运行 `python scripts/install_flat_host_shims.py --dest ~/.agents/skills --include-locales`。手动安装时，审稿入口需要同语言的写作入口。

## Why it made the cut
SKILL.md 有清晰的范围路由和证据约束，仓库有脚本、测试和多语言入口，MIT。与已收录的 SciWrite、best-paper-writing-skill 互补。介绍帖互动低，按配方和可验证材料收录。
