# Unrender（照片 → Blender 代码 → Cycles 渲染新视角）

**Tags:** 3d, blender, cycles, image-to-3d, video, rendering, skill
**Source:** [@herryhengAI](https://x.com/herryhengAI/status/2129925733841809775) · 2026-12-07 21:07（Asia/Shanghai）
**Engagement:** 源帖 5 赞；仓库 [chingswy/unrender](https://github.com/chingswy/unrender) 107★，MIT，2026-12-06 建仓。

## When to use
手上有一张或几张场景 / 物体 / 角色照片，想让 agent 把它重建成可编辑的 Blender Python 代码，用 Cycles 在参考机位写实渲染，再渲染附近的新视角或转盘 / 行驶等视频时用。不做 3D 重建、不导入模型：每个网格、材质、灯光都是代码。

## What it does
- 主 agent 负责规划，每个阶段开一个 Codex 会话执行并审阅；阶段会话走 `tmux-agent-team`。
- 分阶段：S0 设计（实体树、裁切、生成视角）→ S1 相机与布局 → S2 几何 → S3 材质与灯光 → S4 相机效果 → S5 交付。
- 循环：渲染 → 与参考图对比 → 改代码 → 重复；每轮一个 git commit，带 `rounds/NNN/code.diff`。
- 仓库 `results/` 有桥等完整示例场景。

## Recipe / links
- Repo: https://github.com/chingswy/unrender（MIT）
- 安装：`curl -fsSL https://raw.githubusercontent.com/chingswy/unrender/main/scripts/install.sh | sh`（同时装 tmux-agent-team，放进 `~/.agents/skills` 并链接到 `~/.claude/skills`）
- 依赖：Blender、Python 3.12 + `requirements.txt`、FFmpeg / FFprobe；首次运行把路径写进技能目录的 `env`。
- 调用示例：「/unrender cake.png and render a turntable video of material, normal and wireframe」。

## Why it made the cut
阶段化配方 + 可复现示例 + MIT；「代码渲染、可直接改代码调画面」是清楚的差异点。
