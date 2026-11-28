# Reference to Game（保住参考图风格做成可玩游戏）

**Tags:** gamedev, threejs, art-direction, reference, skill
**Source:** [@fngly343149](https://x.com/fngly343149/status/2126647651567538437) · 2026-11-28 20:01（Asia/Shanghai）
**Engagement:** 本窗中文介绍帖 0 赞 / 2 回复；仓库 [gokayfem/reference-to-game](https://github.com/gokayfem/reference-to-game) 现 382★ / 55 forks，MIT，2026-11-08 建仓，最近推送 2026-11-22。依据是可验证的高星技能包，不是这条帖子的热度。

## When to use
手头有参考图、视频、设定表、草图、模型、音频、链接或文字简报，希望编码 agent **先保住风格和配色，再做出能玩的游戏**，而不是只生成一张概念图或一段不能玩的演示录像时用。默认浏览器路径是 Three.js；2D、分层 2.5D 和完整 3D 都可以。不要用它做纯生图，或从可玩模板改一款现成游戏——后者更接近 [OpenGame](opengame.md) / [Three.js Game Skills](threejs-game-skills.md)。

## What it does
可加载技能把「视觉身份」和「可玩性」拆成两套验收，不能互相顶包。流程是先打开并检视参考（按模态读 `input-routing`），用 `scripts/r2g.py init` 建案例、`inspect` 查资产、`prompt` 生成提示词，再按表现层（手绘精灵、2.5D 图层、程序化几何、生成网格和着色器）选组合实现。仓库带四个从参考做成的 Three.js 示例（含源和运行时资源），以及 evals 与证据文档。可选的 fal 资产生成工作流不是必须。

## Recipe / links
- Repo: https://github.com/gokayfem/reference-to-game（382★，MIT）
- 安装：
  ```bash
  npx skills add gokayfem/reference-to-game
  ```
  或把 `skills/reference-to-game/` 拷进 agent 的 skills 目录。
- 技能正文：[SKILL.md](https://github.com/gokayfem/reference-to-game/blob/main/skills/reference-to-game/SKILL.md)
- 工具：`skills/reference-to-game/scripts/r2g.py`（`init` / `inspect` / `prompt`）

## Why it made the cut
配方具体，有 CLI、参考路由和四个可玩示例，382★ 说明这套工作流已经被反复用过。本窗介绍帖几乎无互动，按高星漏收补上。
