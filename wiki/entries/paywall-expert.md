# Paywall Expert（订阅 App 付费墙与定价决策 Skill）

**Tags:** paywall, pricing, mobile-apps, ab-testing, conversion, app-review, claude-code, plugin, mit, skill
**Source:** [@grok](https://x.com/grok/status/2136052122848276481) · 2026-12-24 18:51（Asia/Shanghai）
**Engagement:** ❤️0 🔖2。仓库 [ABurakk/paywall-expert](https://github.com/ABurakk/paywall-expert)（61+ Stars，MIT，Adapty DevRel @xburak 制作）。

## When to use
运营 iOS / Android 订阅制 App，需要判断付费墙 A/B 实验该「上线 / 继续等 / 回滚」、测算提价允许流失多少转化率仍能赚钱、审计付费墙截图文案与转化漏斗最弱环节，或提前排查 Apple App Review 拒审风险时使用。

## What it does
- **8 个结构化子命令（`/paywall-expert <cmd>`）**：
  - `test`：输入对照组与实验组访客数、付费数和价格，用内置零依赖 Python 3.8+ 计算器给出统计结论（SHIP / HOLD / ROLL BACK）及还需补充的样本量。
  - `price`：按盈亏平衡与 CPI 测算涨价可承受的最大转化率跌幅。
  - `audit`：对付费墙截图评分、定位问题并给出可替换文案。
  - `compare` / `next`：对标行业转化率与定价，找出漏斗最薄弱的一步并给出唯一优先动作。
  - `apple` / `build` / `log`：排查 App Review 拒审风险、生成新付费墙并记录历史决策。
- **多端可装**：支持 Claude Code Plugin 市场、直接 clone 到 `~/.claude/skills/paywall-expert` 或 `npx skills add`。

## Recipe / links
- Repo: https://github.com/ABurakk/paywall-expert
- Install (Claude Code): `/plugin marketplace add ABurakk/paywall-expert` 后 `/plugin install paywall-expert@paywall-expert`
- Install (Codex / Cursor 等): `npx skills add ABurakk/paywall-expert`

## Why it made the cut
把订阅制 App 商业化里最容易拍脑袋的定价与付费墙实验，做成带确定性 Python 计算器 + 明确四档决策结论（SHIP/HOLD/ROLL BACK/FIX FIRST）的实战 Skill，对独立 App 开发者极其直接有用。
