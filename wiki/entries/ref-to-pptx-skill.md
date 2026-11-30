# Ref-to-PPTX（按视觉参考做可编辑 PPTX）

**Tags:** slides, typography, pptx, design, skill
**Source:** [@AIchanyi](https://x.com/AIchanyi/status/2127062529377452190) · 2026-11-29 23:30（Asia/Shanghai）
**Engagement:** 介绍帖热度低（0 赞）；仓库 [forguse/ref-to-pptx-skill](https://github.com/forguse/ref-to-pptx-skill) 现 328★，MIT。按可加载技能收录。

## When to use
已经有一份希望借鉴的 PDF / PPTX / 截图，也有本次要讲的大纲、论文或讲稿，希望 agent 先抽出版式和字级，做成 HTML 预览，核对后再导出可编辑的 PowerPoint。不是「套一个固定模板把字填进去」。

## What it does
先向对话上传参考稿和内容材料。技能拆出视觉规格、逐页大纲和 SVG 来源，再按实际内容排页（六页报告就保持六页，每页随内容调整），先给 HTML 预览，确认后交付 PPTX。命令行流程需要 Python 3.12+、Node.js 20+ 和 Playwright，并按说明安装选定字体。

## Recipe / links
- 仓库 / SKILL.md：https://github.com/forguse/ref-to-pptx-skill
- 安装：下载 [main ZIP](https://codeload.github.com/forguse/ref-to-pptx-skill/zip/refs/heads/main)，解压后将目录命名为 `ref-to-pptx`，把整个目录放到 Codex 的 `~/.agents/skills/` 或项目 `.agents/skills/`。不要只拷 SKILL.md。
- 示例说法：「用 $ref-to-pptx 把我上传的大纲做成 6 页汇报。版式和字级参考我上传的参考稿，每页按实际内容调整。先给我 HTML 预览，核对后交付可编辑的 PPTX。」

## Why it made the cut
「必须先有参考稿」写得很清楚，流程从拆规格到可编辑 PPTX 可验证，MIT，仓库有配套脚本和运行说明。
