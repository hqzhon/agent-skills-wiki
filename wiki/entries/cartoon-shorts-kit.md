# cartoon-shorts-kit（Three.js + Remotion 竖屏 2D 纸片×3D 绘景动画短片套件，带自动 PASS/FAIL 质检）

**Tags:** video, animation, threejs, remotion, shorts, qa, claude-code, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2133556223186546838) · 2026-12-17 21:33（Asia/Shanghai）
**Engagement:** ❤️8 🔖1。仓库 [WinkLore/cartoon-shorts-kit](https://github.com/WinkLore/cartoon-shorts-kit)，MIT。

## When to use
用大模型纯代码驱动 Three.js + Remotion 生成竖屏动画短片时，解决角色浮空穿模、脚部不接地或镜头乱晃等常见问题。

## What it does
- `SKILL.md` + `references/` 按「剧本 → 分镜制作表 → 布景 → 角色 → 动画 → 镜头 → 审片 → 质检 → 渲染」分步推进
- 角色系统（`kit/character/`）：2D 纸片立绘绑定带踩地约束的 3D 骨骼，支持按词时间戳对齐口型与随光面部阴影
- 内置 10 秒双角色海盗船完整示例（`examples/pirate_ship/`）与自动质检脚本（`checkers/`），测量镜头轨迹与脚部接触并输出 PASS/FAIL
- 局限明确：不含配音与音效（需自备），Node.js 18+ 本地运行

## Recipe / links
- 仓库：https://github.com/WinkLore/cartoon-shorts-kit

## Why it made the cut
满足 ①②③：含完整 SKILL.md、可运行示例与自动质检门禁，工程边界交代透明，MIT 开源可验证。
