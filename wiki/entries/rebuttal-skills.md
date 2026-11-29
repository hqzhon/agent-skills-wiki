# Rebuttal-Skills（顶会讨论期：选补充实验、写回复、模拟审稿彩排）

**Tags:** academic, rebuttal, peer-review, writing, skill
**Source:** [@GitTrend0x](https://x.com/GitTrend0x/status/2127002159921160197) · 2026-11-29 19:30（Asia/Shanghai）
**Engagement:** 本窗来自盘点帖（1 赞 / 3 书签）。仓库 [Jurio0304/Rebuttal-Skills](https://github.com/Jurio0304/Rebuttal-Skills) 现 79★，MIT；2026-11-25 开源，带 worked example 和本地验证说明。

## When to use
会议论文已投稿，拿到审稿意见和赛道回复规则，要在讨论期里选补实验、逐条回复审稿人，或找模拟审稿人彩排。给的是 Codex / Claude Code 可加载技能，不是代写整篇论文。作者称技能揉进了自己在 ICML、NeurIPS、ICLR 的 rebuttal 经验（总分分别涨 4、4、3 分）以及 330 篇讨论期涨分的 ICLR 投稿——这些数字是作者自我陈述，未独立核实。

## What it does
喂给它投稿论文、审稿意见和赛道规则。可以只请它帮你选一个实验、起草对一位审稿人的回复，或跟着讨论走到修改稿。一个写明的判断点：两名审稿人要同一组 baseline 时，可能一个在问对照是否公平，一个在问方法对短任务是否值得用——一次实验可以同时回答，但回复要分别对准各自的问题。仓库有 `examples/sorting/` 示例，以及 evals 里的本地验证记录。

## Recipe / links
- Repo: https://github.com/Jurio0304/Rebuttal-Skills（79★，MIT）
- 技能正文：[skills/rebuttal/SKILL.md](https://github.com/Jurio0304/Rebuttal-Skills/blob/main/skills/rebuttal/SKILL.md)
- 安装（按论文工作区链接，保留已有的 `rebuttal` 目录）：
  ```sh
  git clone https://github.com/Jurio0304/Rebuttal-Skills.git "$HOME/Rebuttal-Skills"
  # Codex
  mkdir -p .agents/skills && ln -s "$HOME/Rebuttal-Skills/skills/rebuttal" .agents/skills/
  # Claude Code
  mkdir -p .claude/skills && ln -s "$HOME/Rebuttal-Skills/skills/rebuttal" .claude/skills/
  ```
  Codex 下调用 `$rebuttal`，Claude Code 下 `/rebuttal`。作者写明项目级发现在 Codex CLI 上验证过。

## Why it made the cut
使用场景和「一次实验、分别回答两位审稿人」的判断写得具体，有示例和安装路径，MIT。本窗介绍来自盘点帖；涨分记录以作者自述为准。
