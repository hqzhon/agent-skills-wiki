# Manim Skill（用 ManimCE 做讲解动画）

**Tags:** video, manim, animation, education, python, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129546544961704387) · 2026-12-06 20:00（Asia/Shanghai）
**Engagement:** 本窗为中英安装提示帖，互动很少；仓库 [awesome-skills/manim-skill](https://github.com/awesome-skills/manim-skill) 29★ / 5 forks，MIT。2025-12-26 建仓，技能写 v2.2.0，最近推送停在 2026-10-30。同窗另有[英文安装帖](https://x.com/IntimacyLabX/status/2129546735726825532)。

## When to use
要用编码 agent 做数学、算法或技术概念的**程序化讲解动画**（MP4 / GIF），并且希望走 Manim Community Edition 而不是 Remotion 或视频生成模型时用。静态图、普通图表或交互网页默认不必上这个技能。目标环境是 **ManimCE 0.22.x、Python 3.11+**；已有项目的引擎和版本应保留，升级是另一件事。不要和 ManimGL（`manimlib`）混用。

## What it does
根目录 `SKILL.md` 规定一条可验证工作流：先确定要讲清的变化和成片规格，再读视觉方向与配方、写可运行 Scene，先低质量出视频并检查开头/中间/结尾帧，最后再提高质量交付源码路径、成片路径和渲染命令。仓内有 `references/`、大量 `examples/`、测试，以及用 `uv.lock` 钉住的可复现环境。安装技能**不会**顺便装好渲染环境；公式排版按场景可能需要 TeX 或可选的 Typst 额外依赖。

## Recipe / links
- Repo: https://github.com/awesome-skills/manim-skill（MIT，29★）
- 技能文件：仓库根目录 [SKILL.md](https://github.com/awesome-skills/manim-skill/blob/main/SKILL.md)（需连同 `references/`、`examples/`、`scripts/` 一起放到技能目录）
- 安装示例：
  ```bash
  git clone https://github.com/awesome-skills/manim-skill.git
  # 把含 SKILL.md 的目录拷到 agent 的 skills 路径，例如：
  # cp -R manim-skill ~/.codex/skills/manim-skill
  ```
- 渲染环境：先按 [Manim 官方依赖说明](https://docs.manim.community/en/stable/installation.html) 安装，再在仓内 `uv sync --python 3.13 --extra typst`（不需要 Typst 可去掉 `--extra typst`），然后 `uv run python -m manim checkhealth`

## Why it made the cut
配方完整：有版本钉死的 SKILL.md、示例、测试和「先低质量检片再出片」的硬规则，填补了目录里没有独立 Manim 技能的空白（已收 video-use 只把它当作可选叠加）。社区信号一般，且仓最近推送停在 2026-10-30，条目里写明。
