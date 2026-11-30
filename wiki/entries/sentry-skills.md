# Sentry Skills（Sentry 官方工程技能包）

**Tags:** official, sentry, code-review, engineering, skill-pack
**Source:** [@tezzarc](https://x.com/tezzarc/status/2127025381135847672) · 2026-11-29 21:02（Asia/Shanghai）
**Engagement:** 发现帖热度一般（5 赞 / 4 书签）；仓库 [getsentry/skills](https://github.com/getsentry/skills) 现 1,212★，Apache-2.0。按官方可加载技能包收录。

## When to use
要让编码 agent 按 Sentry 团队的工程习惯做代码审查、简化、提交、开分支、写 PR、安全审查或维护简洁的 AGENTS.md / CLAUDE.md。这是 Sentry 员工日常用的技能包，不是「在项目里接入 Sentry 排障」——后者见仓库 README 指向的 [getsentry/sentry-for-ai](https://github.com/getsentry/sentry-for-ai)。

## What it does
约 40 个 Agent Skills 开放格式技能，覆盖 code-review、code-simplifier、commit、create-branch、iterate-pr、pr-writer、security-review、gha-security-review、find-bugs、django 访问/性能审查、blog 与品牌文案等。部分技能带 SPEC / 参考文档。

## Recipe / links
- 仓库：https://github.com/getsentry/skills
- Skills CLI：

```bash
npx skills add getsentry/skills
```

- Claude Code 插件：

```bash
claude plugin marketplace add getsentry/skills
claude plugin install sentry-skills@sentry-skills
```

  若用 `--sparse` 添加市场，需同时带上 `skills`、`agents` 和 `.claude-plugin`。装完重开会话。

## Why it made the cut
官方团队自用技能包，技能数量和场景都具体，Apache-2.0，安装路径清楚。本窗来自盘点帖，依据是仓库本身。
