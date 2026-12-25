# Apple Design Agent（对照 Apple HIG 做 App Store 提审前全平台设计审查 Skill）

**Tags:** apple, hig, ios, macos, design-review, accessibility, app-store, claude-code, codex, cursor, skill
**Source:** [@akxpse](https://x.com/akxpse/status/2135224278752649568) · 2026-12-22 12:01（Asia/Shanghai）
**Engagement:** ❤️0 🔁0 🔖0。仓库 [developrstudio-xyz/Apple-Design-Agent](https://github.com/developrstudio-xyz/Apple-Design-Agent)（MIT）。

## When to use
在向 App Store 提交 iPhone、iPad、Mac、Apple Watch 或 Web 应用前，希望编程 Agent 按 Apple Human Interface Guidelines（HIG）自动排查交互、无障碍与布局问题并给出修复与验证方案时加载。

## What it does
- **多平台 HIG 合规审查**：覆盖 iPhone、iPad、Mac、Watch 与 Web 五端设计规范，按条目检查布局层次、交互一致性与平台习惯。
- **无障碍与异常恢复路径检查**：重点排查无障碍可用性（Accessibility）、核心任务流（Task Flows）以及失败/边界状态下的恢复路径（Recovery Paths）。
- **可执行整改清单**：不只给泛泛建议，而是输出清晰的问题定位（findings）、具体修改方案（fixes）以及修复后的验收方式（how to verify）。

## Recipe / links
- Repo: https://github.com/developrstudio-xyz/Apple-Design-Agent（MIT，含 `.claude-plugin` 与完整安装/使用说明，兼容 Claude Code / Codex / Cursor）

## Why it made the cut
针对独立开发者与 Apple 生态团队的高频痛点（提审前 HIG 与无障碍自检），结构完整、协议清晰（MIT），可直接接入主流编码 Agent。
