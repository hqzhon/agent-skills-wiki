# Image Prompt Reverse（从参考图反推出可直接用的生图提示词）

**Tags:** image-gen, prompt, style-transfer, art, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2127003811814514966) · 2026-11-29 19:36（Asia/Shanghai）
**Engagement:** 本窗介绍帖 0 赞。仓库 [LunarXuan/image-prompt-reverse](https://github.com/LunarXuan/image-prompt-reverse) 现 1,192★，GPL-3.0；2026-09-01 开源，附 17 组对照画廊。

## When to use
手里有一张参考图（照片、插画、渲染或平面设计），想让 agent **写出可交给生图工具的提示词**：整图复现、把画风或构图迁到新主体，或对照一次失败成图定点修词。它不做单独 OCR，也不只是普通看图描述。给的是词语，不保证一次出图就能对上。

## What it does
四种模式：整图复现、画风迁移、构图复用、成图修词。先锁定 3–5 个最影响相似度的视觉锚点，把内容骨架和画风指纹分开处理；默认输出中英两版纯文本提示词，用户指定的主体、保留项、模型和格式优先。看不清的细节不猜写。2026-11-24 更新后不再死卡 450–700 字，并按目标生图工具决定是否单独写负向词。

## Recipe / links
- Repo: https://github.com/LunarXuan/image-prompt-reverse（1,192★，GPL-3.0）
- 技能正文：[SKILL.md](https://github.com/LunarXuan/image-prompt-reverse/blob/main/SKILL.md)
- 画廊：[gallery/README.md](https://github.com/LunarXuan/image-prompt-reverse/blob/main/gallery/README.md)
- 安装（Codex 可用 `$skill-installer`；或直接克隆）：
  ```bash
  git clone https://github.com/LunarXuan/image-prompt-reverse.git ~/.claude/skills/image-prompt-reverse
  ```
  Codex：`~/.codex/skills/image-prompt-reverse`。装后用 `$image-prompt-reverse`，或丢一张图说「反推这张的风格」。
- 许可证是 GPL-3.0（copyleft），再分发时需遵守相应条款。

## Why it made the cut
四种用途和「不猜写、纯文本可复现」的规则写得很清楚，有对照画廊，仓库星数有一定信号。本窗介绍帖没有互动，且许可比常见的 MIT 更严格。
