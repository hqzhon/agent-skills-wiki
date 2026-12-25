# Avio Protocol（只读多链链上查询 MCP + Claude Skill）

**Tags:** web3, crypto, onchain, mcp, read-only, security, solana, base, bnb, claude-code, skill
**Source:** [@avioprotocol](https://x.com/avioprotocol/status/2135080819857522884) · 2026-12-22 02:31（Asia/Shanghai）
**Engagement:** ❤️26 🔁1 🔖11。仓库 [avioprotocol/avioprotocol](https://github.com/avioprotocol/avioprotocol)（8★，MIT，2026-12-20 建库）。

## When to use
需要让 Claude、Cursor、VS Code、Zed 等 Agent 安全读取多链链上状态（余额、合约存储、交易模拟、管理员权限审计）且绝对不接触私钥或签名权限时使用。

## What it does
- **纯只读多链 MCP 端点**：单一 Streamable HTTP JSON-RPC 端点 `/mcp` 覆盖 Base、BNB Chain、Robinhood Chain、Ink 与 Solana 5 条链，不保存私钥、不能签名或广播交易。
- **13 个链上分析工具**：`list_networks`、`get_balance`、`get_token_balance`、`get_token_info`、`get_block`、`get_transaction`、`inspect_address`、`get_logs`、`read_storage`、`call_contract`、`simulate_transaction`、`get_gas_price`、`audit_admin_powers`。
- **配套 Claude Skill 与自托管能力**：含完整文档、测试与一键部署到 Vercel 或本地 `npm start` 方案，支持通过环境变量替换自定义 RPC。

## Recipe / links
- Repo: https://github.com/avioprotocol/avioprotocol（8★，MIT）
- Local run: `npm install && npm start`（本地端点 `http://localhost:3000/mcp`）

## Why it made the cut
明确采用只读隔离边界降低链上 Agent 风险，13 个工具与 `audit_admin_powers` / `simulate_transaction` 实用度高，MIT 开源且社区反响较好。
