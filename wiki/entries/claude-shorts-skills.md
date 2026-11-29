# Claude Shorts Skills（家用电脑上的竖屏动画短片工作室）

**Tags:** video, short-form, remotion, threejs, animation, minecraft, skill-pack
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2127002159921160197) · 2026-11-29 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖（1 赞 / 3 书签）。仓库 [fahniazz/claude-shorts-skills](https://github.com/fahniazz/claude-shorts-skills) 现 408★，MIT；README 链到作者用这些技能做出的 YouTube Shorts。

## When to use
想在自己的电脑上做 55–70 秒竖屏故事短片（YouTube Shorts / TikTok / Reels），用 three.js + Remotion 逐帧渲染，而不是调用 AI 视频生成器或素材库。也适用于给旁白做逐字同步的绿幕字幕，或做 Minecraft 题材短片。作者写明在 Windows 和 macOS（Apple Silicon）上验证过，Linux 尚未测试。

和已收的 [AutoClip](autoclip.md)（切长视频成片）、[riffsheet](riffsheet.md)（拆别人的成片）不同：这边是从脚本到渲染的出片流水线。

## What it does
四个技能：

- `cartoon-3d-short`：脚本、配音、分镜、运镜、表演预设、音效、审片到最终渲染；外观有 painted / PBR / 纸雕 / Minecraft voxel
- `captions`：按旁白逐字同步的绿幕字幕（可选 ProRes 4444 alpha），避开 Shorts UI
- `minecraft-shorts`：Minecraft 短视频脚本
- `minecraft-story`：代码驱动的 Minecraft 故事片（需额外跑 `install.mjs`）

依赖 Node 20+、Remotion（`@remotion/three`）、Python 3 和 ffmpeg。仓库还带 Minecraft 渲染引擎。

## Recipe / links
- Repo: https://github.com/fahniazz/claude-shorts-skills（408★，MIT；`cartoon-3d-short` 含 Mr omi 的 MIT 片段）
- 安装：
  ```bash
  git clone https://github.com/fahniazz/claude-shorts-skills
  mkdir -p ~/.claude/skills && cp -r claude-shorts-skills/skills/* ~/.claude/skills/
  # 若要用 minecraft-story：
  node ~/.claude/skills/minecraft-story/scripts/install.mjs
  ```
  然后在一个 Remotion 项目里请 Claude Code 使用相应技能。macOS 逐步说明见仓库 README。

## Why it made the cut
四个技能职责清楚，渲染路径是本地 Remotion 而不是生成模型，README 提供了实际频道成片作为可核材料。本窗介绍来自盘点帖，互动不高；Linux 未测试，装齐 Remotion 工具链也有成本。
