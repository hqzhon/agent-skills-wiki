# mp4-to-html-video（把参考视频反编译成网页代码）

**Tags:** video, html, canvas, reverse-engineering, skill
**Source:** [@cybershanzhi](https://x.com/cybershanzhi/status/2127991517776351679) · 2026-12-02 13:01（Asia/Shanghai）
**Engagement:** 第一方发布，1 赞 / 0 转 / 1 回复 / 0 收藏；安装命令在[跟帖](https://x.com/cybershanzhi/status/2127991692347457583) · [cybershanzhi/mp4-to-html-video](https://github.com/cybershanzhi/mp4-to-html-video) · 仓内未见 LICENSE · 1★

## When to use
看到地图推演、数据可视化、产品 UI 动效或 MG 解说视频，想按镜头表和节拍复刻成可改文案、可换选题的确定性 HTML/CSS/SVG/Canvas，而不是用视频模型抽卡的时候。

## What it does
技能名是 `replicate-video`。先把原片（或预打包的 Video Agent Pack `.zip`）拆成镜头表、节拍点和关键帧，再写成由 `window.renderAtFrame(frameIdx)` 驱动的逐帧网页，最后用抽帧拼图自检。分析脚本只用 Python 标准库 + FFmpeg；渲染端需要 Node.js 和 Chrome/Chromium（CDP）。

## Recipe / links
- Repo: https://github.com/cybershanzhi/mp4-to-html-video （1★；根目录未见 LICENSE 文件）
- 安装：`npx skills add cybershanzhi/mp4-to-html-video`；若不能用 npx，可把仓库克隆到 `.agents/skills/replicate-video`
- 依赖：Python 3、Node.js、FFmpeg/ffprobe、Chrome/Chromium
- 入口：[SKILL.md](https://github.com/cybershanzhi/mp4-to-html-video/blob/main/SKILL.md) · [README](https://github.com/cybershanzhi/mp4-to-html-video)

## Why it made the cut
第一方发布，有可执行拆解/渲染脚本和清楚的使用场景，和「HTML → 视频」的 [HyperFrames](hyperframes.md) / 代码渲片技能方向相反。互动和星数都还很低，且仓库未声明许可证，商用或再分发前要自行确认。
