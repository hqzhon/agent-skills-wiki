# Hinge Wingman（根据 Hinge 提示或脱敏对话，用你自己的口吻起草简短评论或回复）

**Tags:** writing, dating, voice, drafting, skill
**Source:** [@onchainnotes_](https://x.com/onchainnotes_/status/2133358724811309492) · 2026-12-17 08:28（Asia/Shanghai）
**Engagement:** 推荐帖互动低。仓库 [deonmenezes/hinge-skillAll](https://github.com/deonmenezes/hinge-skillAll)，127★，未声明许可证，根目录 `SKILL.md`。

## When to use
想针对对方 Hinge 资料上的一句提示或一段对话，起草一条简短、具体、像自己说话的评论或回复时。

## What it does
- 输入 Hinge 提示、脱敏截图或用户提供的对话，输出短草稿
- 口吻偏好写在 `preferences.local.md`（由 preferences.example.md 复制），也可在对话里直接给
- 不运行脚本，不需要约会账号权限；每条消息由用户自己审阅和发送
- SKILL.md 另记录了作者用 iPhone 镜像 + 脚本隔夜运行的实验过程，这部分是自动化操作账号，不属于可复用草稿流程，也不建议照做

## Recipe / links
- Claude Code：`git clone https://github.com/deonmenezes/hinge-skill.git ~/.claude/skills/hinge-skill`
- Codex：`git clone https://github.com/deonmenezes/hinge-skill.git ~/.agents/skills/hinge-skill`

## Why it made the cut
满足 ①②③：SKILL.md 给出输入、口吻偏好和「由用户发送」的边界，场景明确，仓库 127★ 可验证。
