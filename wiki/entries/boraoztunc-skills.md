# boraoztunc/skills（文案、SEO 与设计技能包）

**Tags:** copywriting, seo, design, frontend, skill-pack
**Source:** [@borakaizen](https://x.com/borakaizen/status/2128764554666528891) · 2026-12-04 16:13（Asia/Shanghai）
**Engagement:** 作者本窗更新帖（copywriting 技能 v1.1.0）0 赞；仓库 [boraoztunc/skills](https://github.com/boraoztunc/skills) 现 509★。README 声明 MIT（根目录未见单独 LICENSE 文件；技能 frontmatter 亦标注 MIT）。

## When to use
要让 Claude Code 等 agent 按可加载技能写或改营销文案、做 SEO、审前端与应用商店截图时用。作者本窗补充了 copywriting 原则：一次只说一件事、用准确的词、不要向已经选定产品的用户再推销、不要用文案去修补设计问题等。

## What it does
一组自包含 `SKILL.md`，可用斜杠命令调用。README 列出的类别包括：Ogilvy 文案原则（`/ogilvy`）、通用文案与编辑、Stop Slop；前端设计、Web Interface Guidelines、Vercel React 实践、App Store 截图，以及 SEO 等其他技能。安装方式是复制单个技能目录，或克隆后按需做符号链接。

## Recipe / links
- 仓库：https://github.com/boraoztunc/skills（509★，MIT）
- 安装单个技能（示例）：
  ```bash
  mkdir -p ~/.claude/skills/ogilvy
  curl -o ~/.claude/skills/ogilvy/SKILL.md \
    https://raw.githubusercontent.com/boraoztunc/skills/main/ogilvy/SKILL.md
  ```
  需要附属参考文件时，克隆仓库再 `ln -s` 到 skills 目录。部分技能可能有额外文件，不要只下 `SKILL.md` 就以为装全了。

## Why it made the cut
高星技能包，README 与单个技能都有明确「何时用」和步骤，作者本窗仍在更新。介绍帖无互动，按仓库信号收录。
