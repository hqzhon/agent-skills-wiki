# Academic Writing Audit（学术写作实证核查、只读溯源与 6 操作防漂移精修 Skill）

**Tags:** academic, writing, research, verification, docx, latex, qa, skill
**Source:** [@jone61iu2](https://x.com/jone61iu2/status/2135260155847819773) · 2026-12-22 14:24（Asia/Shanghai）
**Engagement:** ❤️2 🔁0 🔖1。仓库 [Zn-lemon/academic-writing-audit](https://github.com/Zn-lemon/academic-writing-audit)（0★ / 0 forks，MITNC-1.0 — 非标准 OSI 许可证，排除 Anthropic 及其关联方）。

## When to use
润色或审核科研论文（DOCX / TeX / Markdown），希望 Agent 只读核对原始文献与草稿一致性、严禁擅自改写原本无误的句子，并以最小化手术式 diff 输出修改建议时加载。

## What it does
- **防漂移最小化精修（6-op surgical diff）**：据作者 24 轮盲测 A/B 结果，干净句误改率为 0/9（基线为 7/9），并降低约 41% token 消耗。
- **只读溯源与零依赖预检**：支持自动发现工作区路径、零依赖 DOCX/TeX/MD 预检，确保学术事实核查与文字润色边界分离。
- **许可证提示**：采用 `MITNC-1.0`（MIT + No Claude License），对 Anthropic 及其产品/爬虫/训练管线有排除条款，使用前请按需确认合规性。

## Recipe / links
- Repo: https://github.com/Zn-lemon/academic-writing-audit（0★ / 0 forks，MITNC-1.0）

## Why it made the cut
针对科研写作中最痛的“AI 过度改写与事实漂移”问题给出可验证的 6 操作 diff 规范、盲测对比与零依赖预检流程（中英双语文档齐全）。
