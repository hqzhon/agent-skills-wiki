# rea-quant（量化策略逆向取证、因果审计与零 CDN 离线报告 CLI + Agent Skill）

**Tags:** quant, finance, trading, audit, forensics, python, cli, skill
**Source:** [@leosnow11112](https://x.com/leosnow11112/status/2135376407001972767) · 2026-12-22 22:06（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [rzr002/rea-quant](https://github.com/rzr002/rea-quant)（Apache-2.0，117 pytest tests passing）。

## When to use
需要把实盘交割单（跟单组合、链上钱包、交易所 CSV）或公开策略资料（论文、视频、博客）转化为确定性、无未来函数泄漏的 `STRATEGY.md` 规格书与可交互离线可视化审计报告时加载。

## What it does
- **实盘交割单取证与风险拆解**：围绕实盘交易记录做因果审计与风险结构拆解，避免 LLM 臆造规则或虚构回测数据。
- **确定性产物输出**：生成结构化 `STRATEGY.md` 与零 CDN 离线 HTML 报告（`report.html` / `leaderboard.html`），无私有数据依赖。
- **工程化验证**：Python ≥ 3.10，内置 117 项通过的 pytest 测试，中英双语文档齐全。

## Recipe / links
- Repo: https://github.com/rzr002/rea-quant（Apache-2.0）

## Why it made the cut
把金融/量化领域的交割单取证与防幻觉策略规格化沉淀为可验证的 CLI + Agent Skill，测试完备且离线可用。
