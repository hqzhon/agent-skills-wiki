# Video Editing as Coding（把视频还原成 Blender 3D 场景代码再由 Agent 编辑重渲染的 Skill & MCP）

**Tags:** video, video-editing, blender, 3d, mcp, multimodal, claude-code, codex, apache-2.0, skill
**Source:** [@loAo319528](https://x.com/loAo319528/status/2136575461325197763) · 2026-12-26 05:31（Asia/Shanghai）
**Engagement:** 仓库 [nagara214/video-editing-as-coding](https://github.com/nagara214/video-editing-as-coding)（19★，Apache-2.0）。

## When to use
需要对现有视频做大幅运镜旋转（如 260° 俯拍）、替换角色/物体或修改物理轨迹，单靠视频模型改提示词反复抽卡总失控时，用本工具把视频转成可代码编辑的 3D 场景再重渲染。

## What it does
- **视频 → 可执行 Blender 3D 场景（`vecode`）**：将原视频提升为可编辑的 `scene.blend` 3D 场景程序与解耦首帧图像。
- **多模态编程 Agent 写代码改片**：Claude Code / Codex 等具备视觉能力的 Agent 直接写代码调整镜头轨迹、角色布局与物理效果，看图自检后再交给视频生成模型渲染最终画面。
- **Agent Skill & MCP 就绪**：仓库内置 `skills/video-editing-as-coding/SKILL.md` 与 MCP 接入，本地需准备 Blender 4.5+ 与 `ffmpeg`。

## Recipe / links
- Repo: https://github.com/nagara214/video-editing-as-coding
- Project Page: https://nagara214.github.io/video-editing-as-coding/
- Skill file: https://github.com/nagara214/video-editing-as-coding/blob/main/skills/video-editing-as-coding/SKILL.md

## Why it made the cut
创新性地把「视频编辑」转化为「3D 场景代码编程」，自带完整 `SKILL.md`、MCP 与交互式项目主页演示，显著提升复杂运镜与物理编辑可控性。
