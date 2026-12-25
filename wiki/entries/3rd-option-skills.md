# 3rd Option Skills（6 个防「假完成」的 Agent 委派与验收技能）

**Tags:** verification, delegation, workflow, reliability, quality-gates, skill-pack
**Source:** [@Greycardinal](https://x.com/Greycardinal/status/2134830275075125301) · 2026-12-21 09:56（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [3rdoption-ai/3rd-option-skills](https://github.com/3rdoption-ai/3rd-option-skills)（MIT，纯 `SKILL.md` 文件夹）。

## When to use
当你在委派任务给编程或运营 Agent 时，总遇到它「没验证就汇报已完成」「改完代码没看用户可见页面」「发邮件漏收件人或附件」「遇到一条路不通就直接卡死」等问题时加载。

## What it does
提供 6 个围绕「证据链验收」设计的纯 `SKILL.md` 技能，每条都明确规定推进或宣告完成前必须出示的回执：
- `report-status-from-receipt`：汇报执行或委派进度时必须基于实际回执，防止跳步宣称完成
- `check-canonical-source-before-adopting`：采纳事实、决策或配置前核对权威源
- `verify-fix-in-user-visible-surface`：验证面向用户的修复必须检查真实用户可见界面，不能只看代码或单测
- `verify-email-message-completeness`：发送或编辑消息/邮件前核对收件人、上下文与附件完整性
- `manage-delegated-run-lifecycle`：规范启动、监控与停止委派子任务的生命周期
- `exhaust-alternate-access-routes-before-blocking`：某条访问路径失败时先穷尽替代路径，再上报阻塞

## Recipe / links
- 仓库：https://github.com/3rdoption-ai/3rd-option-skills
- 安装：
```sh
git clone https://github.com/3rdoption-ai/3rd-option-skills.git
mkdir -p ~/.agents/skills
cp -Rn 3rd-option-skills/skills/. ~/.agents/skills/
```

## Why included
纯 `SKILL.md`、零外部依赖、MIT 协议，把高频 Agent 交付翻车点拆成 6 条可直接落地的证据验收门禁，适用于 Codex、Claude Code、Grok 等多宿主。
