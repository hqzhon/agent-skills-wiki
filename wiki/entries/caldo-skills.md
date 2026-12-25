# Caldo Skills（代码库梳理 untangle-codebase 与无效测试清理 prune-tests）

**Tags:** refactoring, codebase, testing, cleanup, claude-code, cursor, codex, skill-pack
**Source:** [@AIchanyi](https://x.com/AIchanyi/status/2134807744805007422) · 2026-12-21 08:26（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [caldoai/skills](https://github.com/caldoai/skills) 现 1,716★ / 47 forks（MIT）。

## When to use
接手历史包袱重、模块耦合混乱的代码库，或测试套件里堆满「不守护真实业务行为、只锁死实现细节」的脆弱单测时，用它让 Agent 先把仓库理顺再做后续开发。

## What it does
不绑框架、不加额外运行时，只沉淀两个轻量、可全文审阅的工程习惯（`SKILL.md`）：
- `untangle-codebase`：面向 Agent 可读性与可维护性梳理纠缠代码库
- `prune-tests`：识别并清理不守护真实行为的冗余/无效测试

## Recipe / links
- 仓库：https://github.com/caldoai/skills
- 安装（Claude Code / Cursor / Codex 等通用）：
```bash
npx skills add caldoai/skills
# 或单独安装：
npx skills add caldoai/skills --skill untangle-codebase
```
- Claude Code 插件市场安装：
```bash
/plugin marketplace add caldoai/skills
/plugin install untangle-codebase@caldo-skills
/plugin install prune-tests@caldo-skills
```

## Why included
短小克制、社区高星（1,716★，MIT），切中「帮 Agent 把代码库和测试变干净」这两个高复用工程痛点，安装前可直接通读全部指令。
