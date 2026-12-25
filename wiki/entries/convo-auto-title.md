# convo-auto-title

**Tags:** productivity, hooks, python, claude-code, codex, antigravity, workflow, skill
**Source:** [@ICE257_](https://x.com/ICE257_/status/2134969692322193805) · 2026-12-21 19:10（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [iice257/convo-auto-title](https://github.com/iice257/convo-auto-title)。

## When to use
用 Antigravity、Claude Code 或 Codex 跑长会话时，开头随手发了「帮我看看这个」或中途切换了主题，导致侧边栏标题一直停留在无意义首句、难以回溯历史会话时加载。

## What it does
- **零依赖 Python Hook（`auto_title.py`）**：不调额外 API Key，也不启后台小模型。
- **检查点刷新机制**：在第 2、5、10 轮及此后每 10 轮自动更新侧边栏对话标题，让标题随真实进展演进。
- **尊重手动改名**：一旦检测到用户手动重命名过该会话，自动锁定退出，不再覆盖。
- **跨宿主安装引导**：`SKILL.md` 负责按当前宿主（Antigravity / Claude Code / Codex）自动接入 Hook 并做端到端验证。

## Recipe / links
- 仓库：https://github.com/iice257/convo-auto-title
- 一句话让 Agent 安装：
```text
Install https://github.com/iice257/convo-auto-title following its SKILL.md and wire auto_title.py into my active agent harness(es), then verify it works.
```

## Why included
体量极轻、零外部依赖，解决高频日常痛点，且把跨宿主 Hook 接入和验证完整封装在 `SKILL.md` 里。
