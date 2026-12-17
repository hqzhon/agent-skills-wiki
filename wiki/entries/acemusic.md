# ACE Music V1 Flash（本地生成整首歌的开源模型 + acemusic Agent Skill）

**Tags:** music, song-generation, audio, local-model, cli, skill
**Source:** [@Yttoi8u](https://x.com/Yttoi8u/status/2132479228398776322) · 2026-12-14 22:14（Asia/Shanghai）；另见 [@lei74557606](https://x.com/lei74557606/status/2132446488756404597)
**Engagement:** 介绍帖 0 赞 / 1 收藏。仓库 [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) 2,410★，代码 Apache-2.0。

## When to use
让 agent 在本机根据文字描述和可选歌词生成完整歌曲或纯音乐、翻唱已有歌曲（保留旋律和弦、换风格和人声）、从某一点重新生成，或管理本地歌曲库时用。不用于混音、剪辑、加效果或语音合成。

## What it does
- `skills/acemusic/SKILL.md` 指导 agent 通过 `acemusic` 命令行调用本地常驻服务（类似 ollama）。
- 输出 48 kHz 立体声，最长 10 分钟；介绍帖称 8GB 显存笔记本可跑。
- `service start` 显式启动服务，`run` / `resume` 可自动启动；首次加载模型需数十秒到数分钟。

## Recipe / links
- 安装：`npx skills add ACE-Music/ACE-Music-V1-Flash`
- Skill：[skills/acemusic/SKILL.md](https://github.com/ACE-Music/ACE-Music-V1-Flash/tree/main/skills/acemusic)

## Why it made the cut
官方仓库自带 SKILL.md，使用场景和边界写得清楚，2,410★。权重许可见仓库说明（介绍帖称权重个人可用）。
