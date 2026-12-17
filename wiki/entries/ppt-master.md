# PPT Master（主题 / PDF / DOCX → 原生可编辑 .pptx 的演示文稿技能）

**Tags:** pptx, powerpoint, slides, presentation, documents, templates, narration, animation, chinese, skill
**Source:** [@hsianghui](https://x.com/hsianghui/status/2131526410623922288) · 2026-12-12 07:07（Asia/Shanghai）
**Engagement:** 介绍帖 11 赞 / 8 收藏；仓库 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) 84,384★，MIT。2025-12 建仓，2026-12-13 仍有推送。技能版本 6.11.0。

## When to use
要把一个主题、PDF、DOCX 或已有素材做成真正可编辑的 PowerPoint（原生形状、图表、幻灯片母版，而不是整页贴图）时用；也用于把图片重建成 PPTX、美化已有 PPTX、制作可复用的品牌 / 风格 / 版式模板、填充原生模板，或给成稿加旁白、动画，导出带旁白的自动播放视频。可在 Claude Code、Codex、Gemini CLI 等能读写文件的 agent 里运行，本地生成。

## What it does
- 入口 `skills/ppt-master/SKILL.md` 只负责全局纪律和路由：先跑 `scripts/attribution_guard.py` 完整性检查，再读 `workflows/routing.md`，只选一条顶层路线。
- 路线包括：生成 PPTX（普通默认 / 显式 Quick）、图片转 PPTX、美化 PPTX、创建模板、编辑原生 PPTX。
- 需要 Python 3.10–3.14；README 推荐克隆仓库后 `pip install -r requirements.txt`。

## Recipe / links
- Repo: https://github.com/hugohe3/ppt-master
- 技能文件：[`skills/ppt-master/SKILL.md`](https://github.com/hugohe3/ppt-master/blob/main/skills/ppt-master/SKILL.md)
- 安装（README「Option C — Skill marketplace」）：
  ```bash
  npx skills add hugohe3/ppt-master
  # 或 Claude Code 插件
  /plugin marketplace add hugohe3/ppt-master
  /plugin install ppt-master@ppt-master
  ```
- 推荐方式是 `git clone https://github.com/hugohe3/ppt-master.git` 后安装依赖。

## Why it made the cut
高星、MIT、持续维护的演示文稿技能，SKILL.md 有明确路由和分路线流程，安装方式在 README 可核对。介绍帖互动不高，按配方、场景和可验证仓库收录。README 含赞助商推广链接，与技能本身无关。
