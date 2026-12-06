# velvet-cast（1 MB 无头 Screen Studio 引擎）

**Tags:** video, demo, screencast, cli, rust, skill
**Source:** [@rm_rf_enjoyer](https://x.com/rm_rf_enjoyer/status/2129466923213795480) · 2026-12-06 14:44（Asia/Shanghai）
**Engagement:** 源帖是一条回复，互动很少；仓库 [rm-rf-enjoyer163/velvet-cast](https://github.com/rm-rf-enjoyer163/velvet-cast) 2★ / 1 fork，MIT，当日建仓。有 CI，以及号称零安装、本地运行的 [Browser Studio](https://rm-rf-enjoyer163.github.io/velvet-cast/)。

## When to use
已有一段屏幕录制（MP4/WebM），或用 Playwright 自动跑完的界面演示，想加成带弹簧自动变焦、圆角、阴影和点击涟漪的 60 fps 产品演示片，又不想装大型 Electron 录屏应用时用。

## What it does
约 1 MB 的无头 Rust CLI（macOS/Linux 二进制更小）加 Agent Skill：检查或自动拉取平台二进制，确认 `ffmpeg` 在 `PATH` 上，然后按 `events.json`（点击列表会自动聚类并加变焦/涟漪，或手写关键帧）把原始录屏合成 H.264 BT.709 MP4。也可从无界面的浏览器流程出片。需要 Node 18+ 来拉取二进制，或预先安装好 `velvet-cast`。这是给录屏做后期合成，不是 Remotion 代码绘制讲解片，也不是生成式视频模型。

## Recipe / links
- Repo: https://github.com/rm-rf-enjoyer163/velvet-cast（MIT，2★）
- 技能路径：`skills/velvet-cast/SKILL.md`
- 安装：`npx skills add rm-rf-enjoyer163/velvet-cast`
- 浏览器工作室：https://rm-rf-enjoyer163.github.io/velvet-cast/
- 依赖：`ffmpeg` 必须在 `PATH` 上

## Why it made the cut
有可加载 SKILL.md、无头 CLI、事件 JSON 配方和可核对的演示页，使用场景和已收的讲解片/剪纸短片技能不同。仓很新、星标很少，按可验证配方收录。
