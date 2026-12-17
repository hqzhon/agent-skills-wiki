# Virality Skills（Intelfy：Roblox 游戏缩略图与游戏 UI 素材技能）

**Tags:** roblox, thumbnails, game-ui, figma, image-generation, marketing, claude-code-plugin, skill-pack
**Source:** [@NAAGStudio](https://x.com/NAAGStudio/status/2131475573570732430) · 2026-12-12 03:45（Asia/Shanghai）
**Engagement:** 介绍帖 708 赞 / 1,460 收藏；仓库 [Intelfy-Co/virality-skills](https://github.com/Intelfy-Co/virality-skills) 95★，MIT。2026-12-11 建仓。

## When to use
要给 Roblox 游戏做缩略图和图标，或参考热门游戏的 UI 做可编辑的游戏界面（如装备商店）时用。可用于 Claude Code 及其他读取 Agent Skills 的 agent。

## What it does
- `roblox-thumbnails`：搜索同品类里最多人玩的游戏缩略图，总结它们与较少人玩的游戏有何不同，询问用什么方式出图（推荐带 Nano Banana Pro 的 Gemini API key），然后写 brief、生成图片、淘汰差的，导出可直接上传的文件。
- `roblox-ui-packs`：展示相关游戏的 UI 预览，让用户选游戏和图标风格，再在 Figma 里搭可编辑图层。
- UI 技能从 0.6.0 起会检查更新，更新前先询问。

## Recipe / links
- Repo: https://github.com/Intelfy-Co/virality-skills
- Claude Code 插件：
  ```
  /plugin marketplace add Intelfy-Co/virality-skills
  /plugin install virality-skills@virality-skills
  ```
- 或克隆仓库，把 `skills/roblox-thumbnails`、`skills/roblox-ui-packs` 复制到 `~/.claude/skills/`。

## Why it made the cut
两个技能的流程和安装方式在 README 可核对，MIT，介绍帖互动高。帖中「6-8% CTR」是作者自述，未独立核实。依赖 Intelfy 的游戏数据接口。
