# Android 官方 jetpack-compose-performance Skill（7 维度审计现代 Jetpack Compose 性能陷阱）

**Tags:** official, android, jetpack-compose, kotlin, performance, mobile, skill
**Source:** [@KOF97AI](https://x.com/KOF97AI/status/2133720243151557008) · 2026-12-18 08:25（Asia/Shanghai）
**Engagement:** ❤️5 🔁0 🔖0。官方博客 [Android Developers Blog](https://developer.android.com/blog/posts/jetpack-compose-performance-skill-ai-agent)。

## When to use
用编码 Agent 审阅或优化 Android Jetpack Compose UI 性能时，避免模型套用过时的优化习惯（例如在开启 Strong Skipping Mode 后乱加多余注解），改按现代 Compose 运行时规则逐项排查重组与主线程卡顿。

## What it does
- 覆盖状态快照、布局测量、Lazy 列表、动画、副作用、自定义绘制与修饰符 7 个维度逐项审计
- 典型修复模式包括：避免 `onTextLayout` 反向写入引发一帧跳变、将动画尺寸读取移入 `drawBehind`、用 `graphicsLayer` 块替代 `Modifier.rotate` 避免整块每帧重组
- 官方博文给出 Androidify 示例与 Google Health 实测案例（消除空闲骨架屏动画帧并显著降低主线程 CPU 耗时）

## Recipe / links
- 官方介绍：https://developer.android.com/blog/posts/jetpack-compose-performance-skill-ai-agent
- 安装命令（需 Android CLI）：`android skills add jetpack-compose-performance`

## Why it made the cut
满足 ①②③：Android 官方发布的单点专精性能审计 Skill，直击模型对框架演进滞后的痛点。
