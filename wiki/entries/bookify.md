# Bookify（把课件做成可校验的排版级 PDF 书）

**Tags:** typography, typst, pdf, education, textbooks, skill
**Source:** [@TrisNwyn](https://x.com/TrisNwyn/status/2126708103869567154) · 2026-11-29 00:01（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 1 赞 / 1 回复；仓库 [trisnwyn/Bookify](https://github.com/trisnwyn/Bookify) 现 2★，MIT，2026-11-11 建仓，本窗仍有推送。社区信号弱，按可验证材料收录。

## When to use
要把讲义 PDF、幻灯片或研究笔记交给编码 agent，做成**排版像样、可离线编译的 PDF 书或练习作业本**，而不是把 Markdown 丢进 HTML-to-PDF 套壳时用。支持 Claude Code、Codex、OpenCode、Cursor、Antigravity，需要 Python 3.12–3.13、Poppler，以及仓库提供的离线 Typst 引擎。两种写作模式：`source-faithful`（严格忠于原文、不外加材料）和 `teachable`（可写例题、定义、练习和术语表）。中日文需另装 CJK 字体。不要用它做互动网页课或剪纸片——那是 [Papermorph](papermorph.md)；知识包编译见 [bookleme](bookleme.md)。

## What it does
约 92 KB 的可加载技能加上约 2 MB 的离线 Typst CLI（钉死 Typst 0.15.1，字体 Spectral / STIX Two Math 随发行提供）。Agent 先排版，再渲联系表（纯 Python Pillow）做目视检查，并通过 **18 项自动校验**（离线确定性、缺字、标题节奏、题注居中、可读性、出处）后才交出 PDF/A-2b。练习页按规则留出书写、涂改和加行的空间。可选 Tesseract 只用于摄入扫描件，构建和校验不依赖 OCR。

## Recipe / links
- Repo: https://github.com/trisnwyn/Bookify（2★，MIT）
- 安装技能：
  ```bash
  npx skills add trisnwyn/Bookify
  ```
  再装离线引擎（不要从 PyPI 装，也不必为了日常使用克隆整仓）：
  ```bash
  # Linux / macOS
  curl -fsSL https://raw.githubusercontent.com/trisnwyn/Bookify/main/install.sh | sh
  bookify toolchain doctor --json
  ```
  Windows 用 README 里的 `install.ps1`。可选 `bookify fonts install cjk`。安装脚本会从 GitHub Releases 拉预编译 wheel。
- 技能正文：[SKILL.md](https://github.com/trisnwyn/Bookify/blob/main/skills/bookify/SKILL.md)
- 调用：`/bookify` 默认是 source-faithful；仓库 README 写了各平台的提示词和 doctor 检查。

## Why it made the cut
不是「把 PDF 再导出一遍」，而是带写作模式、钉死工具链和 18 项校验门的完整配方。2★、介绍帖几乎无互动，条目里写清了依赖和与 Papermorph / bookleme 的分工。
