# Noda（让 Claude Code / Codex 画可编辑架构图，再在 Mac 原生白板里接着改）

**Tags:** diagram, architecture, mermaid, macos, cli, whiteboard, skill
**Source:** [@woodapps](https://x.com/woodapps/status/2133071771368911049) · 2026-12-16 13:28（Asia/Shanghai）
**Engagement:** 作者发布帖，社区信号很弱。仓库 [woodti/noda](https://github.com/woodti/noda)，MIT；v0.2.0；需 macOS 26+ Apple Silicon。

## When to use
想让 agent 读代码后画出服务架构图、思维导图或对比表，并且画完你还要手动调整、导出进 PR 或文档。

## What it does
- 内置 `noda` CLI + Agent Skill：agent 用 `noda create` / `noda mermaid` / `noda patch` 生成或修改白板
- 白板已在 Noda.app 打开时自动热更新，每次 agent 修改都留一个撤销快照（⌘Z 回退）
- 可读取已有白板再增改（例如加 Redis 缓存、Kafka DLQ），支持导出 2× PNG

## Recipe / links
- `brew install --cask woodti/tap/noda`
- Claude Code：`/plugin install noda --marketplace woodti/noda`；Codex / Cursor / OpenCode：`npx skills add woodti/noda`
- 示例指令：「扫描这个仓库，用 blueprint 风格在 Noda 里画服务架构」「把 `docs/rfc-auth.md` 转成思维导图，第二页放 SLA 对比表」

## Why it made the cut
满足 ①②③：安装与调用步骤完整，「agent 出图、人接着改、可撤销」的分工清楚。仅限新版 macOS。
