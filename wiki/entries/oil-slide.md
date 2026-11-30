# Oil Slide（先出整套设计稿，再做成可改字的幻灯片）

**Tags:** slides, pptx, typography, xiaohongshu, design, skill
**Source:** [@techhunterf](https://x.com/techhunterf/status/2127387737997164633) · 2026-11-30 21:02（Asia/Shanghai）
**Engagement:** 本窗介绍帖 0 赞；仓库 [oil-oil/oil-slide](https://github.com/oil-oil/oil-slide) 现 149★ / 13 forks，MIT。2026-11-27 建仓，本窗仍在推送（v0.10.0）。与已收录的 [oil-ui](oil-ui.md) 是同一作者系列。

## When to use
要做 16:9 演示文稿或 3:4 小红书图文，而且希望先看整套视觉方向、确认后再变成能改字的网页幻灯片，需要时再导出原生 `.pptx` 时用。和已收录的 [Ref-to-PPTX](ref-to-pptx-skill.md)（先上传视觉参考）、[PPT Agent Skill](ppt-agent-skill.md)（一句话出 HTML/PPTX）、[jinba-consulting-pptx-skill](jinba-consulting-pptx-skill.md)（咨询规约 + 机械检查，非商用许可）流程不同：这边强调「先画设计稿，你点头再还原文字」。

## What it does
可加载技能，设计整套稿（演示文稿或竖版图文）并在你确认方向后，把每一页重建成可编辑 HTML，再用本地脚本导出 PPTX。官方安装：

```bash
npx skills add oil-oil/oil-slide
```

也适用于 Claude Code、Codex、Cursor、Antigravity、OpenCode，以及 DeepSeek Harness 的附带插件。本地导出需要 Python 3.10+、Pillow、python-pptx，以及 Playwright + Chromium；逐页核对应另装 LibreOffice 或 Keynote + `pdftoppm`。仓库另有托管网页版 [slide.oiloil.org](https://slide.oiloil.org/)，新账号送积分，不是使用本技能的前提。

## Recipe / links
- Repo: https://github.com/oil-oil/oil-slide（149★，MIT）
- 安装：`npx skills add oil-oil/oil-slide`
- 本地导出依赖（需要出网页核对或 PPTX 时）：

```bash
pip install python-pptx pillow playwright
playwright install chromium
```

## Why it made the cut
三天内到 149★，有标准 `npx skills add` 安装、设计稿先行的清楚步骤，和 oil-ui 是同一套品味下的幻灯片技能。本窗介绍帖没有热度，但仓库本身信号足够。网页版是可选项，条目按本地 MIT 技能收录。
