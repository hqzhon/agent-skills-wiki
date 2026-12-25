# Win11 Storage Governance（Windows 11 存储治理 Agent Skill）

**Tags:** windows, storage, cleanup, dev-env, governance, claude-code, codex, cursor, skill
**Source:** [@Dahao8888888](https://x.com/Dahao8888888/status/2134152296493916663) · 2026-12-19 13:02（Asia/Shanghai）
**Engagement:** ❤️9 🔁0 🔖0。仓库 [Nongfsq/win11-storage-governance-kit](https://github.com/Nongfsq/win11-storage-governance-kit)（281★ / 8 forks，MIT）。

## When to use
Windows 11 电脑 C 盘爆红、开发缓存（npm / pip / Docker / 模型权重等）散落失控，想先系统摸清整机硬盘分区再安全清理并把数据迁往合适磁盘时加载。

## What it does
- **先盘点整机再动手**：读取全部硬盘、分区、剩余空间与真实空间大户，而不是盲目删除临时文件。
- **按硬件拓扑出方案**：根据单 SSD / 多硬盘、是否启用 Windows Dev Drive 等实际情况，决定哪些目录清理、哪些缓存迁到哪块盘。
- **强制确认护栏**：引导 Agent 在检测和改动本机任何文件前先向用户确认，附 6 国语言 README（含简体中文）。

## Recipe / links
- 仓库：https://github.com/Nongfsq/win11-storage-governance-kit
- 技能路径：`skills/win11-storage-governance/SKILL.md`
- 快速使用（贴给 Claude Code / Codex / Cursor）：
```text
Read https://github.com/Nongfsq/win11-storage-governance-kit and follow skills/win11-storage-governance/SKILL.md.
Plan my Windows 11 storage: clean up the C drive and decide where the moved data should go on my other drives.
Ask me before inspecting or changing anything on this computer.
```

## Why included
281★、MIT 协议、多语言文档完善，把 Windows 开发者最头疼的 C 盘治理做成了「先全局盘点、再硬件适配、改动前确认」的可复用技能。
