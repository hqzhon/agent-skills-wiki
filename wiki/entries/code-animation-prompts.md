# Code Animation Prompts（341 种代码动画风格提示词 + 196 张参考静帧，封装为 Agent Skill）

**Tags:** animation, code-animation, html, style-library, prompts, video, chinese, skill
**Source:** [@Sunshin404](https://x.com/Sunshin404/status/2130805339507560943) · 2026-12-10 07:22（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [XiaoyeCodes/code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts) 1,949★，自定义免费分享约定（可免费使用、修改、分享，禁止包装成课程或付费 skill 出售；部分第三方条目为 MIT），最近推送 2026-11-05 18:56（Asia/Shanghai）。

## When to use
要用代码（HTML + Canvas / SVG / CSS，复杂镜头可用 Three.js）做有明确视觉风格的动画、片头或短片，需要从大量风格里挑一个（粒子、霓虹、水墨、剪纸、漫画、电影感等），并按编号或气质选型、组合成片时。

## What it does
- 素材库 `assets/library/`：341 份风格提示词、196 张参考静帧（145 个条目只有文字参考）、离线风格挑选器。系列分工：A–G 带代码样片，M 运动 / 叙事，K、Z、R 画风，H 版式，L、V、X 第三方风格，O 电影视觉参考。
- 检索脚本 `scripts/styles.py`（search / show / list），按编号、关键词、系列查，不必把整个库塞进上下文。
- 制作：从用户要求提取内容、时长、画幅、字幕和声音；缺省可用 12 秒、1920×1080、30 fps、无声预览并说明假设。浏览器动画用「画面由秒数 t 决定、固定随机种子」的时间接口，保证可重复渲染。
- 验收：检查首帧、中段、尾帧和转场（字体、溢出、黑帧、字幕可读性），要 MP4 时用 `scripts/render_video.py` 实际渲染并检查规格；没导出就明说。

## Recipe / links
- Repo: https://github.com/XiaoyeCodes/code-animation-prompts
- 技能：`skills/code-animation-prompts/SKILL.md`
- README 提供一段「一键导入」提示词，粘贴给 Claude Code / Codex 让它下载安装；手动安装见 `docs/INSTALL.md`。

## Why it made the cut
素材库 + 检索脚本 + 可加载技能 + 渲染工具配套，选型、制作、验收都有步骤。1,949★，仓库公开可验证；许可是自定义的免费分享约定，不是标准开源许可，商用或再分发前要看 LICENSE.md。介绍帖无互动，收录依据是仓库。
