# Game-Anything（港大 HKUDS：把想学的东西做成规则真实的浏览器游戏）

**Tags:** games, education, learning, browser-game, harness, skill-pack, hkuds
**Source:** [@01736518v](https://x.com/01736518v/status/2130572112066908329) · 2026-12-09 15:55（Asia/Shanghai）
**Engagement:** 介绍帖 0 赞 / 0 收藏；仓库 [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) 3,943★，MIT，2026-12-06 首次发布，最近推送 2026-12-09 14:41（Asia/Shanghai）。

## When to use
想把一个概念、技能或学科做成可玩的浏览器游戏，让玩家必须用上这些知识才能推进，而不是做成题库或课件。也用于在已有游戏（Minecraft、文明、星露谷等）里做 mod / 世界 / 情景时，改走 `ga-mod`。不用于测验、课程应用或复制现成游戏。

## What it does
- 学习闭环：选主题 → 让编程助手做成浏览器游戏（规则编码关键知识）→ 游玩 → 回顾选择为何成败 → 再玩或改游戏。
- `harness/skills/` 下 35 个 SKILL.md。主技能 `game-anything` 管新包、所有者检查点、可玩反馈和发布；旁边有 game-design、domain（规则来源）、level-design、art-direction、blind-playtest、qa、release、engine-godot / engine-unity 等。
- 自带 GameHub 上的 16 个首发游戏。安装器会把 `ga` CLI 和技能放进工作区，并下载 Chromium 供截图检查。

## Recipe / links
- Repo: https://github.com/HKUDS/Game-Anything
- 主技能：`harness/skills/game-anything/SKILL.md`
- 从源码：
  ```bash
  git clone https://github.com/HKUDS/Game-Anything.git game-anything
  cd game-anything
  npm install
  node harness/cli/ga.mjs --help
  ```
  需要 Node.js 20.10+。
- 装进编码工作区（README）：在检出根目录 `bash scripts/install.sh "$workspace"`，然后对助手说「Use `ga-start` to make a game about …」。Windows 用 Git Bash 或 WSL。

## Why it made the cut
港大 HKUDS 的技能包，35 个 SKILL.md 分工清楚，主技能写明何时用、何时不用。3,943★、MIT，有安装脚本和首发游戏。介绍帖本身无互动，收录依据是仓库。与 pixelcore、Three.js Game Skills 不同：这条的目标是「把学习目标做成规则真实的游戏」。
