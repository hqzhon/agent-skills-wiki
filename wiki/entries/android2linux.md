# android2linux（把安卓手机刷成 Linux 口袋电脑）

**Tags:** linux, android, postmarketos, ubuntu-touch, hardware, skill
**Source:** [@ainotesus](https://x.com/ainotesus/status/2127145417749995877) · 2026-11-30 04:59（Asia/Shanghai）
**Engagement:** 介绍帖热度低（0 赞）；仓库 [android2linux/android2linux](https://github.com/android2linux/android2linux) 现 266★，MIT。按可加载技能收录。

## When to use
想查某台安卓手机能不能跑 postmarketOS / Ubuntu Touch / Droidian，或要解锁 bootloader、刷机、双系统、修 Modem / 音频 / 充电 / 相机，并把手机当成可 SSH 的口袋 Linux。⚠ 刷机可能变砖或清掉数据；技能应先核对防回滚等安全规则，把每一步决定留给你。

## What it does
android2linux skill 按机型选择指南，先读 `references/guides/` 和 `gotchas.md`，再对照仓库 `phones/` 里已有机型笔记。仓库要求把技能链接到完整克隆（不要只拷技能目录），这样 `phones/`、`apps/` 和 `git pull` 才能一起更新。它不会让不兼容的银行 App 在 Linux 手机上运行；README 建议另留一台安卓机处理这类应用。

## Recipe / links
- SKILL.md: https://github.com/android2linux/android2linux/blob/main/skills/android2linux/SKILL.md
- Claude Code 安装（链接到克隆，不要只复制技能文件夹）：

```bash
git clone https://github.com/android2linux/android2linux ~/android2linux
mkdir -p ~/.claude/skills
ln -s ~/android2linux/skills/android2linux ~/.claude/skills/android2linux
```

- 先读仓库 Safety 与对应机型说明，再让 agent 解释每一步。不要把解锁或刷写命令交给它自动执行。

## Why it made the cut
有明确安全边界和按机型笔记，MIT，技能把「查散落的刷机资料」收成可加载配方。硬件操作风险高，收录不等于建议你对主力手机动手。
