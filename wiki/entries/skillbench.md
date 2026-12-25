# skillbench（附带触发/结果评测的 AI 基建 Skill 包 + SKILL.md 规范 Linter）

**Tags:** evals, linter, skill-authoring, ai-infra, rag, retrieval, agentskills, skill-pack
**Source:** [@VoltableCom](https://x.com/VoltableCom/status/2135430569009832136) · 2026-12-23 01:41（Asia/Shanghai）
**Engagement:** ❤️1 🔁0 🔖0。仓库 [Enoch-Nemili/skillbench](https://github.com/Enoch-Nemili/skillbench)。

## When to use
编写或维护开放标准 `SKILL.md` 需要自动格式校验、触发准确率评测与结果增益评测，或寻找带实证评测数据的 AI 基础设施技能（如混合检索调优 `retrieval-eval`）时加载。

## What it does
- **开放规范 Linter**：校验 `SKILL.md` 格式，报错与官方 `skills-ref validate` 工具保持一致。
- **双层评测脚手架**：内置 trigger evals（测 Agent 是否能正确选中对应 skill）与 outcome evals（测加载 skill 后任务结果是否切实变好）。
- **4 个带实证来源的 AI-infra Skill（v1.0.0）**：每个技能均从实测项目提炼（如从 PaperMind 混合检索调优中沉淀的 `retrieval-eval`）。

## Recipe / links
- Repo: https://github.com/Enoch-Nemili/skillbench

## Why it made the cut
同时解决“如何验证 SKILL.md 规范合规”与“如何用实证数据证明一个 Skill 真的有效”两个核心痛点，附带 v1.0.0 评测结果。
