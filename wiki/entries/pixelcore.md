# pixelcore（WebGL2 现算光照的像素画 / 像素游戏技能）

**Tags:** pixel-art, game-dev, webgl, animation, design, skill
**Source:** [@anye3141](https://x.com/anye3141/status/2129189494783868995) · 2026-12-05 20:21（Asia/Shanghai）
**Engagement:** 本窗中文试用帖 1 赞 / 2 回复；仓库 [xikhar/pixelcore](https://github.com/xikhar/pixelcore) 现 405★ / 37 forks，MIT。2026-12-04 建仓，次日即仍在推送。

## When to use
要让 agent 做带光照、分层、会动的像素画：像素小游戏、无缝循环动画、海报、UI 画面或动画角色，输入可以是文字、照片、草图、游戏截图或短片。不适合只想要单张静态 sprite 或要套用现成 sprite sheet 的场景。

## What it does
技能不靠画好的 sprite sheet，而是用深度平面、表面（形状 / 体积 / 材质）、光照算子和运动算子拼出每一帧；附带零依赖 WebGL2 + Web Audio 引擎（146 个 ES 模块）来计算主光、灯、投影、雾、反射、bloom，并把结果吸附到指定调色板。另有从参考图做规划、无头截图、录制和自检的脚本，以及示例页面与起步模板。

试用帖作者称：selftest 全过，无头 Chrome 约 13 秒出图，可打成 2.5MB 单个 HTML；自带检查还会如实报出主角头部糊进背景的问题。

## Recipe / links
- Repo: https://github.com/xikhar/pixelcore（405★，MIT）
- 安装：
  ```sh
  npx skills add xikhar/pixelcore            # 当前项目
  npx skills add xikhar/pixelcore -g         # 所有项目
  npx skills add xikhar/pixelcore -a claude-code
  ```
  手动：把 `skills/pixelcore/` 拷到 `~/.claude/skills/pixelcore/` 或 `.agents/skills/pixelcore/`。
- 升级时项目里的 `engine/` 是旧副本，需手动替换；变更与已知限制见 CHANGELOG.md。

## Why it made the cut
方法、引擎、脚本和自检齐全，可按 README 复现；两天内 400+★，且有独立中文试用反馈。仓库很新，接口可能还在快速变化。
