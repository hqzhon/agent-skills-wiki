# anything2explainer（主题/论文做成黑底 MG 讲解片）

**Tags:** video, remotion, explainer, tts, chinese, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2129487300103139641) · 2026-12-06 16:05（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞 / 3 收藏；仓库 [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) 3,918★ / 505 forks，PolyForm Noncommercial。成片归创作者，工具本身商用需作者授权。与已收的 [video-shotcraft](video-shotcraft.md)（产品宣传片）和 [video-talkcraft](video-talkcraft.md)（已有口播稿成片）是同一作者的姊妹仓，这条是「主题或文章 → 调研、撰稿、配音、分镜、代码绘制讲解片」。

## When to use
要把一个技术/知识主题，或一篇文章、论文，做成中文或英文的黑底动态图形科普讲解片（常用 3–5 分钟，时长可自定）时用。不适合复刻已有视频、真人口播，或以实拍为主的片子。

## What it does
根目录 `SKILL.md` 把流程锁死：调研（画面上的数字、术语、年份、人名必须能在调研文档里找到来源 URL）、全片一个贯穿示例、撰稿与分镜、TTS 配音（中文可走 edge-tts 或自带引擎；英文默认本地 kokoro-82m）、用 Remotion（React + TypeScript）代码绘制每一帧，并带字幕、章节进度条和量化质检（如静止时长、镜头末稳定期）。视觉体系固定（黑底、白线图形、紫色重点、章节 HUD），变化的是内容和规模。仓内有完整样片 `examples/rag/`（《RAG 与知识库》）作质量标尺。不是 CLI，也不是生成式视频模型。

## Recipe / links
- Repo: https://github.com/Vincentwei1021/anything2explainer（3,918★，PolyForm Noncommercial）
- 技能入口：根目录 `SKILL.md`（中英说明）；中文说明见 `README_ZH.md`
- 安装（需 Node ≥18、ffmpeg；英文配音另装 kokoro / espeak-ng）：
  ```bash
  git clone https://github.com/Vincentwei1021/anything2explainer.git
  ln -s "$PWD/anything2explainer" ~/.claude/skills/anything2explainer   # Claude Code
  ln -s "$PWD/anything2explainer" ~/.codex/skills/anything2explainer    # Codex
  ```
- Windows 完整渲染尚未经上游实机验证；Linux ARM 需自备 Chromium 并设置 `REMOTION_BROWSER_EXECUTABLE`。

## Why it made the cut
可加载配方完整（调研出处、撰稿分镜、配音、代码成片、QC），有高星仓库、样片和脚本；与作者另外两条已收录的 Remotion 技能互补。工具许可为非商用，商用需另行授权。
