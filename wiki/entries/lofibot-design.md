# LofiBot Design（Q 版反应 GIF / 像素头像 / 品牌横幅）

**Tags:** gif, pixel-art, avatar, banner, brand, skill-pack
**Source:** [@su_lofi](https://x.com/su_lofi/status/2126725918475665881) · 2026-11-29 01:12（Asia/Shanghai）
**Engagement:** 作者第一方介绍帖 3 赞 / 2 回复；仓库 [LofiSu/lofibot-design](https://github.com/LofiSu/lofibot-design) 现 1★，MIT，2026-11-28 建仓。演示站：https://lofisu.github.io/lofibot-design/

## When to use
要给角色或项目做**可循环的 Q 版反应贴纸、像素头像，或 README / 落地页横幅**时用。三件套：

- `anime-avatar-gifs`：圆角贴纸、聊天反应、机器人状态动画
- `pixel-avatar-gifs`：边缘干净、动作可复用的像素头像
- `brand-banner`：用你提供的名称、配色和图形做品牌变体

仓库演示大量使用《孤独摇滚！》角色图，那是权利人的作品，只能当示例，不能当可商用素材。做自己的角色和横幅会用到生图工具。相近但不同的表情包技能见 [GIF 工厂](gif-factory.md)。

## What it does
两套 GIF 技能走同一套清单驱动工作流（时机、循环、导出），用 Python 脚本和 FFmpeg 从 atlas / kit 构建；附带的示例可离线出 GIF。横幅技能按你给的字标和画面出多布局变体。插件清单在 `plugin.json`。需要 Python 3.9+ 和 FFmpeg。

## Recipe / links
- Repo: https://github.com/LofiSu/lofibot-design（1★，MIT；技能和站点模板是 MIT，示例角色图仍归原权利人）
- 安装（README 写的是拷进项目 `.agents/skills`）：
  ```bash
  git clone https://github.com/LofiSu/lofibot-design.git
  mkdir -p /path/to/your/project/.agents/skills
  cp -R lofibot-design/skills/. /path/to/your/project/.agents/skills/
  ```
- 技能正文：`skills/anime-avatar-gifs/SKILL.md`、`skills/pixel-avatar-gifs/SKILL.md`、`skills/brand-banner/SKILL.md`
- 本地构建示例见仓库 README（`scripts/build.py` + 示例 `kit.json`）。

## Why it made the cut
三个可加载技能、场景清楚，有构建脚本和在线演示。仓很新、星很少，收录时写明了示例角色的版权边界。
