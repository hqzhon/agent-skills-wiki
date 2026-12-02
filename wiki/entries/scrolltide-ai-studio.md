# Scrolltide AI Studio（会跟着滚动演出的落地页）

**Tags:** frontend, scroll, animation, landing-page, skill
**Source:** [@yyw2026](https://x.com/yyw2026/status/2128046063114199078) · 2026-12-02 16:38（Asia/Shanghai）
**Engagement:** 出现在「过去两周新项目」盘点中（该帖 0 赞 / 0 收藏）· [scrolltide/ai-studio-skill](https://github.com/scrolltide/ai-studio-skill) · 技能说明与脚本为 MIT，`library/` 里除 `INDEX.md` 外另有许可 · 432★

## When to use
想做「滚动时会表演一个时刻」的落地页（镜头推进、分层视差、路径自绘），而不是普通淡入堆叠文档页的时候。

## What it does
免费 Claude 技能：先把滚动时刻写成一句话，从附带的 9 个已上线 Scrolltide 作品源码里选最接近的起点，跑通后再改文案、色板和媒体，并在桌面/手机上按 0/25/50/75/100% 滚动截图检查错误、横向溢出、字体和热链资源。也可以只产出带品牌的完整源码提示词，交给 Lovable / Bolt / v0 / Cursor / Windsurf。视觉规范来自对 317 个已发布 Scrolltide 作品的测量。截图检查需在项目里安装 Playwright。

## Recipe / links
- 仓库：https://github.com/scrolltide/ai-studio-skill （技能部分 MIT；432★；2026-11-23 建仓）
- Claude Code 插件：`/plugin marketplace add scrolltide/ai-studio-skill`，再 `/plugin install ai-studio@scrolltide`
- 或把 `plugins/ai-studio/skills/scrolltide-ai-studio` 拷到 `~/.claude/skills/`；Claude.ai 可从 Releases 上传 zip
- 截图依赖：`npm i -D playwright && npx playwright install chromium`

## Why it made the cut
现在是可公开安装的技能，带真实源码起点和滚动验收步骤，不再是早前「评论后再私信仓库」的漏斗形态。本窗只出现在盘点帖且互动为 0，但 432★ 的公开仓可复核；使用前看清双重许可：`library/` 里的作品源码并不都是 MIT。
