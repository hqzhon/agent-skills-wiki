# MyGo Render Skill（用 Go 程序渲染视频和图片）

**Tags:** video, image, golang, mygo, motion-design, launch-video, skill
**Source:** [@localhost_5173](https://x.com/localhost_5173/status/2129960123376554047) · 2026-12-07 23:24（Asia/Shanghai）
**Engagement:** 源帖 69 赞 / 31 收藏；仓库 [egoist/mygo-render-skill](https://github.com/egoist/mygo-render-skill) 9★，MIT（附带字体为 OFL 1.1），2026-12-07 建仓。与已收的 [mygo-skills](mygo-skills.md)（桌面 / Webview 技能包）不是同一仓。

## When to use
要用 MyGo 的 render 插件（或「用 Go 而不是 Remotion」）做发布视频、功能介绍、社交短片、更新日志、数据图、海报、链接预览图时用。

## What it does
- 视频就是一个 Go 程序：`render.Composition` 的 `View` 构建 MyGo UI 元素，绑定随帧变化；插件在 GPU（Metal / D3D11 / Vulkan / CPU）上绘制，用系统编码器编码，不需要浏览器和 JS。
- 模板 7 种：intro、kinetic type、带真实组件的产品 UI、stats、changelog、CLI 会话、3D cards；风格 4 种：bold、keynote、editorial、terminal，任意组合。
- 渲染前先出各场景 / 切点静帧拼成 contact sheet 检查；可开实时预览窗口；多核并行分段渲染后用 ffmpeg 拼接、加音乐。

## Recipe / links
- Repo: https://github.com/egoist/mygo-render-skill（MIT）
- 安装：`npx skills add egoist/mygo-render-skill`
- 项目：`cp -R template my-video && cd my-video`，`go build -o bin/video .`；需要 Go 1.27+ 和 ffmpeg。

## Why it made the cut
作者发布帖，模板 + 风格 + 检片流程具体；仓库新、星少，但源帖互动和 SKILL.md 质量够。
