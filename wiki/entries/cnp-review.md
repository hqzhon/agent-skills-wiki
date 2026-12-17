# cnp-review（13 个只读审查技能：合并前找 bug、安全漏洞、弱测试和多余复杂度，每条都给触发输入）

**Tags:** code-review, security, testing, pr-review, read-only, skill-pack
**Source:** [@onchainnotes_](https://x.com/onchainnotes_/status/2133069246804754564) · 2026-12-16 13:18（Asia/Shanghai）
**Engagement:** 介绍帖 2 赞。仓库 [poshan0126/cnp-review](https://github.com/poshan0126/cnp-review)，MIT，有 CI 与 skills.sh 安装徽章；Star 数本轮未取。

## When to use
分支要合并前想让 coding agent 先当一遍严格审查者；或要对整个仓库做一次安全 / 测试 / 复杂度体检。

## What it does
- `cnp-scan-pr`：审一个 PR、提交、区间或当前分支，汇总成一份排序报告
- `cnp-scan-repo`：整仓审计
- 单项技能：`cnp-code-review`、`cnp-security-audit`、`cnp-bugs-hunter`、`cnp-tests`、`cnp-simplify`、`cnp-debug`、`cnp-respond`
- 每条发现引用具体行并写出触发问题的输入；证明不了的标「needs validation」
- 默认只读，只有你要求时才改代码；`cnp-setup` 可接第二意见模型

## Recipe / links
- `npx skills add poshan0126/cnp-review`（自动识别 Codex / Cursor / Gemini CLI / Claude Code 等目录）
- Claude Code：`/plugin marketplace add poshan0126/cnp-review` → `/plugin install cnp-review@cnp-review`
- 需要 Node.js 18+ 与 git，`gh` 可选
- README 建议在 AGENTS.md / CLAUDE.md 加一行「合并前先跑 cnp-scan-pr」，保证每次触发

## Why it made the cut
满足 ①②③：步骤与触发条件写得具体，默认只读、要求给出可复现输入，适合作为合并前的固定关卡。
