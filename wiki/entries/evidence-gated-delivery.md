# evidence-gated-delivery（Agent 报“完成”前的红绿证据门控、Hash 账本与独立复核 Skill）

**Tags:** verification, testing, qa, delivery, audit, ledger, muse, skill
**Source:** [@lianshangbiji](https://x.com/lianshangbiji/status/2135351254184251436) · 2026-12-22 20:26（Asia/Shanghai）
**Engagement:** ❤️3 🔁0 🔖3。仓库 [WTFGEDelphia/evidence-gated-delivery](https://github.com/WTFGEDelphia/evidence-gated-delivery)。

## When to use
防止编程 Agent 在没有可核验测试证据时轻率宣称“已完成”，需要用可审计的失败复现、代码哈希账本与独立评审把关交付质量时加载（为 Muse 设计，兼容所有读取 `SKILL.md` 的 Agent）。

## What it does
- **Must-not-break 先行 + 属性六问**：动手前先界定“什么错了就不能用”，按状态/转移/前置/后置/不变量/活性拆分检查，只许报诚实分级（`exhaustive` / `bounded` / `sampled`）。
- **Red evidence 门控**：关键检查必须先在一次性副本里植入缺陷证明能变红，红绿输出分开留档；没红过的检查不算数。
- **纯标准库账本 `ledger.py`**：记录属性、覆盖文件哈希、命令与红证摘要，代码变动后自动标记 `stale`；`status` 只读可接 CI，`run` 默认干跑需 `--execute` 才执行。
- **独立 Judge 与 Finish 门**：未参与构建的 judge 仅依据 brief、must-not-break 与 ledger 逐条复核；任一门不过只能报告卡点，禁止报完成，并分轻量/标准/全量三档成本。

## Recipe / links
- Repo: https://github.com/WTFGEDelphia/evidence-gated-delivery

## Why it made the cut
直击 Agent“口头宣称已验证”的顽疾，把变异测试（red evidence）、文件哈希防过期账本与独立 judge 流程做成零第三方依赖的可复用 Skill。
