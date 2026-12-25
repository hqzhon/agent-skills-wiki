# muse-talk（Muse 角色语音陪伴空间模板与 SKILL.md）

**Tags:** muse, companion, voice, tts, character, creative, skill
**Source:** [@tutuMochi](https://x.com/tutuMochi/status/2135531079570173952)（英文安装简报 [@Namxely](https://x.com/Namxely/status/2135576813720228073)）· 2026-12-23 08:21（Asia/Shanghai）
**Engagement:** ❤️55 🔁2 🔖74。仓库 [nyosegawa/muse-talk](https://github.com/nyosegawa/muse-talk)（3D 社区扩展 [Hexagon0423/muse-talk-body](https://github.com/Hexagon0423/muse-talk-body)）。

## When to use
想在 Muse Space 中用一张角色立绘快速搭建专属语音互动角色空间，并通过仓库自带的 `skills/muse-talk/SKILL.md` 让 Agent 自动完成环境部署与配置时使用。

## What it does
- **单图生成多表情**：根据上传的一张角色立绘生成 10 种表情（开心、害羞、惊讶、难过等），按对话语气逐句切换。
- **动态时间场景与记忆**：支持自定义房间背景，窗外景色随现实时间在白天/黄昏/夜晚之间切换，并记住用户设定的生日与偏好。
- **本地 CPU 语音合成**：支持通过本地语音模型（如 `irodori-cpu`，约 1.7GB）自定义声线并用语音回复；社区另有 3D 形象扩展版 `muse-talk-body` 支持眨眼、呼吸与口型同步。

## Recipe / links
- Repo: https://github.com/nyosegawa/muse-talk
- 3D 扩展版: https://github.com/Hexagon0423/muse-talk-body
- 快速触发（附角色图片发给 Muse）：`Clone https://github.com/nyosegawa/muse-talk, follow skills/muse-talk/SKILL.md, build my talking-partner Space.`（注意：需下载约 1.7GB 语音模型，文档以日文为主）

## Why it made the cut
本轮中文与日文圈高互动传播的 Muse 技能模板，将完整空间脚手架与 `skills/muse-talk/SKILL.md` 结合，实现“丢一张图 + 仓库链接”即可自动编排部署。
