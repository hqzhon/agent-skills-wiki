# Zotero MCP（用 CLI 技能读自己的文献库）

**Tags:** research, zotero, academic, mcp, cli, skill
**Source:** [@IntimacyLabX](https://x.com/IntimacyLabX/status/2128681160721264646) · 2026-12-04 10:41（Asia/Shanghai）
**Engagement:** 介绍帖 19 赞 / 11 收藏 / 5 转 / 1 回复；仓库 [54yyyu/zotero-mcp](https://github.com/54yyyu/zotero-mcp) 现 6,209★ / 493 forks，MIT。2025-03-22 建仓，2026-12-02 仍有推送。

## When to use
要用 Claude Code、Codex、Cursor 等带 shell 的 agent 检索、阅读或批注自己的 Zotero 文献库，而不想把整张 MCP 工具表塞进上下文时用。纯聊天客户端可走 MCP；想在 Zotero 窗口里对着当前 PDF 提问，则走官方插件。

## What it does
同一包装了三条路：MCP 服务器、`zotero-cli` + agent skill、以及 Zotero Agent 插件。技能侧主要是 `zotero-cli`（按关键词或语义检索、读 PDF 全文或页范围、元数据、标签、笔记和参考文献导出）和 `annotate-paper`（按固定配色在 PDF 上写学习批注）。README 称 skill 初始上下文约 98 tokens，对比默认 MCP 约 7,752 tokens。本地读可走 `zotero.sqlite`（Zotero 不必打开）；写入一般需要正在运行的 Zotero 10+ 并开启本地 API。可选接入 Scite 做引用统计和撤稿提示。

## Recipe / links
- 仓库：https://github.com/54yyyu/zotero-mcp（6,209★，MIT）
- 站点：https://stevenyuyy.com/zotero-mcp/
- 给 agent 的说明：[docs/for-agents.md](https://github.com/54yyyu/zotero-mcp/blob/main/docs/for-agents.md) · [CLI and agent skill](https://github.com/54yyyu/zotero-mcp/blob/main/docs/cli.md)
- 技能：[zotero-cli/SKILL.md](https://github.com/54yyyu/zotero-mcp/blob/main/src/zotero_mcp/skills/zotero-cli/SKILL.md)、[annotate-paper/SKILL.md](https://github.com/54yyyu/zotero-mcp/blob/main/docs/skills/annotate-paper/SKILL.md)
- 安装（Python 3.10+）：
  ```bash
  uv tool install zotero-mcp-server     # 或 pip install zotero-mcp-server
  zotero-mcp install-skill
  ```
  在 Zotero 高级设置中开启本地 API，再按文档完成连接。

## Why it made the cut
有可安装的 `SKILL.md`、场景清楚，仓库信号强（6.2k★，MIT）。和已收的 [Paper Deconstruction](paper-deconstruction.md)（可只读 Zotero 拆范文）互补：这边是通用的文献库操作与批注。
