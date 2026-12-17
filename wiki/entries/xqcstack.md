# xqcstack（7 个多 Agent 并行编排与评审技能：swarm、cook-mode、narrate-it、good-cop-bad-cop、translator）

**Tags:** multi-agent, swarm, orchestration, vibe-coding, review, skill-pack
**Source:** [@TRJ_0751](https://x.com/TRJ_0751/status/2133573784934490164) · 2026-12-17 22:43（Asia/Shanghai）（同期传播帖 [@k1rallik](https://x.com/k1rallik/status/2133633052270100538)，❤️46 🔖50）
**Engagement:** 社区讨论热度较高（传播帖 ❤️46 🔖50）。仓库 [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack)。

## When to use
用 coding agent 做快速原型、多方案盲测对比或口述试玩反馈迭代时，把「拆任务并行跑子代理 → 试玩列修复清单 → 保留好版本重做差版本」做成固定口令流。

## What it does
包含 7 个可单独或全套安装的技能：
- `swarm` / `swarm-everything-ultra-mode` / `super-overload`：拆分子任务给并行 subagent、全会话常驻小队+检查点，以及多变体盲测 PK
- `cook-mode`：从小处起骨架、不好直接回滚、避免过度设计的构建循环
- `narrate-it`：把口述试玩反馈转成编号修复清单并分发给各子团队
- `good-cop-bad-cop`：对编号变体逐个点名判好坏，保留优胜方案继续迭代
- `translator`：把口语化/混乱提示词翻译成对应领域专家的清晰规范表达

## Recipe / links
- 仓库：https://github.com/lucifertrj/xqcstack
- 通用安装：`npx skills add https://github.com/lucifertrj/xqcstack`（单技能加 `--skill swarm`）
- Claude Code：`claude plugin marketplace add lucifertrj/xqcstack` && `claude plugin install xqcstack@xqcstack`

## Why it made the cut
满足 ①②③④：把流行的多代理并行与迭代评审套路封装成 7 个跨平台可装技能，适配 Claude Code / Cursor / Codex 等多宿主，社区关注度高且仓库可验证。
