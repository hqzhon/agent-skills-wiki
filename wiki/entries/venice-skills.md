# Venice Skills（官方：Venice API 分面技能）

**Tags:** official, venice, api, privacy, skill-pack
**Source:** [@achxvi](https://x.com/achxvi/status/2128036455368774050) · 2026-12-02 16:00（Asia/Shanghai）
**Engagement:** 出现在官方技能仓盘点中（该帖 2 赞 / 1 收藏），不是 Venice 官方发帖 · [veniceai/skills](https://github.com/veniceai/skills) · MIT · 9★

## When to use
要用 Cursor、Claude、Codex 等 agent 正确调用 [Venice API](https://docs.venice.ai)（对话、图像、音视频、嵌入、账单、x402 钱包支付等），或按隐私档位选模型的时候。

## What it does
Venice 官方的分面技能库，与公开 `swagger.yaml` 同步，每个目录一份 `SKILL.md`。覆盖 API 总览与鉴权（Bearer / SIWX / x402）、Chat 与 Responses、Embeddings、图像生成与编辑、TTS / 音乐 / 变声 / 转写、视频队列、模型目录与隐私路由、角色、密钥与账单、加密 RPC、网页增强，以及任务级 workflow 技能（可接 [Venice MCP](https://github.com/veniceai/venice-mcp-server)）。仓库提供模板、完整性检查，并建议 pin 到 release。

## Recipe / links
- 官方仓：https://github.com/veniceai/skills （MIT，9★；2026-11-30 仍有推送）
- 安装：按 README「Using these skills」克隆（建议 pin release），再把 `skills/` 拷贝或 symlink 到 Cursor / Claude Code / Codex / OpenCode / Hermes 的技能目录
- 文档：https://docs.venice.ai

## Why it made the cut
官方、MIT、分面完整且与 API 文档同步。社区信号仍薄（9★，且来自盘点帖），但结构和维护是可核对的厂商包，与 [ElevenLabs Skills](elevenlabs-skills.md) 同类；使用前注意星数和 Beta 接口（如 Responses、部分音频能力）。
