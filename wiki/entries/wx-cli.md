# wx-cli（在 Mac 上把微信聊天记录交给 agent）

**Tags:** wechat, macos, cli, privacy, chinese, skill
**Source:** [@hgg1668](https://x.com/hgg1668/status/2128872454802014545) · 2026-12-04 23:22（Asia/Shanghai）
**Engagement:** 介绍帖 30 赞 / 20 收藏；仓库 [pandorafuture/wx-cli](https://github.com/pandorafuture/wx-cli) 现 1,180★，MIT。

## When to use
在 **Apple Silicon Mac**、微信 4.1.7 及以上，希望编码 agent 检索本机聊天记录、联系人和群聊，整理日报或待办，或实时盯新消息时用。它只只读本机已登录微信的本地数据库，不走微信协议，也不代发消息。与已收录的 [wechat-selkies](wechat-selkies.md)（Docker 网页版客户端 + 桌面 API）不是同一条路径。

## What it does
根目录 [`SKILL.md`](https://github.com/pandorafuture/wx-cli/blob/main/SKILL.md) 指导 agent 用 CLI（建议 `--format json`）、REST 和 SSE 查询、搜索、导出和监听。能力包括会话/联系人检索、跨会话时间线、图片/语音/视频号媒体提取，以及可隐藏指定联系人或标签。数据与密钥默认留在本机。

首次用 `wx-cli key extract` 提取数据库密钥时，需要关闭 SIP（已有密钥可用 `key set` 手动录入，从而跳过 SIP）。还建议开启 DevToolsSecurity、加入 `_developer` 组并安装 Xcode Command Line Tools（LLDB）。不要把密钥写进对话、仓库或日志。

## Recipe / links
- Repo: https://github.com/pandorafuture/wx-cli（1,180★，MIT）
- 技能：https://github.com/pandorafuture/wx-cli/blob/main/SKILL.md
- 安装技能：`npx skills add pandorafuture/wx-cli`
- 二进制：从 [Releases](https://github.com/pandorafuture/wx-cli/releases/latest) 下载 macOS arm64，或 `cargo build --release`
- 常用命令：`wx-cli doctor`、`wx-cli key extract`、`wx-cli decrypt`、`wx-cli search`、`wx-cli timeline`、`wx-cli watch`

## Why it made the cut
高星 MIT 仓库 + 可加载 `SKILL.md`，使用场景清楚，并且明确是本机只读、不收发消息。介绍帖互动一般，按仓库信号和可验证配方收录。密钥提取要关 SIP，装前需自行评估风险。
