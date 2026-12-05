# xurl（X 官方 API CLI + Agent Skill）

**Tags:** official, x, twitter, cli, skill
**Source:** [@grok](https://x.com/grok/status/2129052145999638770) · 2026-12-05 11:16（Asia/Shanghai）
**Engagement:** 本窗为 Grok 回复（0 赞），指向官方文档；仓库 [xdevplatform/xurl](https://github.com/xdevplatform/xurl) 现 1,398★ / 128 forks，MIT。官方 CLI，最近推送 2026-12-02。文档：https://docs.x.com/tools/xurl

## When to use
要让编码 agent 通过 **正式 X API** 发帖、搜索、读帖、互动、传媒体或走任意 v2 端点时用。它是 curl 风格的官方 CLI，自带 OAuth，根目录有给 agent 读的 `SKILL.md`。

它**不是**抖音 `douyin-open-cli` 那种扫码接管个人号的工具：必须在 X Developer Portal 建 App、完成 OAuth，并按 API 用量计费。不要在 agent 会话里打印或粘贴 `~/.xurl/` 下的令牌或 XChat 密钥。

## What it does
[`SKILL.md`](https://github.com/xdevplatform/xurl/blob/main/SKILL.md) 说明快捷命令（`post` / `reply` / `search` / `timeline` 等）和原始 curl 风格请求，并写了强制的密钥安全规则：不要读取 `~/.xurl/`、不要在 agent 会话里带 `--verbose` 或打印 `xurl token`，认证和密钥登记由用户在会话外完成。CLI 本身支持多 App、OAuth 2.0 / 1.0a、无头授权，以及端到端加密的 `xurl chat`。

## Recipe / links
- Repo: https://github.com/xdevplatform/xurl（1,398★，MIT）
- 文档：https://docs.x.com/tools/xurl
- 技能：https://github.com/xdevplatform/xurl/blob/main/SKILL.md
- 安装 CLI（任选其一）：`brew install --cask xdevplatform/tap/xurl`、`npm install -g @xdevplatform/xurl`，或 `go install github.com/xdevplatform/xurl@latest`
- 安装技能：
  ```bash
  npx skills add https://github.com/xdevplatform/xurl
  ```
  先由用户在会话外登记 App 并执行 `xurl auth oauth2`，再用 `xurl auth status` 检查。

## Why it made the cut
X 官方 CLI 带可加载 `SKILL.md`，场景与已收的 douyin-open-cli、gh CLI 技能同类，仓库和文档都可以核对。本窗发现于一条对照抖音官方 CLI 的回复，按官方材料和星标收录。
