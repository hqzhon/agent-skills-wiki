# code-cross-review（每轮 3 个全新子代理冷审，直到 3/3 通过）

**Tags:** code-review, subagents, quality, verification, claude-code, codex, skill
**Source:** [@meishigJ](https://x.com/meishigJ/status/2132407097253892527) · 2026-12-14 17:27（Asia/Shanghai）；[完整 SKILL.md](https://x.com/meishigJ/status/2132407273586860345)
**Engagement:** 介绍帖 4 赞 / 0 收藏。作者在回复中贴出全文，未见独立仓库。

## When to use
交付或合并 AI 写的代码改动前，或用户说 “cold review” 时用，避免让写代码的 agent 自己检查自己。

## What it does
- 锁定任务开始时的 BASE 提交，每轮都从 BASE 对比最新候选版本（含未跟踪文件），覆盖代码、配置、测试和文档。
- 每轮启动 3 个从未参与编码、修复或前几轮审查的新子代理，给相同输入，提交前彼此隔离；三者都审全部 diff。
- 审查测试是否真正覆盖业务结果，找出绕过真实逻辑的 mock；每个缺陷要写位置、触发条件、可达路径、影响、证据和最小修复。
- 只要一个审查者给出有证据的缺陷就阻塞；风格偏好不阻塞。修复后换 3 个新审查者，直到同一冻结版本获得 3/3 通过；合并或部署仍需用户明确同意。

## Recipe / links
- 放到 `.agents/skills/code-cross-review/SKILL.md`，全文见[作者回复](https://x.com/meishigJ/status/2132407273586860345)。
- 作者称适用于 Claude Code、Codex、Antigravity、Pi。

## Why it made the cut
38 行左右的完整 SKILL.md 公开贴出，步骤、隔离规则和通过条件都可直接复用。没有仓库，后续若作者发布仓库可补链接。
