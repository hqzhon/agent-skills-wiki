# claude-self-check（让 Claude Code 像真实用户一样试运行并生成 verify 自检技能）

**Tags:** claude-code, testing, verification, qa, self-check, meta-skill, workflow, skill
**Source:** [@danielproxd212](https://x.com/danielproxd212/status/2135862750723145813) · 2026-12-24 06:18（Asia/Shanghai）
**Engagement:** ❤️0。仓库 [danielproxd2/claude-self-check](https://github.com/danielproxd2/claude-self-check)。

## When to use
接手或新建代码仓库后，希望 Claude Code 不只是跑单元测试，而是能真正启动应用、以真实用户方式验证核心路径，并把这套验证步骤固化下来供后续每个会话复用时使用。

## What it does
- **仓库审查与实机试跑**：审查项目结构并启动真实应用，模拟用户操作尝试发现破坏性边界问题。
- **低打扰确认**：用通俗语言汇报发现，向项目负责人确认约 3 个关键验收问题。
- **沉淀 `verify` 技能**：将验证过的检查步骤与负责人偏好写入仓库，使后续 Claude Code 会话可直接调用已测试的 `verify` 技能自查改动（配置了 `disable-model-invocation: true`，由用户显式触发）。

## Recipe / links
- Repo: https://github.com/danielproxd2/claude-self-check
- SKILL.md: https://raw.githubusercontent.com/danielproxd2/claude-self-check/main/SKILL.md
- 安装命令：
  ```bash
  npx claude-self-check@latest
  ```

## Why it made the cut
直击 Coding Agent「写完就宣布完成、缺乏端到端自检」的痛点，以 Meta-Skill 方式把一次性探索测试沉淀成项目级 `verify` 技能，设计克制且开箱即用。
