# 喂鱼 AI 剪辑 Skills（人后大字 + 圆窗关系图竖屏切片）

**Tags:** video, short-video, remotion, editing, chinese, skill-pack
**Source:** [@MannaAGI](https://x.com/MannaAGI/status/2129824313985634805) · 2026-12-07 14:24（Asia/Shanghai）
**Engagement:** 源帖互动很少；仓库 [sakuraoxo-clio/weiyu-vibevideo-skills](https://github.com/sakuraoxo-clio/weiyu-vibevideo-skills) 约 249★（12-05 创建），CC BY-NC-SA 4.0：个人免费、禁止商用。

## When to use
把口播、直播或访谈视频交给 Claude Code / Codex，剪成抖音式竖屏切片（重构内容、开头钩子、标题、封面、精剪、双语字幕）时用。

## What it does
从 `AGENTS.md` 开始执行，5 个技能：`remotion-cut`（转写、按字气口剪辑、Studio 预览）、`live-clip`（选题、重构、精剪规则、发布包）、`hook-opening`（开头方法和钩子库）、`behind-word-viz`（关键词大字放在人物背后、背景之上）、`pip-board-viz`（人缩进圆窗，中间用关系图讲人物 / 公司关系）。`tools/gate.py` 做分阶段过关检查，防止跳步；`render_helper.py` 在沙箱外替 Codex 渲染导出。README 附作者给合作账号剪切片的数据截图。

## Recipe / links
- Repo: https://github.com/sakuraoxo-clio/weiyu-vibevideo-skills
- 交给 AI 的话：「请用这个仓库帮我剪视频：<仓库地址> 克隆后运行 ./setup.sh，读 AGENTS.md，按里面的流程处理这条视频」
- 作品需保留署名「喂鱼（sakuraoxo）」和仓库链接。

## Why it made the cut
流程完整、有分阶段闸门和真实案例，中文短视频场景少见的可装配方。禁止商用，只适合个人账号。
