# Godogen（游戏引擎与资产生成技能）

**Tags:** gamedev, godot, bevy, threejs, assets, skill-pack
**Source:** [@fgchiu](https://x.com/fgchiu/status/2127258822540710152) · 2026-11-30 12:30（Asia/Shanghai）
**Engagement:** 发现帖是 Antigravity 技能盘点（0 赞）；仓库 [htdt/godogen](https://github.com/htdt/godogen) 现 7,455★，MIT，2026-11-21 仍有推送。按可加载技能包收录。

## When to use
要做游戏，或做游戏引擎也擅长的演示片、预告片、可交互 3D 页面，并且希望 agent 先选对引擎、避开没有报错却会失败的坑，再按你的预算生成图片、精灵、三维和音效。它不替你做项目管理和验收，只补 agent 不容易自己快速摸清的工具和积木。

## What it does
两个技能：
- engine-guide：在 Godot（C# 或 GDScript）、Bevy、Babylon.js、three.js 和 HTML 之间做选择，给项目草图、无头截图/录视频，以及那些不报错也会翻车的陷阱。
- asset-gen：用 GPT-Image 等出图和精灵；本机 NVIDIA GPU 可走 [godogen_assets](https://github.com/htdt/godogen_assets) 做带贴图的三维、绑定动画人型、音效和语音；精确三维用 Blender；其余走付费 API。

README 写明：没说预算时，agent 在第一次付费调用前要先问你。API key（OPENAI_API_KEY、XAI_API_KEY、GEMINI_API_KEY / GOOGLE_API_KEY、TRIPO_API_KEY）只能由你提供。这与已收录的 [Godot Agent Skills](godot-skills.md)、[Three.js Game Skills](threejs-game-skills.md) 不是同一仓库：Godogen 是跨引擎选型 + 资产生成，那两份更偏单一引擎的制作与验收。

## Recipe / links
- 仓库：https://github.com/htdt/godogen（默认分支 master）
- 在项目目录安装：

```bash
npx skills add htdt/godogen
```

技能会进项目的 `.agents/skills/`（Codex / Antigravity 可读），并链接到 `.claude/skills/`。加 `-g` 则装到所有项目；`npx skills update` 可更新。

## Why it made the cut
7,455★、MIT、两个技能职责清楚，安装命令明确，并且把付费生成的决定权留在用户手里。本窗来自盘点帖，依据是仓库本身。
