# Three.js Skills（CloudAI-X，对准 r186）

**Tags:** threejs, webgl, r3f, graphics, skill-pack
**Source:** [@LawrenceW_Zen](https://x.com/LawrenceW_Zen/status/2128115730109616623) · 2026-12-02 21:15（Asia/Shanghai）
**Engagement:** 来自盘点帖 8 赞 / 3 收藏；仓库 [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) 现 4,721★，MIT。

## When to use
写 three.js 或 React Three Fiber 场景，希望 agent 按**当前安装的版本**（技能针对 three.js r186 / `three@0.186`、R3F 9.8 与 drei 10.7、gltf-transform 4.5）而不是训练数据里混杂的旧 API（如已更名的 `RGBELoader`、`Clock`）时用。渲染示例走 `WebGLRenderer`。

## What it does
一组对准现行发行版核对过的技能，覆盖 fundamentals、geometry、materials、lighting、textures、animation 等（完整列表见仓库 README 表格）。每个技能是可复制到 `~/.claude/skills/` 的目录。README 写明对照过 `three@0.186.1` 与官方 Migration Guide，以及 `@react-three/fiber@9.8.2` 等包版本；渲染/时间/着色器相关说法尽可能实测。

与已收录的 [Three.js Awesome Graphics](threejs-awesome-graphics-agent-skills.md)、[Three.js Game Skills](threejs-game-skills.md) 不是同一仓：这里偏现行 API 的分面知识，不是游戏导演包或画面案例库。同窗还有更专注 R3F 的 [r3f-skills](r3f-skills.md)。

## Recipe / links
- Repo: https://github.com/CloudAI-X/threejs-skills（4,721★，MIT）
- 安装：
  ```bash
  npx skills add cloudai-x/threejs-skills
  ```

## Why it made the cut
高星 MIT 技能包，版本锚点清楚，安装命令明确。本窗由盘点帖带出，与目录里已有的 Three.js 包互补。
