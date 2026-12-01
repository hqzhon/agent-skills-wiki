# Skills Hub（一次安装，同步到多家编码助手）

**Tags:** tool, skill-manager, desktop, workflow, skill
**Source:** [@bkdgiffug](https://x.com/bkdgiffug/status/2127570122793533636) · 2026-12-01 09:07（Asia/Shanghai）
**Engagement:** 介绍帖 7 赞 / 9 收藏；仓库 [qufei1993/skills-hub](https://github.com/qufei1993/skills-hub) 现 1,900★ / 217 forks，MIT。2026-10-27 曾作为「桌面端包管理器、不是一条业务配方」进入观察；现已带可加载的 `manage-skills-hub` 技能，并声称支持 66 种工具路径。

## When to use
同一套 Skill 要给 Claude Code、Codex、Cursor、OpenCode、Antigravity 等多家助手用，不想在各目录里复制粘贴时用。它把技能统一收在应用库（介绍帖写 `~/.skillshub`），再按工具、项目或全局同步，并支持标签、批量开关和 Git 更新。

## What it does
跨平台桌面应用（Tauri / Rust）加上给编码助手用的管理技能。可从应用内集合、Git 或本地文件夹导入技能，同步到受支持的工具或自定义目录，也可跨设备用 GitHub / GitLab / Gitee 同步。仓库里还有一组 `dsh-*` 技能，主要服务本项目自己的工程流程，不是给最终用户装的业务包。

介绍帖称 macOS 已本地验证，Windows / Linux 作者标为设计支持、当时尚未本地验证；项目 README 提供三端下载页。

## Recipe / links
- Repo: https://github.com/qufei1993/skills-hub（1,900★，MIT）
- 站点 / 下载：https://aiskillshub.link/ 与 https://aiskillshub.link/download
- 管理技能：[skills/manage-skills-hub/SKILL.md](https://github.com/qufei1993/skills-hub/blob/main/skills/manage-skills-hub/SKILL.md)

## Why it made the cut
和已收 [Ratchet](ratchet.md) 一样是技能生态里的工具：场景清楚，仓库可验证，现在还有可加载的管理技能。不是一条领域配方，但能减少跨工具重复安装。
