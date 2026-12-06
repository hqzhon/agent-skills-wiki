# contributor-magnet（把冷清仓库变成可贡献状态）

**Tags:** open-source, maintainers, github, documentation, skill-pack
**Source:** [@Priyanshu_26_11](https://x.com/Priyanshu_26_11/status/2129520468801814540) · 2026-12-06 18:16（Asia/Shanghai）
**Engagement:** 介绍帖 1 赞；仓库 [Priyanshu-byte-coder/contributor-magnet](https://github.com/Priyanshu-byte-coder/contributor-magnet) 58★，MIT，2026-12-03 建仓，最近推送 2026-12-05。带 CI 和前后对照示例。

## When to use
仓库能跑但几乎没人贡献，想做贡献友好度体检、补文档和 good first issues、接社区机器人，或评估能否参加 Hacktoberfest / GSSoC / GSoC 等开源项目时用。

## What it does
十个技能：`magnet` 路由全流程，以及 audit / setup / bots / issues / readme / programs / review / retain / launch。先按真实仓库打一份 Contributor-Readiness 分数（最大问题优先），再按需写文档和模板、安装 `/assign` 等维护机器人、从代码写 good first issues、整理面向贡献者的 README，并对照 50+ 开源项目列出可参加的项。写到 GitHub 的脚本走 `gh`，技能会先 dry-run。示例 `examples/quiet-repo` 展示文件检查分从 6 提到 100（议题供给和响应时效需要有历史的真实仓库，示例无法打这两项）。声称零依赖；`claude.ai` 上脚本需要代码执行环境。

## Recipe / links
- Repo: https://github.com/Priyanshu-byte-coder/contributor-magnet（MIT，58★）
- 路由技能：`skills/magnet/SKILL.md`
- Claude Code 插件：
  ```bash
  claude plugin marketplace add Priyanshu-byte-coder/contributor-magnet
  claude plugin install contributor-magnet@contributor-magnet
  ```
- 或把 `skills/` 下各文件夹复制到 agent 的 skills 目录；写 GitHub 前需 `gh auth login`
- 示例：`/magnet` 做全流程，或「score this repo for contributors」只跑体检

## Why it made the cut
十个可加载技能覆盖「体检 → 文档/议题/机器人 → 项目报名」的完整配方，有 MIT 仓库、CI 和前后对照示例。不要自动向几十个开源项目海投；对外操作前应人工确认。
