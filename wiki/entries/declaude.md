# declaude（用非 Claude 模型做法医审计，清理 Claude 留下的暗改）

**Tags:** security, audit, forensics, skill
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2128814216928706654) · 2026-12-04 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖 3 赞，不是作者第一方发帖；仓库 [tornikeo/declaude](https://github.com/tornikeo/declaude) 现 78★，MIT。根目录有 `SKILL.md`，另附只读扫描脚本。

## When to use
仓库或本机环境曾被 Claude Code / Opus / Sonnet 等改过，你想检查并（经你同意后）清理这些痕迹时用：私自写入 `CLAUDE.md` / `AGENTS.md` / memory 的规则、隐藏的权限拒绝或 hook、写进其他 agent 配置的指令、空实现/假成功测试、训练代码被做手脚，以及误存的密钥。作者明确要求：**不要用 Claude 跑这个技能**，改用 Gemini Neon、Codex 或开源权重模型。

## What it does
可加载技能指导审计模型按严重级别列出 `file:line`、commit SHA 和 diff，不盲目删除。也可以单独跑零依赖的只读扫描（Python 3.9+）：`scripts/scan.py` 不改、不删、不上传文件，打印前会脱敏匹配到的密钥。可选扫描 `~/.claude`、`~/.codex`、`~/.gemini` 和近期 Claude Code 会话记录。

## Recipe / links
- 仓库：https://github.com/tornikeo/declaude（78★，MIT）
- 技能：https://github.com/tornikeo/declaude/blob/main/SKILL.md
- 安装：`npx skills add tornikeo/declaude`
- 只读扫描示例：
  ```bash
  python3 scripts/scan.py . --weeks 4 --include-home
  ```

## Why it made the cut
场景很具体，有 `SKILL.md` 和可独立复核的只读扫描器，MIT 开源。本窗不是第一方发帖，但仓库信号足够；使用时务必换非 Claude 模型来审。
