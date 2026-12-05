# rossark-motion-skill（把手绘/SVG 做成 60 fps 活的动画）

**Tags:** animation, svg, react-native, swiftui, motion-design, skill
**Source:** [@rossark0](https://x.com/rossark0/status/2129021118128484354) · 2026-12-05 09:12（Asia/Shanghai）
**Engagement:** 作者第一方里程碑帖 2 赞 / 2 收藏 / 2 回复；仓库 [rossark0/rossark-motion-skill](https://github.com/rossark0/rossark-motion-skill) 现 1,015★ / 84 forks，MIT。2026-10-22 建仓，同日最后一次推送。

## When to use
要让 agent 把手绘、SVG 角色或界面元素做成「活的」循环动画，而不是逐帧换图或在每个关键帧停死时用。官方模板面向 **React Native** 和 **SwiftUI**，也可用来做角色表演、场景动作和界面动效。有参考视频时，技能会先按帧测量再开做。

## What it does
根目录 [`SKILL.md`](https://github.com/rossark0/rossark-motion-skill/blob/main/SKILL.md)（篇幅很长）列出 agent 常见毛病（表情瞬移、到点停住、全员同步、闪烁的眨眼、接缝线）和对应修法：全场一只时钟、按真实枢轴转动、跟随滞后、永不停止的 idle、平滑过关键姿势。仓库还带 `MOTION.md` 项目笔记模板，以及 RN / SwiftUI 的时钟与 Live Face 模板、参考视频接触表和边缘追踪脚本、可用代码渲染的演示场景。

界面动效部分会引用 Emil Kowalski 的技能规则和 Benji Taylor 的 Family values。

## Recipe / links
- Repo: https://github.com/rossark0/rossark-motion-skill（1,015★，MIT）
- 技能：https://github.com/rossark0/rossark-motion-skill/blob/main/SKILL.md
- 安装：
  ```bash
  npx skills@latest add rossark0/rossark-motion-skill
  ```

## Why it made the cut
完整可加载技能 + 引擎模板 + 演示成片，使用场景清楚，社区信号强（刚过 1k★）。仓在 10 月创建后未见新推送，以仓库内的 `SKILL.md` 和模板为准。
