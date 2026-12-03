# Antigravity Skill Vault（307 个可按需安装的技能库）

**Tags:** antigravity, skill-pack, catalog, cli, skill
**Source:** [@omnisc1entt](https://x.com/omnisc1entt/status/2128276974661468606) · 2026-12-03
**Engagement:** 出现在一篇 21 赞 / 22 收藏的盘点帖中；仓库 [rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills) 现 2,196★，MIT。2026-12-02 仍有推送。

## When to use
在 Google Antigravity 里需要一组可搜索、可按名字/标签/精选包安装的社区技能，又不想一次把几百个技能全部加载进上下文时用。不要用 `--all` 当默认安装：Antigravity 会在会话开始时读取每个已装技能的名称和描述，装得越多基线 token 越高，也越容易误触发。

## What it does
带校验的技能库（README 写 307 个精选技能）和配套 npm CLI `@rmyndharis/antigravity-skills`：先搜索目录，再按技能名安装，或安装至多 10 个技能的精选 bundle（如 `core-dev`）。也可装一个「管理技能」本身，在 Antigravity 对话里搜索、安装、列出和更新。仓库含 CATALOG.md、校验工作流和测试。这是社区策展库，不是 Google 官方技能包。

## Recipe / links
- Repo: https://github.com/rmyndharis/antigravity-skills（2,196★，MIT）
- 搜索：`npx @rmyndharis/antigravity-skills search kubernetes`
- 安装单个技能：`npx @rmyndharis/antigravity-skills install bash-pro`
- 安装精选包：`npx @rmyndharis/antigravity-skills install --bundle core-dev`
- npm：https://www.npmjs.com/package/@rmyndharis/antigravity-skills

## Why it made the cut
高星、MIT、有目录和按需安装 CLI，把「300+ 可移植 SKILL.md」收成可管理的库，而不是让人一次全装。本窗来自盘点帖，官方 Antigravity CLI / SDK 本身不是技能，不单列。
