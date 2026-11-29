# Binance Skills Hub（官方：给 agent 查行情 / 钱包 / 链上信号）

**Tags:** official, binance, crypto, trading, defi, skill-pack
**Source:** [@JM866866](https://x.com/JM866866/status/2126888128925643143) · 2026-11-29 11:57（Asia/Shanghai）
**Engagement:** 发现帖 2 赞；仓库 [binance/binance-skills-hub](https://github.com/binance/binance-skills-hub) 现 1,233★ / 290 forks。GitHub 上未标 LICENSE 文件（`license` 字段为空）；README 欢迎按技能目录贡献，贡献模板写了 MIT frontmatter，但不能据此假定整个仓的许可。

## When to use
要用自然语言让兼容 agent（Claude Code、OpenClaw 等）**查询币安或链上公开数据**：搜代币、看盘口、查钱包轨迹、读协议交互或监控信号，而不想每次让模型现编接口地址和请求头。涉及真金白银的划转或下单，必须另加人工审批闸，不要把高权限密钥交给模型。

## What it does
币安官方技能市场仓。每个技能一个目录，带 `SKILL.md`。本窗可见的包括中心化侧的 `binance` / `p2p` / `fiat` / `payment` / `onchain-pay` 等，以及 `binance-web3` 下的代币信息、审计、地址查询、行情排名、交易信号和排行榜等。部分接口需要 Binance API 凭证（环境变量或 secrets 文件）；官方 README 要求把密钥权限缩到最小，并尽量按 IP 白名单限制。

## Recipe / links
- Repo: https://github.com/binance/binance-skills-hub（1,233★；根目录未见 LICENSE）
- 安装（需 Node.js 22+）：
  ```bash
  npx skills add https://github.com/binance/binance-skills-hub
  ```
- 鉴权说明：仓库内各技能的 Auth 文档，例如 [skills/binance/binance/references/auth.md](https://github.com/binance/binance-skills-hub/blob/main/skills/binance/binance/references/auth.md)
- 示例技能：[skills/binance/binance/SKILL.md](https://github.com/binance/binance-skills-hub/blob/main/skills/binance/binance/SKILL.md)

## Why it made the cut
官方可加载技能包，把交易所查询和链上只读信号写进规范的 `SKILL.md`，场景具体、安装路径清楚。收录时保留两条限制：根目录许可未标出；下单/划转权限必须由人审批，不能当成自动交易机器人。
