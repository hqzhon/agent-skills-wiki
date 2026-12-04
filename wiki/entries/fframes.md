# fframes（用 Rust 写代码出视频）

**Tags:** video, rust, animation, skill
**Source:** [@gaoren7716](https://x.com/gaoren7716/status/2128691512024109360) · 2026-12-04 11:23（Asia/Shanghai）
**Engagement:** 本窗介绍帖互动很低（0 赞）；仓库 [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) 现 4,859★ / 133 forks，MIT。2021-11-22 建仓，2026-12-04 仍有推送。

## When to use
要用代码（而不是时间线 GUI）生成或迭代视频、动效、字幕、播客画面或社交短片，并希望 agent 能边写边在实时预览里验收时用。需要本机安装 Rust，以及 ffmpeg 等相关依赖。作者 README 称渲染比 Remotion 快 30 倍以上，这是作者自测，本条目未复测。

## What it does
官方技能 `fframes-video` 教 agent 用 fframes 建项目、写 SVG 场景、用 `timeline!` 做动画、处理音频/3D、打开预览窗，并导出 mp4/webm。每一帧是一棵 SVG 树；编码走 ffmpeg，预览可用 Skia GPU。

## Recipe / links
- 仓库：https://github.com/dmtrKovalenko/fframes（4,859★，MIT）
- 站点：https://fframes.studio
- 技能：[skills/fframes-video/SKILL.md](https://github.com/dmtrKovalenko/fframes/blob/main/skills/fframes-video/SKILL.md)
- 安装官方技能：
  ```bash
  npx skills add https://fframes.studio
  ```
- 不用 agent 时：`cargo install --locked cargo-fframes`，再 `cargo fframes new my-video`。

## Why it made the cut
官方 `SKILL.md` 完整、使用场景清楚，MIT，仓库星数高且扫描当天仍在推送。本窗介绍帖没有互动，按仓库信号收录。依赖较重（Rust + ffmpeg/Skia），Windows 的安装路径与 macOS/Linux 不同，先看 README 的 Requirements。
