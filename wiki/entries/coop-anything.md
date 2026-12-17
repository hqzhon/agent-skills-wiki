# Co-op Anything（让编码 agent 给单机游戏加联机 / 分屏合作，并用 bot 在游戏内测试）

**Tags:** game-dev, co-op, reverse-engineering, modding, mcp, multiplayer, skill-pack
**Source:** [@makersWIS](https://x.com/makersWIS/status/2133121581064798255) · 2026-12-16 16:46（Asia/Shanghai）
**Engagement:** 原帖互动很低。仓库 [cranebeaker/coop-anything](https://github.com/cranebeaker/coop-anything)，2,332★，MIT，27 个 SKILL.md。

## When to use
想和朋友一起玩某款只有单机模式的 PC 游戏，让 agent 分析游戏、实现联机或分屏合作、自动测试并打包分享时。

## What it does
- 技能分工：coop-research、coop-reverse-engineer、coop-build-from-zero、coop-decomp-port、coop-networking、coop-sync-testing、coop-qa、coop-revive、couchlink 等
- 配套 MCP server：搜索合作目录、从安装目录识别游戏引擎、读取 playbook 和技能、校验贡献
- 用 Steam relay 联网，朋友一键安装即可加入，无需端口转发；README 说明二进制分析可搭配 REA 等逆向 MCP

## Recipe / links
- 对 agent 说：「Read https://github.com/cranebeaker/coop-anything and follow AGENTS.md. I want to play <game> in co-op with my friends.」
- Claude Code 从仓库 `.mcp.json` 读取 MCP；其他 agent：`claude mcp add coop-anything -- python <clone>/tools/mcp/coop_mcp.py`
- 所有玩家都需要拥有该游戏

## Why it made the cut
满足 ①②③④：技能与流程完整，场景具体，仓库可验证，星数高。涉及逆向和修改游戏，使用前需确认游戏许可条款。
